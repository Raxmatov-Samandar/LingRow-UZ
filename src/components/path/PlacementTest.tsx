// Moslashuvchan daraja testi: savollar bittalab chiqadi, har javobdan keyin qiyinligi o'zgaradi (lib/path/placement.ts).
import { useRef, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowRight } from 'lucide-react'
import { Bar, stageName } from './parts'
import { PaperQuestion } from './PaperQuestion'
import { historyNow, itemKey, remember } from '@/lib/adaptive'
import { harderBy, noteAnswer } from '@/lib/calibration'
import { learn, topicOf } from '@/lib/skills'
import { AdaptivePlacement, PLACEMENT_MAX } from '@/lib/path/placement'
import type { ChoiceQuestion } from '@/lib/shuffle'
import type { LessonLevel } from '@/types'

interface Placement { passMark: number; stages: { cefr: string; questions: ChoiceQuestion[] }[] }
export const loadPlacement = async () => (await import('@/data/path/placement.json')).default as Placement

/** O'tilgan bosqichlar soni → daraja (ilovadagi qoida bilan bir xil). */
export const placementLevel = (passedStages: number): LessonLevel =>
  passedStages >= 4 ? 'advanced' : passedStages >= 2 ? 'intermediate' : passedStages >= 1 ? 'elementary' : 'beginner'

/** `current` — hozirgi daraja: natija undan farq qilsa, o'quvchi o'z darajasida qolishi ham mumkin. */
export function PlacementTest({ onDone, current }: { onDone: (level: LessonLevel) => void; current?: LessonLevel }) {
  const { t } = useTranslation()
  const { data, isError } = useQuery({ queryKey: ['placement'], queryFn: loadPlacement, staleTime: Infinity })
  const [level, setLevel] = useState<LessonLevel | null>(null)

  if (!data) return <p role="status" className="py-10 text-center text-sm text-slate-300">{isError ? t('path.loadError') : t('common.loading')}</p>

  if (level) return (
    <div data-testid="placement-result" className="flex flex-col items-start gap-3">
      <p className="text-sm text-slate-300">{t('path.placementYour')}</p>
      <h2 className="text-3xl font-extrabold text-white">{stageName(t, { id: level })}</h2>
      <p className="text-sm text-slate-300">{t('path.placementHint')}</p>
      <div className="mt-3 flex flex-wrap gap-3">
        <button type="button" onClick={() => onDone(level)} className="btn-mint">{t('path.placementUse')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} /></button>
        {current && current !== level && <button type="button" onClick={() => onDone(current)} className="btn-ghost">{t('path.placementKeep', { stage: stageName(t, { id: current }) })}</button>}
      </div>
    </div>
  )

  return <PlacementRun stages={data.stages} level={current} onEnd={r => setLevel(placementLevel(r.passed))} />
}

export interface PlacementAnswer { question: ChoiceQuestion; stage: number; ok: boolean; picked?: string }
export interface PlacementReport { passed: number; shares: number[]; answers: PlacementAnswer[] }

/** Testning o'zi. `onProgress` — har javobdan keyingi darajalar ehtimoli (ochiq test sahifasidagi zina uchun). */
export function PlacementRun({ stages, level, onEnd, onProgress }: { stages: Placement['stages']; level?: LessonLevel; onEnd: (report: PlacementReport) => void; onProgress?: (shares: number[]) => void }) {
  const { t } = useTranslation()
  const [test] = useState(() => {
    const seen = historyNow()
    return new AdaptivePlacement(stages, level, id => itemKey('place', id) in seen, id => harderBy(itemKey('place', id)))
  })
  const [now, setNow] = useState(() => test.next()!)
  const [value, setValue] = useState<string>()
  const { question, stage } = now
  const asked = useRef<(PlacementAnswer & { item: string; skipped: boolean; first: boolean })[]>([])

  const answer = (skipped: boolean) => {
    const ok = !skipped && value === question.options[question.correctIndex]
    const item = itemKey('place', question.id)
    test.answered(stage, ok, skipped, question.id)
    asked.current.push({ item, question, stage, ok, skipped, picked: skipped ? undefined : value, first: !(item in historyNow()) })
    remember({ [item]: ok })
    const lesson = topicOf(question.id)
    if (lesson) learn([{ lesson, ok, guess: skipped ? 0 : 1 / question.options.length }])
    const next = test.next()
    if (!next) {
      // Savol qiyinligini o'lchash uchun: kutilgan ehtimol test oxiridagi (aniqroq) bahodan.
      for (const a of asked.current) if (a.first) noteAnswer(a.item, a.ok, test.chance(a.stage, a.skipped))
      return onEnd({ passed: test.passed, shares: test.shares, answers: asked.current })
    }
    onProgress?.(test.shares)
    setNow(next)
    setValue(undefined)
  }
  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-center gap-3">
        <Bar value={test.asked} total={PLACEMENT_MAX} className="flex-1" />
        <span className="text-xs text-slate-300">{t('path.placementAt', { n: test.asked + 1, stage: stages[stage].cefr })}</span>
      </div>
      <div className="paper-panel !p-3 sm:!p-5">
        <PaperQuestion key={question.id} num={test.asked + 1} prompt={question.prompt} options={question.options} value={value} onChange={setValue} />
      </div>
      <div className="flex flex-wrap items-center gap-3">
        <button type="button" onClick={() => answer(false)} disabled={!value} className="btn-mint disabled:opacity-50">{t('common.next')}</button>
        <button type="button" onClick={() => answer(true)} className="btn-ghost">{t('path.placementSkip')}</button>
      </div>
    </div>
  )
}
