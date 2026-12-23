// Darajani aniqlash testi: A1 dan C1 gacha 5 bosqich × 8 savol. Birinchi o'tilmagan bosqichda to'xtaydi.
import { useRef, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowRight } from 'lucide-react'
import { Bar, stageName } from './parts'
import { PaperQuestion } from './PaperQuestion'
import { passedAt } from '@/lib/path/levels'
import { shuffleOptions, type ChoiceQuestion } from '@/lib/shuffle'
import type { LessonLevel } from '@/types'

interface Placement { passMark: number; stages: { cefr: string; questions: ChoiceQuestion[] }[] }
const load = async () => {
  const data = (await import('@/data/path/placement.json')).default as Placement
  return { ...data, stages: data.stages.map(s => ({ ...s, questions: s.questions.map(shuffleOptions) })) }
}

/** O'tilgan bosqichlar soni → daraja (ilovadagi qoida bilan bir xil). */
export const placementLevel = (passedStages: number): LessonLevel =>
  passedStages >= 4 ? 'advanced' : passedStages >= 2 ? 'intermediate' : passedStages >= 1 ? 'elementary' : 'beginner'

/** `current` — hozirgi daraja: natija undan farq qilsa, o'quvchi o'z darajasida qolishi ham mumkin. */
export function PlacementTest({ onDone, current }: { onDone: (level: LessonLevel) => void; current?: LessonLevel }) {
  const { t } = useTranslation()
  const { data, isError } = useQuery({ queryKey: ['placement'], queryFn: load, staleTime: Infinity, gcTime: 0 })
  const [at, setAt] = useState(0)
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [level, setLevel] = useState<LessonLevel | null>(null)
  const topRef = useRef<HTMLDivElement>(null)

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

  const { questions } = data.stages[at]
  const left = questions.filter(q => !answers[q.id]).length
  const submit = () => {
    const correct = questions.filter(q => answers[q.id] === q.options[q.correctIndex]).length
    const ok = passedAt(data.passMark, { correct, total: questions.length })
    if (ok && at + 1 < data.stages.length) {
      setAt(at + 1)
      requestAnimationFrame(() => topRef.current?.scrollIntoView({ block: 'start' }))
    } else setLevel(placementLevel(at + (ok ? 1 : 0)))
  }
  return (
    <div ref={topRef} className="flex flex-col gap-3">
      <div className="flex items-center gap-3">
        <Bar value={at} total={data.stages.length} className="flex-1" />
        <span className="text-xs text-slate-300">{t('path.placementStage', { n: at + 1, total: data.stages.length })}</span>
      </div>
      <div className="paper-panel flex flex-col gap-3 !p-3 sm:!p-5">
        {questions.map((q, i) => (
          <PaperQuestion key={q.id} num={i + 1} prompt={q.prompt} options={q.options} value={answers[q.id]}
                         onChange={v => setAnswers(a => ({ ...a, [q.id]: v }))} />
        ))}
      </div>
      <div className="flex flex-wrap items-center gap-3">
        <button type="button" onClick={submit} disabled={left > 0} className="btn-mint disabled:opacity-50">
          {left > 0 ? t('path.answersLeft', { n: left }) : t('common.next')}
        </button>
        <button type="button" onClick={() => setLevel(placementLevel(at))} className="btn-ghost">{t('path.placementStop')}</button>
      </div>
    </div>
  )
}
