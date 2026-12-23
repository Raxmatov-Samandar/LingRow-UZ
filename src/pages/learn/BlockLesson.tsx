// /learn/:stage/:blockId — blok darsi: chapda qoida va mavzu so'zlari, o'ngda mashqlar.
// Kontent ilovadagi dars bilan bir xil (scripts/path/make_path_data.py).
import { useMemo, useRef, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowLeft, Volume2, X, Check } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { NextUp } from '@/components/path/parts'
import { PaperQuestion } from '@/components/path/PaperQuestion'
import { LESSON_PASS, findBlock, passedAt, type Block, type Level } from '@/lib/path/levels'
import { stepAfter } from '@/lib/path/types'
import { useLevelsPath } from '@/lib/path/usePath'
import { useActivity } from '@/store/activity'
import { useProgress } from '@/store/progress'
import { useSteps } from '@/store/steps'
import { cn } from '@/lib/cn'
import { exerciseKey, historyNow, remember } from '@/lib/adaptive'
import { isRight, loadLessons, type Exercise, type LessonData } from '@/lib/path/exercise'
import { useHistory } from '@/lib/path/useLearner'
import { guessOf, learn } from '@/lib/skills'
import { shuffle } from '@/lib/shuffle'

/** Birinchi marta dars tartibida, qayta ishlaganda avval xato qilingan mashqlar. */
const retryOrder = (all: Exercise[], key: (e: Exercise) => string) => {
  const h = historyNow(), failed = (e: Exercise) => (h[key(e)]?.[0] ?? 9) < 1
  return [...all.filter(failed), ...shuffle(all.filter(e => !failed(e)))]
}

const PASS_XP = 20

function speak(text: string) {
  if (!('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = 'en-US'
  u.rate = 0.85
  window.speechSynthesis.speak(u)
}

export function BlockLesson() {
  const { t } = useTranslation()
  const { stage, blockId } = useParams()
  const found = findBlock(blockId)
  const { data, isError } = useQuery({
    queryKey: ['block-lessons', found?.level.id], queryFn: () => loadLessons(found!.level.id), enabled: !!found, staleTime: Infinity,
  })
  if (!found || found.level.id !== stage) return <Navigate to="/learn" replace />
  const lesson = data?.[found.block.id]
  return (
    <>
      <Cosmos />
      <AppShell>
        {lesson ? <LessonView key={found.block.id} level={found.level} block={found.block} lesson={lesson} />
          : <p role="status" className="m-auto text-sm text-slate-300">{isError ? t('path.loadError') : t('common.loading')}</p>}
      </AppShell>
    </>
  )
}

function LessonView({ level, block, lesson }: { level: Level; block: Block; lesson: LessonData }) {
  const { t, i18n } = useTranslation()
  const ru = i18n.language.startsWith('ru')
  const stepId = `lesson:${block.id}`
  const [tab, setTab] = useState<'rule' | 'words'>('rule')
  const [answers, setAnswers] = useState<Record<number, string>>({})
  const [submitted, setSubmitted] = useState(false)
  const best = useSteps(s => s.results[stepId])
  const save = useSteps(s => s.save)
  const log = useActivity(s => s.log)
  const addXp = useProgress(s => s.addXp)
  const { stages, loading } = useLevelsPath()
  const resultRef = useRef<HTMLDivElement>(null)

  const exKey = (e: Exercise) => exerciseKey(block.id, e.q)
  const history = useHistory()
  const newWords = lesson.words.filter(([en]) => !history[en])
  const [exercises, setExercises] = useState(() => (best ? retryOrder(lesson.exercises, exKey) : lesson.exercises))
  const total = exercises.length
  const answered = exercises.filter((_, i) => answers[i]?.trim()).length
  const correct = useMemo(() => exercises.filter((e, i) => isRight(e, answers[i])).length, [exercises, answers])
  const passed = passedAt(LESSON_PASS, { correct, total })
  const stage = stages.find(s => s.id === level.id)
  const next = stage && !loading ? stepAfter(stage, stepId) : null

  const submit = () => {
    setSubmitted(true)
    if (passed && !passedAt(LESSON_PASS, best)) addXp(PASS_XP)
    save(stepId, correct, total)
    remember(Object.fromEntries(exercises.map((e, i) => [exKey(e), isRight(e, answers[i])])))
    learn(exercises.map((e, i) => ({ lesson: block.id, ok: isRight(e, answers[i]), guess: guessOf(e), item: exKey(e) })))
    log('lesson_completed', { lesson: lesson.title, block: block.id, correct, total })
    requestAnimationFrame(() => resultRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }))
  }
  const retry = () => { setExercises(retryOrder(lesson.exercises, exKey)); setAnswers({}); setSubmitted(false) }

  return (
    <>
      <div className="glass-panel shrink-0 px-4 py-3 flex items-center gap-3">
        <Link to={`/learn/${level.id}`} aria-label={t('path.backToLessons')} className="grid place-items-center w-9 h-9 shrink-0 rounded-xl bg-white/8 hover:bg-white/15 text-white transition">
          <ArrowLeft className="w-4 h-4" />
        </Link>
        <div className="min-w-0 flex-1">
          <p className="text-[11px] text-slate-400 truncate">{t(`path.stage.${level.id}`)} · {t('path.unitN', { n: block.n })}</p>
          <h1 lang="uz" className="text-sm font-bold text-white truncate">{block.topic}</h1>
        </div>
        {best && <span className="hidden sm:inline text-[11px] text-slate-400">{t('dtm.history.school.best', { c: best.correct, n: best.total })}</span>}
        <span className="text-xs text-slate-400 whitespace-nowrap">{t('dtm.history.school.answered', { n: answered, total })}</span>
      </div>

      <section className="grid lg:grid-cols-[minmax(0,1.08fr)_minmax(0,1fr)] grid-cols-1 gap-5 flex-1 min-h-0 content-start lg:content-stretch lg:overflow-hidden overflow-y-auto">
        <article className="paper-panel min-w-0 lg:overflow-auto lg:!px-8">
          <div role="group" aria-label={t('path.view')} className="mb-5 inline-flex rounded-xl border border-slate-300 bg-white/50 p-1">
            {(['rule', 'words'] as const).map(x => (
              <button key={x} type="button" aria-pressed={tab === x} onClick={() => setTab(x)}
                      className={cn('rounded-lg px-3.5 py-1.5 text-sm transition', tab === x ? 'bg-blue-600 font-semibold text-white' : 'text-slate-700 hover:text-slate-900')}>
                {t(x === 'rule' ? 'path.rule' : 'path.words', { n: lesson.words.length })}
              </button>
            ))}
          </div>
          {tab === 'rule' ? <Rule lesson={lesson} /> : (<>
            <div className="mb-3 flex flex-wrap items-center gap-3 rounded-xl border border-slate-300 bg-white/60 px-3.5 py-2.5">
              <p className="min-w-0 flex-1 text-[13.5px] leading-relaxed text-slate-700">{newWords.length ? t('practice.wordsHint') : t('practice.wordsAdded')}</p>
              {newWords.length > 0 && (
                <button type="button" onClick={() => remember(Object.fromEntries(newWords.map(([en]) => [en, true])))}
                        className="rounded-lg bg-blue-600 px-3 py-1.5 text-sm font-semibold text-white hover:bg-blue-700 active:scale-[0.97]">{t('practice.addWords', { n: newWords.length })}</button>
              )}
            </div>
            <ul className="divide-y divide-slate-300/80">
              {lesson.words.map(([en, ipa, uz, rus]) => (
                <li key={en} className="flex items-center gap-3 py-2.5">
                  <button type="button" onClick={() => speak(en)} aria-label={t('ui.lsn.hear', { w: en })}
                          className="grid place-items-center w-9 h-9 shrink-0 rounded-lg bg-blue-600/10 text-blue-700 hover:bg-blue-600/20 active:scale-95 transition">
                    <Volume2 aria-hidden className="w-4 h-4" />
                  </button>
                  <span className="min-w-0 flex-1">
                    <b lang="en" className="text-[15px] text-slate-900">{en}</b> <span className="text-[13px] text-slate-500">{ipa}</span>
                    <span lang={ru ? 'ru' : 'uz'} className="block text-[14px] text-slate-700">{ru ? rus : uz}</span>
                  </span>
                </li>
              ))}
            </ul>
          </>)}
        </article>

        <aside className="paper-panel min-w-0 lg:overflow-auto flex flex-col gap-4">
          <div>
            <h2 className="text-lg font-bold text-slate-900">{t('path.exercises')}</h2>
            <p className="text-[13px] text-slate-600">{t('path.passHint', { c: Math.ceil(LESSON_PASS * total), n: total })}</p>
          </div>
          {exercises.map((e, i) => (
            <PaperQuestion key={i} num={i + 1} prompt={e.q} options={e.type === 'choice' ? e.options : undefined}
              value={answers[i]} onChange={v => setAnswers(a => ({ ...a, [i]: v }))}
              checked={submitted ? { right: isRight(e, answers[i]), answer: e.type === 'choice' ? e.options[e.answer] : e.answers[0], explain: e.explain } : undefined} />
          ))}
          {submitted ? (
            <div ref={resultRef} data-testid="result" className={cn('flex flex-col gap-3 rounded-2xl border-2 p-4', passed ? 'border-emerald-500/50 bg-emerald-500/10' : 'border-amber-500/50 bg-amber-500/10')}>
              <div>
                <p className={cn('text-lg font-extrabold', passed ? 'text-emerald-700' : 'text-amber-700')}>{t('dtm.history.school.result', { c: correct, n: total })}</p>
                <p className="mt-1 text-sm text-slate-700">{passed ? t('path.lessonPassed') : t('path.lessonFailed')}</p>
              </div>
              <NextUp next={next} tone="paper" />
              <button type="button" onClick={retry} className="self-start rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-800 hover:bg-slate-100 active:scale-[0.97]">
                {t('dtm.history.school.retry')}
              </button>
            </div>
          ) : (
            <button type="button" onClick={submit} disabled={answered < total}
                    className="rounded-xl bg-blue-600 px-4 py-2.5 font-semibold text-white hover:bg-blue-700 active:scale-[0.98] disabled:opacity-50">
              {answered < total ? t('path.answersLeft', { n: total - answered }) : t('dtm.history.school.check')}
            </button>
          )}
        </aside>
      </section>
    </>
  )
}

function Rule({ lesson }: { lesson: LessonData }) {
  const { t } = useTranslation()
  return (
    <div lang="uz" className="text-[15px] leading-[1.75] text-slate-800">
      <h2 className="mb-3 text-2xl font-bold text-slate-900">{lesson.title}</h2>
      <p className="mb-4">{lesson.intro}</p>
      {lesson.sections.map((s, i) => (
        <section key={i} className="mb-6">
          <h3 className="mb-1 text-[17px] font-bold text-slate-900">{s.heading}</h3>
          {s.text && <p className="mb-3">{s.text}</p>}
          {s.table.length > 0 && (
            <div className="my-3 overflow-x-auto rounded-xl border border-slate-300 bg-white/60">
              <table className="w-full text-left text-[14px] leading-6">
                <thead><tr className="border-b border-slate-300 text-[12px] text-slate-600">
                  {s.table[0].map((h, j) => <th key={j} className="px-3 py-2 font-semibold">{h}</th>)}
                </tr></thead>
                <tbody className="divide-y divide-slate-200">
                  {s.table.slice(1).map((r, j) => <tr key={j}>{r.map((c, k) => <td key={k} className="px-3 py-2 align-top">{c}</td>)}</tr>)}
                </tbody>
              </table>
            </div>
          )}
          <ul className="flex flex-col gap-2">
            {s.examples.map(([en, uz], j) => (
              <li key={j} className="rounded-xl border border-slate-300 bg-white/70 px-3.5 py-2">
                <span lang="en" className="block font-semibold text-slate-900">{en}</span>
                <span className="block text-[14px] text-slate-600">{uz}</span>
              </li>
            ))}
          </ul>
        </section>
      ))}
      {lesson.mistakes.length > 0 && (
        <section>
          <h3 className="mb-2 text-[17px] font-bold text-slate-900">{t('path.mistakes')}</h3>
          <ul className="flex flex-col gap-2">
            {lesson.mistakes.map(([wrong, right, why], i) => (
              <li key={i} className="rounded-xl border border-amber-400/70 bg-amber-100/70 px-3.5 py-2.5 text-[14.5px] leading-7">
                <span lang="en" className="flex items-start gap-2 text-rose-700"><X aria-hidden className="mt-1.5 w-4 h-4 shrink-0" /><span className="line-through">{wrong}</span></span>
                <span lang="en" className="flex items-start gap-2 font-semibold text-emerald-800"><Check aria-hidden className="mt-1.5 w-4 h-4 shrink-0" />{right}</span>
                <span className="block text-[13.5px] text-slate-700">{why}</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  )
}
