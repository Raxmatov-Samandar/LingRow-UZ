// =============================================================================
// DTM fan darsi (ingliz tili, ona tili): chapda qoida va yechilgan misollar,
// o'ngda test (matnli mavzularda har matn o'z savollari tepasida turadi).
// =============================================================================
import { createContext, useContext, useEffect, useRef, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { AlertTriangle, ArrowLeft } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { topicQuestions, type LessonBlock, type LessonExample, type LessonPassage, type LessonTopic } from '@/data/dtm/lesson'
import type { BankQuestion } from '@/data/dtm/english'
import { shuffle } from '@/data/dtm/history'
import { passedOf } from '@/data/dtm/school'
import { addXp, TOPIC_XP } from '@/store/progress'
import type { LessonStore } from '@/store/mathLessons'
import { useActivity } from '@/store/activity'
import { learnDtm } from '@/lib/dtmModel'

export interface LessonSubject {
  key: 'english' | 'native'
  topics: LessonTopic[]
  store: LessonStore
  /** Misol, savol va ajratilgan bo'laklar tili; qoida va izoh doim o'zbekcha. */
  lang: 'en' | 'uz'
}

const LangContext = createContext<LessonSubject['lang']>('uz')

export function TopicLesson({ subject }: { subject: LessonSubject }) {
  const { id } = useParams()
  const topic = subject.topics.find(tp => tp.id === id)
  if (!topic) return <Navigate to={`/dtm/${subject.key}`} replace />
  return (
    <LangContext.Provider value={subject.lang}>
      <Lesson key={topic.id} topic={topic} subject={subject} />
    </LangContext.Provider>
  )
}

/** O'zbekcha matn; **...** ichi — ajratilgan (fan tilidagi) bo'lak. */
function Rich({ children }: { children: string }) {
  const lang = useContext(LangContext)
  return (
    <span lang="uz">
      {children.split(/\*\*(.+?)\*\*/).map((p, i) => (i % 2 ? <b key={i} lang={lang} className="font-semibold text-slate-900">{p}</b> : p))}
    </span>
  )
}

const mix = (topic: LessonTopic) => Object.fromEntries(topicQuestions(topic).map(q => [q.id, shuffle(q.options)]))

function Lesson({ topic, subject }: { topic: LessonTopic; subject: LessonSubject }) {
  const { key, topics, store: useLessons } = subject
  const { t } = useTranslation()
  const log = useActivity(s => s.log)
  const save = useLessons(s => s.save)
  const best = useLessons(s => s.results[topic.id])
  const [options, setOptions] = useState(() => mix(topic))
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [submitted, setSubmitted] = useState(false)
  const questionsRef = useRef<HTMLElement>(null)
  const resultRef = useRef<HTMLDivElement>(null)

  const questions = topicQuestions(topic)
  const total = questions.length
  const correct = questions.filter(q => answers[q.id] === q.options[0]).length
  const answered = Object.keys(answers).length
  const passed = passedOf({ correct, total })
  const at = topics.indexOf(topic)
  const prev = topics[at - 1]
  const next = topics[at + 1]
  const title = t(`dtm.${key}.t.${topic.id}`)

  const [won, setWon] = useState(false)
  const submit = () => {
    setSubmitted(true)
    const first = passed && !passedOf(best)
    setWon(first)
    if (first) addXp(TOPIC_XP)
    save(topic.id, correct, total)
    learnDtm(questions.map(q => ({ id: q.id, topic: `${key}-${topic.id}`, ok: answers[q.id] === q.options[0] })))
    log('quiz_submitted', { source: `dtm_${key}`, topic: topic.id, correct, total, passed })
  }
  useEffect(() => {
    if (submitted) resultRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [submitted])
  const retry = () => {
    setAnswers({})
    setOptions(mix(topic))
    setSubmitted(false)
    questionsRef.current?.firstElementChild?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="flex items-center gap-3 flex-wrap">
          <Link to={`/dtm/${key}`} aria-label={t('dtm.history.school.backList')}
                className="grid place-items-center w-9 h-9 rounded-xl border border-white/12 bg-white/[0.05] text-slate-200 hover:bg-white/[0.1] active:scale-[0.97]">
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="min-w-0 flex-1">
            <p className="text-[11px] text-slate-400 truncate">{t(`dtm.${key}.title`)}</p>
            <p className="text-sm font-bold text-white truncate">{at + 1}. {title}</p>
          </div>
          {best && <span className="hidden sm:inline text-[11px] text-slate-400">{t('dtm.history.school.best', { c: best.correct, n: best.total })}</span>}
          <span className="text-xs text-slate-400">{t('dtm.history.school.answered', { n: answered, total })}</span>
        </div>

        <section className="grid lg:grid-cols-[minmax(0,1.08fr)_minmax(0,1fr)] grid-cols-1 gap-5 flex-1 min-h-0 content-start lg:content-stretch lg:overflow-hidden overflow-y-auto">
          <article className="paper-panel min-w-0 lg:overflow-auto lg:!px-8">
            <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">
              {t('dtm.history.school.topicN', { n: at + 1 }).toUpperCase()}
            </p>
            <h2 className="text-2xl font-bold text-slate-900 mb-3">{title}</h2>
            <div className="text-[15px] leading-[1.75] text-slate-800">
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
            {topic.groups.map((g, gi) => (
              <div key={gi} className="flex flex-col gap-4">
                {g.passage && <Passage p={g.passage} />}
                {g.questions.map(q => (
                  <QuestionCard key={q.id} num={questions.indexOf(q) + 1} q={q} options={options[q.id]} value={answers[q.id]}
                                submitted={submitted} onChange={v => setAnswers(a => ({ ...a, [q.id]: v }))} />
                ))}
              </div>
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
                    <Link to={`/dtm/${key}/${next.id}`}
                          className="rounded-lg px-3 py-1.5 text-sm bg-blue-600 hover:bg-blue-700 text-white font-semibold active:scale-[0.97]">
                      {t('dtm.history.school.next')} →
                    </Link>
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
              {prev ? <Link to={`/dtm/${key}/${prev.id}`} className="text-slate-600 hover:text-slate-900">← {at}. {t(`dtm.${key}.t.${prev.id}`)}</Link> : <span />}
              {next && <Link to={`/dtm/${key}/${next.id}`} className="text-slate-600 hover:text-slate-900 text-right">{at + 2}. {t(`dtm.${key}.t.${next.id}`)} →</Link>}
            </div>
          </aside>
        </section>
      </AppShell>
    </>
  )
}

function Block({ b }: { b: LessonBlock }) {
  switch (b.t) {
    case 'h': return <h3 className="text-[16px] font-bold text-slate-900 mt-5 mb-1"><Rich>{b.x}</Rich></h3>
    case 'p': return <p className="mb-3"><Rich>{b.x}</Rich></p>
    case 'w': return (
      <div className="my-3 flex gap-2.5 rounded-xl border border-amber-400/70 bg-amber-100/70 px-3.5 py-2.5 text-[14.5px] leading-7">
        <AlertTriangle aria-hidden className="mt-1.5 w-4 h-4 shrink-0 text-amber-600" />
        <div className="min-w-0"><Rich>{b.x}</Rich></div>
      </div>
    )
    case 'l': return (
      <ul className="mb-3 list-disc pl-5 space-y-1">
        {b.items.map((x, i) => <li key={i}><Rich>{x}</Rich></li>)}
      </ul>
    )
    case 'tb': return (
      <div className="my-3 overflow-x-auto rounded-xl border border-slate-300 bg-white/60">
        <table className="w-full text-left text-[14px] leading-6">
          <thead>
            <tr className="border-b border-slate-300 text-[12px] text-slate-600">
              {b.head.map((h, i) => <th key={i} className="px-3 py-2 font-semibold"><Rich>{h}</Rich></th>)}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-200">
            {b.rows.map((r, i) => (
              <tr key={i}>{r.map((c, j) => <td key={j} className="px-3 py-2 align-top"><Rich>{c}</Rich></td>)}</tr>
            ))}
          </tbody>
        </table>
      </div>
    )
  }
}

function Example({ n, e }: { n: number; e: LessonExample }) {
  const lang = useContext(LangContext)
  const { t } = useTranslation()
  return (
    <div className="rounded-xl border border-slate-300 bg-white/70 p-4 text-[15px] leading-7 text-slate-800">
      <p><b className="mr-2 text-slate-900">{t('dtm.math.exampleN', { n })}</b><span lang={lang}>{e.q}</span></p>
      <ol className="mt-2 list-decimal pl-5 space-y-1">
        {e.steps.map((s, i) => <li key={i}><Rich>{s}</Rich></li>)}
      </ol>
      <p className="mt-2 font-semibold text-emerald-800">{t('dtm.math.answer')} <span lang={lang}>{e.answer}</span></p>
    </div>
  )
}

function Passage({ p }: { p: LessonPassage }) {
  const lang = useContext(LangContext)
  return (
    <div lang={lang} className="rounded-xl border border-blue-300/70 bg-blue-50/80 p-4 text-[15px] leading-7 text-slate-800">
      <h3 className="mb-1.5 font-bold text-slate-900">{p.title}</h3>
      {p.text.split('\n\n').map((x, i) => <p key={i} className="mb-2 last:mb-0">{x}</p>)}
    </div>
  )
}

function QuestionCard({ num, q, options, value, submitted, onChange }: {
  num: number
  q: BankQuestion
  options: string[]
  value: string | undefined
  submitted: boolean
  onChange: (v: string) => void
}) {
  const lang = useContext(LangContext)
  const { t } = useTranslation()
  const answer = q.options[0]
  const right = submitted && value === answer
  const wrong = submitted && !right
  const cols = Math.max(...options.map(o => o.length)) > 16 ? 'grid-cols-1' : 'grid-cols-2'
  // Cloze savolida matn yo'q, faqat bo'sh joy raqami — u savol raqamining o'zi.
  const gap = /^\(\d+\)$/.test(q.q)
  return (
    <div className={`rounded-xl p-3.5 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10' : wrong ? 'border-rose-500/60 bg-rose-500/10' : 'border-slate-300 bg-white/60'}`}>
      <p className="mb-2.5 text-[15px] leading-7 text-slate-800">
        <b className="text-slate-900 mr-2">{gap ? q.q : `${num}.`}</b>{!gap && <span lang={lang}>{q.q}</span>}
      </p>
      <div lang={lang} className={`grid gap-1.5 ${cols}`}>
        {options.map((o, i) => (
          <button key={o} type="button" disabled={submitted} onClick={() => onChange(o)} aria-pressed={value === o}
                  className={`flex items-center gap-2 text-left rounded-lg px-3 py-2 text-[14.5px] border transition disabled:cursor-default
                              ${submitted && o === answer ? 'bg-emerald-600 border-emerald-700 text-white'
                                : value === o ? (submitted ? 'bg-rose-500 border-rose-600 text-white' : 'bg-blue-600 border-blue-700 text-white')
                                : 'border-slate-300 text-slate-800 bg-white hover:bg-slate-100'}`}>
            <span className="font-semibold">{'ABCD'[i]})</span><span className="min-w-0">{o}</span>
          </button>
        ))}
      </div>
      {submitted && (
        <p className="mt-2.5 text-[14px] leading-6 text-slate-700">
          {value === undefined && <span className="font-semibold text-rose-700">{t('dtm.history.school.noAnswer')} </span>}
          <b>{t('dtm.english.why')}</b> <Rich>{q.note}</Rich>
        </p>
      )}
    </div>
  )
}
