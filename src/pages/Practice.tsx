// /practice — Aqlli mashq: 10 ta savolni o'quvchining xatolari va zaif mavzulari belgilaydi. ?focus=beg-02,ele-04 —
// faqat shu mavzulardan. Model ilova bilan umumiy (lib/skills.ts, lib/practice.ts).
import { useEffect, useRef, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowRight } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { PaperQuestion } from '@/components/path/PaperQuestion'
import { WeakRow } from '@/components/path/learner'
import { Bar } from '@/components/path/parts'
import { exerciseKey, historyNow, remember } from '@/lib/adaptive'
import { answerOf, isRight, loadLessons, type LessonData } from '@/lib/path/exercise'
import { CURRICULUM, LEVEL_IDS, findBlock, levelIndex } from '@/lib/path/levels'
import { useLearner } from '@/lib/path/useLearner'
import { PRACTICE_SIZE, buildPractice, type PracticeItem } from '@/lib/practice'
import { guessOf, learn } from '@/lib/skills'
import { useActivity } from '@/store/activity'
import { useAuth } from '@/store/auth'
import { useProgress } from '@/store/progress'

const loadAll = async (): Promise<Record<string, LessonData>> => Object.assign({}, ...(await Promise.all([...LEVEL_IDS, 'extra' as const].map(loadLessons))))
/** Har to'g'ri javobga (ilovadagi mashqlar kabi). */
const XP = 2

export function Practice() {
  const { t } = useTranslation()
  const [params, setParams] = useSearchParams()
  const focus = (params.get('focus') ?? '').split(',').filter(Boolean)
  const level = useAuth(s => s.onboarding.level)
  const { data, isError } = useQuery({ queryKey: ['practice-lessons'], queryFn: loadAll, staleTime: Infinity })
  const { weak, slips } = useLearner()
  const [items, setItems] = useState<PracticeItem[] | null>(null)

  const start = (only: string[] = focus) => {
    if (!data) return
    setItems(buildPractice({ lessons: data, history: historyNow(), focus: only, starters: CURRICULUM[levelIndex(level)].blocks.map(b => b.id) }))
  }
  // Aniq mavzu bilan kelingan bo'lsa (natija kartasidan), mashq darhol boshlanadi.
  const opened = useRef(false)
  useEffect(() => {
    if (data && focus.length && !opened.current) { opened.current = true; start() }
  }, [data]) // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🎯" bannerTitle={t('practice.title')} bannerSubtitle={t('practice.sub')} />
        <div className="flex-1 min-h-0 overflow-auto pb-6">
          {items ? <Run key={items.map(i => exerciseKey(i.lesson, i.exercise.q)).join()} items={items} onAgain={() => start()} onList={() => { setItems(null); setParams({}) }} /> : (
            <div className="mx-auto flex w-full max-w-3xl flex-col gap-5">
              <section className="crystal-card p-6 sm:p-7">
                <div className="relative z-10">
                  <h1 className="text-2xl font-extrabold text-white">{slips ? t('practice.slips', { n: slips }) : t('practice.ready')}</h1>
                  <p className="mt-2 text-sm leading-relaxed text-slate-300">{t('practice.how')}</p>
                  {isError ? <p role="status" className="mt-4 text-sm text-amber-300">{t('path.loadError')}</p>
                    : <button type="button" onClick={() => start([])} disabled={!data} className="btn-mint mt-5 disabled:opacity-50">{t('practice.start', { n: PRACTICE_SIZE })} <ArrowRight className="w-4 h-4" strokeWidth={2.6} /></button>}
                </div>
              </section>
              <section className="glass-panel p-5 sm:p-6">
                <h2 className="text-lg font-bold text-white">{t('practice.weakTitle')}</h2>
                <p className="mt-1 text-[13px] leading-relaxed text-slate-300">{weak.length ? t('practice.weakHint') : t('practice.noWeak')}</p>
                {weak.length > 0 && (
                  <ul className="mt-4 grid gap-3 sm:grid-cols-2">
                    {weak.slice(0, 12).map(w => {
                      const block = findBlock(w.lesson)
                      return (
                        <WeakRow key={w.lesson} title={w.title} known={w.known}>
                          <button type="button" onClick={() => { setParams({ focus: w.lesson }); start([w.lesson]) }} disabled={!data} className="rounded-lg bg-cosmic-mint/15 px-3 py-1.5 text-xs font-bold text-cosmic-mint transition hover:bg-cosmic-mint/25">{t('practice.exercise')}</button>
                          {block && <Link to={`/learn/${block.level.id}/${block.block.id}`} className="rounded-lg border border-white/15 px-3 py-1.5 text-xs font-bold text-slate-200 transition hover:bg-white/[0.08]">{t('path.rule')}</Link>}
                        </WeakRow>
                      )
                    })}
                  </ul>
                )}
              </section>
            </div>
          )}
        </div>
      </AppShell>
    </>
  )
}

function Run({ items, onAgain, onList }: { items: PracticeItem[]; onAgain: () => void; onList: () => void }) {
  const { t } = useTranslation()
  const [at, setAt] = useState(0)
  const [value, setValue] = useState<string>()
  const [checked, setChecked] = useState<boolean | null>(null)
  const [score, setScore] = useState(0)
  const log = useActivity(s => s.log)
  const addXp = useProgress(s => s.addXp)
  const nextRef = useRef<HTMLButtonElement>(null)
  const item = items[at]
  useEffect(() => { if (checked !== null) nextRef.current?.focus() }, [checked])

  const check = (given = value) => {
    if (checked !== null || !given?.trim()) return
    const ok = isRight(item.exercise, given)
    setValue(given)
    setChecked(ok)
    if (ok) setScore(n => n + 1)
    remember({ [exerciseKey(item.lesson, item.exercise.q)]: ok })
    learn([{ lesson: item.lesson, ok, guess: guessOf(item.exercise), item: exerciseKey(item.lesson, item.exercise.q) }])
  }
  const next = () => {
    if (at + 1 === items.length) {
      log('quiz_submitted', { lesson: 'smart', correct: score, total: items.length, score: Math.round((score / items.length) * 100) })
      addXp(score * XP)
    }
    setAt(at + 1)
    setValue(undefined)
    setChecked(null)
  }

  if (!item) return (
    <section data-testid="practice-result" className="glass-panel mx-auto w-full max-w-xl p-8 text-center">
      <p className="text-5xl font-extrabold text-white tabular-nums">{score}/{items.length}</p>
      <p className="mt-3 text-sm leading-relaxed text-slate-300">{score === items.length ? t('practice.perfect') : t('practice.later')}</p>
      <div className="mt-6 flex flex-wrap justify-center gap-3">
        <button type="button" onClick={onAgain} className="btn-mint">{t('practice.again')}</button>
        <button type="button" onClick={onList} className="btn-ghost">{t('practice.weakTitle')}</button>
      </div>
    </section>
  )
  const { exercise: e } = item
  return (
    <div className="mx-auto flex w-full max-w-2xl flex-col gap-3">
      <div className="flex items-center gap-3">
        <Bar value={at} total={items.length} className="flex-1" />
        <span className="text-xs text-slate-300 tabular-nums">{at + 1} / {items.length}</span>
      </div>
      <p className="text-xs text-slate-400"><span lang="uz">{item.title}</span>{item.repeat && <b className="ml-2 text-amber-300">{t('practice.repeat')}</b>}</p>
      <form className="paper-panel !p-3 sm:!p-5" onSubmit={ev => { ev.preventDefault(); check() }}>
        <PaperQuestion num={at + 1} prompt={e.q} options={e.type === 'choice' ? e.options : undefined} value={value}
          onChange={v => (e.type === 'choice' ? check(v) : setValue(v))}
          checked={checked === null ? undefined : { right: checked, answer: answerOf(e), explain: e.explain }} />
      </form>
      {checked === null
        ? e.type === 'input' && <button type="button" onClick={() => check()} disabled={!value?.trim()} className="btn-mint self-start disabled:opacity-50">{t('practice.check')}</button>
        : <button ref={nextRef} type="button" onClick={next} className="btn-mint self-start">{t('common.next')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} /></button>}
    </div>
  )
}
