// =============================================================================
// DTM Matematika darsi: chapda qoida va yechilgan misollar, o'ngda 10 ta test.
// =============================================================================
import { useEffect, useMemo, useRef, useState } from 'react'
import { Link, Navigate, useNavigate, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { AlertTriangle, ArrowLeft } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { MathFormula, MathText } from '@/components/ui/MathText'
import { MathCircle, MathGraph } from '@/components/ui/MathGraph'
import { MATH_TOPICS, mathTopic, type MathBlock, type MathExample, type MathQuestion, type MathTopic } from '@/data/dtm/math'
import { passedOf } from '@/data/dtm/school'
import { useMathLessons } from '@/store/mathLessons'
import { addXp, TOPIC_XP } from '@/store/progress'
import { useActivity } from '@/store/activity'
import { learnDtm } from '@/lib/dtmModel'

export function DtmMathLesson() {
  const topic = mathTopic(Number(useParams().n))
  if (!topic) return <Navigate to="/dtm/math" replace />
  return <Lesson key={topic.id} topic={topic} />
}

function Lesson({ topic }: { topic: MathTopic }) {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const log = useActivity(s => s.log)
  const save = useMathLessons(s => s.save)
  const best = useMathLessons(s => s.results[topic.id])
  const [answers, setAnswers] = useState<Record<number, number>>({})
  const [submitted, setSubmitted] = useState(false)
  const questionsRef = useRef<HTMLElement>(null)
  const resultRef = useRef<HTMLDivElement>(null)

  const total = topic.questions.length
  const correct = useMemo(() => topic.questions.filter((q, i) => answers[i] === q.answer).length, [answers, topic])
  const answered = Object.keys(answers).length
  const passed = passedOf({ correct, total })
  const at = MATH_TOPICS.indexOf(topic)
  const prev = MATH_TOPICS[at - 1]
  const next = MATH_TOPICS[at + 1]

  const [won, setWon] = useState(false)
  const submit = () => {
    setSubmitted(true)
    const first = passed && !passedOf(best)
    setWon(first)
    if (first) addXp(TOPIC_XP)
    save(topic.id, correct, total)
    learnDtm(topic.questions.map((q, i) => ({ id: `${topic.id}-${i}`, topic: topic.id, ok: answers[i] === q.answer })))
    log('quiz_submitted', { source: 'dtm_math', topic: topic.id, correct, total, passed })
  }
  useEffect(() => {
    if (submitted) resultRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [submitted])
  const retry = () => {
    setAnswers({})
    setSubmitted(false)
    questionsRef.current?.firstElementChild?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="flex items-center gap-3 flex-wrap">
          <Link to="/dtm/math" aria-label={t('dtm.history.school.backList')}
                className="grid place-items-center w-9 h-9 rounded-xl border border-white/12 bg-white/[0.05] text-slate-200 hover:bg-white/[0.1] active:scale-[0.97]">
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="min-w-0 flex-1">
            <p className="text-[11px] text-slate-400 truncate">{t('dtm.math.title')}</p>
            <p className="text-sm font-bold text-white truncate" lang="uz">{topic.n}. {topic.title}</p>
          </div>
          {best && <span className="hidden sm:inline text-[11px] text-slate-400">{t('dtm.history.school.best', { c: best.correct, n: best.total })}</span>}
          <span className="text-xs text-slate-400">{t('dtm.history.school.answered', { n: answered, total })}</span>
        </div>

        <section className="grid lg:grid-cols-[minmax(0,1.08fr)_minmax(0,1fr)] grid-cols-1 gap-5 flex-1 min-h-0 content-start lg:content-stretch lg:overflow-hidden overflow-y-auto">
          <article className="paper-panel min-w-0 lg:overflow-auto lg:!px-8">
            <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">
              {t('dtm.history.school.topicN', { n: topic.n }).toUpperCase()}
            </p>
            <h2 className="text-2xl font-bold text-slate-900 mb-3" lang="uz">{topic.title}</h2>
            <div className="text-[15.5px] leading-[1.85] text-slate-800">
              {topic.theory.map((b, i) => <Block key={i} b={b} />)}
            </div>

            <h3 className="text-[18px] font-bold text-slate-900 mt-7 mb-3">{t('dtm.math.examples')}</h3>
            <div className="flex flex-col gap-3">
              {topic.examples.map((e, i) => <Example key={i} n={i + 1} e={e} />)}
            </div>
          </article>

          <aside ref={questionsRef} className="paper-panel min-w-0 lg:overflow-auto flex flex-col gap-4">
            <p className="text-[10px] tracking-[0.25em] text-slate-500">
              {t('dtm.history.school.questions', { a: 1, b: total }).toUpperCase()}
            </p>
            {topic.questions.map((q, i) => (
              <QuestionCard key={i} num={i + 1} q={q} value={answers[i]} submitted={submitted}
                            onChange={v => setAnswers(a => ({ ...a, [i]: v }))} />
            ))}

            {submitted ? (
              <div ref={resultRef} className={`rounded-2xl p-4 border-2 ${passed ? 'border-emerald-500/50 bg-emerald-500/10' : 'border-amber-500/50 bg-amber-500/10'}`}>
                <p className={`text-lg font-extrabold ${passed ? 'text-emerald-700' : 'text-amber-700'}`}>
                  {t('dtm.history.school.result', { c: correct, n: total })}
                </p>
                <p className="text-sm text-slate-700 mt-1">{passed ? t('dtm.history.school.passed') : t('dtm.math.failed')}{won && <b className="ml-1.5 whitespace-nowrap text-emerald-700">+{TOPIC_XP} XP</b>}</p>
                <div className="mt-3 flex gap-2 flex-wrap">
                  <button type="button" onClick={retry}
                          className="rounded-lg px-3 py-1.5 text-sm border border-slate-300 bg-white hover:bg-slate-100 text-slate-800 active:scale-[0.97]">
                    {t('dtm.history.school.retry')}
                  </button>
                  {next && (
                    <button type="button" onClick={() => navigate(`/dtm/math/${next.n}`)}
                            className="rounded-lg px-3 py-1.5 text-sm bg-blue-600 hover:bg-blue-700 text-white font-semibold active:scale-[0.97]">
                      {t('dtm.history.school.next')} →
                    </button>
                  )}
                </div>
              </div>
            ) : (
              <button type="button" onClick={submit} disabled={answered === 0}
                      className="rounded-xl px-4 py-2.5 bg-blue-600 hover:bg-blue-700 text-white font-semibold disabled:opacity-50 active:scale-[0.98]">
                {t('dtm.history.school.check')}
              </button>
            )}

            <div className="flex justify-between gap-2 text-[12px] pt-1">
              {prev ? <Link lang="uz" to={`/dtm/math/${prev.n}`} className="text-slate-600 hover:text-slate-900">← {prev.n}. {prev.title}</Link> : <span />}
              {next && <Link lang="uz" to={`/dtm/math/${next.n}`} className="text-slate-600 hover:text-slate-900 text-right">{next.n}. {next.title} →</Link>}
            </div>
          </aside>
        </section>
      </AppShell>
    </>
  )
}

function Block({ b }: { b: MathBlock }) {
  switch (b.t) {
    case 'h': return <h3 className="text-[16px] font-bold text-slate-900 mt-5 mb-1"><MathText>{b.x}</MathText></h3>
    case 'p': return <p className="mb-3"><MathText>{b.x}</MathText></p>
    case 'f': return (
      <div className="my-3 rounded-xl border border-blue-300/70 bg-blue-50/80 px-3 text-slate-900"><MathFormula>{b.x}</MathFormula></div>
    )
    case 'w': return (
      <div className="my-3 flex gap-2.5 rounded-xl border border-amber-400/70 bg-amber-100/70 px-3.5 py-2.5 text-[14.5px] leading-7">
        <AlertTriangle aria-hidden className="mt-1.5 w-4 h-4 shrink-0 text-amber-600" />
        <div className="min-w-0"><MathText>{b.x}</MathText></div>
      </div>
    )
    case 'g': return <MathGraph g={b} />
    case 'c': return <MathCircle c={b} />
    case 'l': return (
      <ul className="mb-3 list-disc pl-5 space-y-1">
        {b.items.map((x, i) => <li key={i}><MathText>{x}</MathText></li>)}
      </ul>
    )
    case 'tb': return (
      <div className="my-3 overflow-x-auto rounded-xl border border-slate-300 bg-white/60">
        <table className="w-full text-left text-[14px] leading-6 [&_td:not(:last-child)_.katex]:whitespace-nowrap">
          <thead>
            <tr className="border-b border-slate-300 text-[12px] text-slate-600">
              {b.head.map((h, i) => <th key={i} className="px-3 py-2 font-semibold"><MathText>{h}</MathText></th>)}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-200">
            {b.rows.map((r, i) => (
              <tr key={i}>{r.map((c, j) => <td key={j} className="px-3 py-2 align-middle"><MathText>{c}</MathText></td>)}</tr>
            ))}
          </tbody>
        </table>
      </div>
    )
  }
}

function Example({ n, e }: { n: number; e: MathExample }) {
  const { t } = useTranslation()
  return (
    <div className="rounded-xl border border-slate-300 bg-white/70 p-4 text-[15px] text-slate-800">
      <p className="leading-8"><b className="mr-2 text-slate-900">{t('dtm.math.exampleN', { n })}</b><MathText>{e.prompt}</MathText></p>
      <ol className="mt-2 list-decimal pl-5 space-y-1 leading-10">
        {e.steps.map((s, i) => <li key={i}><MathText>{s}</MathText></li>)}
      </ol>
      <p className="mt-2 leading-8 font-semibold text-emerald-800">{t('dtm.math.answer')} <MathText>{e.answer}</MathText></p>
    </div>
  )
}

function QuestionCard({ num, q, value, submitted, onChange }: {
  num: number
  q: MathQuestion
  value: number | undefined
  submitted: boolean
  onChange: (v: number) => void
}) {
  const { t } = useTranslation()
  const right = submitted && value === q.answer
  const wrong = submitted && !right
  // Uzun ifodali variantlar tor ustunda ikki qatorli to'rga sig'maydi.
  const size = Math.max(...q.options.map(x => x.replace(/\\(infty|pi)/g, 'oo').replace(/\\(alpha|beta|pm|circ|sqrt)/g, 'o').replace(/\\(arc)?(sin|cos|tg|ctg)/g, '$1$2').replace(/\\[a-z]+|[${}\\]/g, '').length))
  const cols = size > 18 ? 'grid-cols-1 sm:grid-cols-2 lg:grid-cols-1' : size > 8 ? 'grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 min-[1440px]:grid-cols-2' : 'grid-cols-2'
  return (
    <div className={`rounded-xl p-3.5 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10' : wrong ? 'border-rose-500/60 bg-rose-500/10' : 'border-slate-300 bg-white/60'}`}>
      <div className="mb-2.5 text-[15px] leading-8 text-slate-800">
        <b className="text-slate-900 mr-2">{num}.</b><MathText>{q.prompt}</MathText>
      </div>
      <div className={`grid gap-1.5 ${cols}`}>
        {q.options.map((o, i) => (
          <button key={i} type="button" disabled={submitted} onClick={() => onChange(i)} aria-pressed={value === i}
                  className={`flex items-center gap-2 text-left rounded-lg px-3 py-2 text-[14.5px] border transition disabled:cursor-default
                              ${submitted && i === q.answer ? 'bg-emerald-600 border-emerald-700 text-white'
                                : value === i ? (submitted ? 'bg-rose-500 border-rose-600 text-white' : 'bg-blue-600 border-blue-700 text-white')
                                : 'border-slate-300 text-slate-800 bg-white hover:bg-slate-100'}`}>
            <span className="font-semibold">{'ABCD'[i]})</span><MathText>{o}</MathText>
          </button>
        ))}
      </div>
      {submitted && (
        <div className="mt-2.5 text-[14px] leading-8 text-slate-700">
          {wrong && value === undefined && <span className="font-semibold text-rose-700">{t('dtm.history.school.noAnswer')} </span>}
          <b>{t('dtm.math.solution')}</b> <MathText>{q.explain}</MathText>
        </div>
      )}
    </div>
  )
}
