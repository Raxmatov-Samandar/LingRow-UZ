// DTM Tarix — maktab darsliklari bo'yicha darslar.
//   /dtm/history/school?grade=5      — sinf tanlash va mavzular ro'yxati
//   /dtm/history/school/:grade/:n    — mavzu: chapda matn, o'ngda savollar (IELTS Reading uslubida)
import { useEffect, useMemo, useRef, useState } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { useActivity } from '@/store/activity'
import { useHistorySchool } from '@/store/historySchool'
import {
  ALL_GRADES, PASS_SHARE, SCHOOL_GRADES, TF_OPTIONS, findTopic, gradeTopics, isCorrect,
  type SchoolQuestion, type SchoolTopic,
} from '@/data/dtm/school'

const BANNER = '/icons/dtm/history.svg'

// ───────────────────────── Sinflar va mavzular ─────────────────────────

export function DtmHistorySchool() {
  const { t } = useTranslation()
  const [params, setParams] = useSearchParams()
  const results = useHistorySchool(s => s.results)
  const requested = Number(params.get('grade'))
  const grade = SCHOOL_GRADES[requested] ? requested : Number(Object.keys(SCHOOL_GRADES)[0])
  const data = SCHOOL_GRADES[grade]
  const all = gradeTopics(data)
  const done = all.filter(tp => results[tp.id] && results[tp.id].correct >= Math.ceil(PASS_SHARE * results[tp.id].total)).length

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage={BANNER}
                bannerTitle={t('dtm.history.school.title')} bannerSubtitle={t('dtm.history.school.sub')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 [&>*]:shrink-0 pb-6">
          <Link to="/dtm/history" className="text-xs text-slate-400 hover:text-white">← {t('dtm.history.title')}</Link>

          <div className="flex gap-2 flex-wrap">
            {ALL_GRADES.map(g => {
              const ready = !!SCHOOL_GRADES[g]
              return (
                <button key={g} type="button" disabled={!ready}
                  onClick={() => setParams({ grade: String(g) })}
                  className={`rounded-xl px-4 py-2 text-sm font-bold border transition active:scale-[0.97]
                    ${g === grade ? 'bg-cosmic-mint/20 border-cosmic-mint/60 text-cosmic-mint'
                      : 'border-white/12 text-slate-200 hover:bg-white/[0.06]'}
                    disabled:opacity-40 disabled:cursor-not-allowed`}>
                  {t('dtm.textbooks.grade', { n: g })}
                  {!ready && <span className="ml-1.5 text-[10px] font-medium">· {t('dtm.history.school.soon')}</span>}
                </button>
              )
            })}
          </div>

          <div className="glass-panel p-5">
            <div className="flex items-start justify-between gap-3 flex-wrap">
              <div>
                <h2 className="text-xl font-extrabold text-white">{t('dtm.textbooks.grade', { n: grade })} · {data.subject}</h2>
                <p className="text-xs text-slate-400 mt-1">{data.source}</p>
              </div>
              <span className="text-xs px-3 py-1 rounded-full bg-cosmic-mint/15 text-cosmic-mint border border-cosmic-mint/30 font-bold">
                {t('dtm.history.school.progress', { done, total: all.length })}
              </span>
            </div>
          </div>

          {data.chapters.map(ch => (
            <div key={ch.title}>
              <h3 className="text-sm font-bold text-white mb-2">{ch.title}</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                {ch.topics.map(tp => {
                  const r = results[tp.id]
                  const passed = r && r.correct >= Math.ceil(PASS_SHARE * r.total)
                  return (
                    <Link key={tp.id} to={`/dtm/history/school/${grade}/${tp.n}`}
                          className="glass-panel p-4 hover:bg-white/[0.05] transition block">
                      <p className="text-[10px] tracking-[0.2em] text-slate-400">{t('dtm.history.school.topicN', { n: tp.n })}</p>
                      <p className="text-sm font-bold text-white mt-1 leading-snug">{tp.title}</p>
                      <p className={`mt-2 text-[11px] font-semibold ${passed ? 'text-cosmic-mint' : r ? 'text-amber-300' : 'text-slate-500'}`}>
                        {r ? t('dtm.history.school.done', { c: r.correct, n: r.total })
                           : t('dtm.history.school.questionsN', { n: tp.questions.length })}
                      </p>
                    </Link>
                  )
                })}
              </div>
            </div>
          ))}
        </section>
      </AppShell>
    </>
  )
}

// ───────────────────────── Mavzu (o'qish + savollar) ─────────────────────────

export function DtmHistorySchoolTopic() {
  const params = useParams()
  const found = findTopic(Number(params.grade), Number(params.n))
  const { t } = useTranslation()
  if (!found) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <section className="glass-panel p-6 text-slate-300">
            {t('dtm.history.school.notFound')} <Link to="/dtm/history/school" className="underline">{t('dtm.history.school.title')}</Link>
          </section>
        </AppShell>
      </>
    )
  }
  // key — mavzu almashganda javoblar nolga tushadi.
  return <TopicView key={found.topic.id} {...found} />
}

function TopicView({ grade, chapter, topic, prev, next }: NonNullable<ReturnType<typeof findTopic>>) {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const log = useActivity(s => s.log)
  const save = useHistorySchool(s => s.save)
  const best = useHistorySchool(s => s.results[topic.id])
  const [answers, setAnswers] = useState<Record<number, string | number>>({})
  const [submitted, setSubmitted] = useState(false)
  const textRef = useRef<HTMLElement>(null)
  const questionsRef = useRef<HTMLElement>(null)

  useEffect(() => { textRef.current?.scrollTo({ top: 0 }); questionsRef.current?.scrollTo({ top: 0 }) }, [topic.id])

  const total = topic.questions.length
  const correct = useMemo(() => topic.questions.filter((q, i) => isCorrect(q, answers[i])).length, [answers, topic])
  const answered = Object.keys(answers).length
  const passed = correct >= Math.ceil(PASS_SHARE * total)

  // Savollar turiga qarab guruhlanadi (IELTS'dagi kabi har guruh o'z ko'rsatmasi bilan).
  const groups = useMemo(() => {
    const out: { kind: SchoolQuestion['kind']; items: { q: SchoolQuestion; i: number }[] }[] = []
    topic.questions.forEach((q, i) => {
      const last = out[out.length - 1]
      if (last && last.kind === q.kind) last.items.push({ q, i })
      else out.push({ kind: q.kind, items: [{ q, i }] })
    })
    return out
  }, [topic])

  const submit = () => {
    setSubmitted(true)
    save(topic.id, correct, total)
    log('quiz_submitted', { source: 'dtm_history_school', topic: topic.id, correct, total, passed })
    questionsRef.current?.scrollTo({ top: questionsRef.current.scrollHeight, behavior: 'smooth' })
  }
  const retry = () => {
    setAnswers({})
    setSubmitted(false)
    questionsRef.current?.scrollTo({ top: 0, behavior: 'smooth' })
  }
  const go = (tp: SchoolTopic | null) => { if (tp) navigate(`/dtm/history/school/${grade.grade}/${tp.n}`) }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage={BANNER}
                bannerTitle={`${t('dtm.textbooks.grade', { n: grade.grade })} · ${grade.subject}`}
                bannerSubtitle={chapter.title} />

        <div className="flex items-center gap-2 flex-wrap mb-3">
          <Link to={`/dtm/history/school?grade=${grade.grade}`} className="text-xs text-slate-400 hover:text-white mr-auto">
            ← {t('dtm.history.school.backList')}
          </Link>
          {best && (
            <span className="text-[11px] text-slate-400">{t('dtm.history.school.best', { c: best.correct, n: best.total })}</span>
          )}
          <span className="text-xs text-slate-400">
            {t('dtm.history.school.answered', { n: answered, total })}
          </span>
          <button type="button" onClick={submit} disabled={submitted || answered === 0}
                  className="btn-primary text-xs px-4 py-1.5 disabled:opacity-50">
            {submitted ? t('dtm.history.school.result', { c: correct, n: total }) : t('dtm.history.school.check')}
          </button>
        </div>

        <section className="grid lg:grid-cols-2 grid-cols-1 gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <article ref={textRef} className="paper-panel overflow-auto">
            <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">{t('dtm.history.school.topicN', { n: topic.n }).toUpperCase()}</p>
            <h2 className="text-xl font-bold text-slate-900 mb-3">{topic.title}</h2>
            <div className="text-[14.5px] leading-7 text-slate-800">
              {topic.text.map((p, i) => p.startsWith('## ')
                ? <h3 key={i} className="text-[15px] font-bold text-slate-900 mt-4 mb-1">{p.slice(3)}</h3>
                : <p key={i} className="mb-3">{p}</p>)}
            </div>

            <InfoTable title={t('dtm.history.school.dates')} rows={topic.dates} />
            <InfoTable title={t('dtm.history.school.people')} rows={topic.people} />
            <InfoTable title={t('dtm.history.school.terms')} rows={topic.terms} />

            <p className="mt-5 text-[11px] text-slate-500">{t('dtm.history.school.source', { s: grade.source, n: topic.n })}</p>
          </article>

          <aside ref={questionsRef} className="paper-panel overflow-auto flex flex-col gap-4">
            <p className="text-[10px] tracking-[0.25em] text-slate-500">
              {t('dtm.history.school.questions', { a: 1, b: total }).toUpperCase()}
            </p>
            {groups.map(g => (
              <div key={g.items[0].i} className="flex flex-col gap-3">
                <div className="rounded-xl border border-slate-300 bg-white/70 p-3.5 text-[13px] leading-6 text-slate-800 whitespace-pre-line">
                  {g.kind === 'tf'
                    ? t('dtm.history.school.tfIntro', { a: g.items[0].i + 1, b: g.items[g.items.length - 1].i + 1 })
                    : t('dtm.history.school.mcqIntro', { a: g.items[0].i + 1, b: g.items[g.items.length - 1].i + 1 })}
                </div>
                {g.items.map(({ q, i }) => (
                  <QuestionCard key={i} num={i + 1} q={q} value={answers[i]} submitted={submitted}
                                onChange={v => setAnswers(a => ({ ...a, [i]: v }))} />
                ))}
              </div>
            ))}

            {submitted ? (
              <div className={`rounded-2xl p-4 border-2 ${passed ? 'border-emerald-500/50 bg-emerald-500/10' : 'border-amber-500/50 bg-amber-500/10'}`}>
                <p className={`text-lg font-extrabold ${passed ? 'text-emerald-700' : 'text-amber-700'}`}>
                  {t('dtm.history.school.result', { c: correct, n: total })}
                </p>
                <p className="text-sm text-slate-700 mt-1">{passed ? t('dtm.history.school.passed') : t('dtm.history.school.failed')}</p>
                <div className="mt-3 flex gap-2 flex-wrap">
                  <button type="button" onClick={retry}
                          className="rounded-lg px-3 py-1.5 text-sm border border-slate-300 bg-white hover:bg-slate-100 text-slate-800 active:scale-[0.97]">
                    {t('dtm.history.school.retry')}
                  </button>
                  {next && (
                    <button type="button" onClick={() => go(next)}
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
              {prev ? (
                <button type="button" onClick={() => go(prev)} className="text-slate-600 hover:text-slate-900 text-left">
                  ← {prev.n}. {prev.title}
                </button>
              ) : <span />}
              {next && (
                <button type="button" onClick={() => go(next)} className="text-slate-600 hover:text-slate-900 text-right">
                  {next.n}. {next.title} →
                </button>
              )}
            </div>
          </aside>
        </section>
      </AppShell>
    </>
  )
}

function InfoTable({ title, rows }: { title: string; rows: [string, string][] }) {
  if (!rows.length) return null
  return (
    <div className="mt-4">
      <p className="text-[11px] font-bold tracking-[0.15em] text-slate-600 mb-1.5">{title.toUpperCase()}</p>
      <div className="rounded-xl border border-slate-300 bg-white/60 divide-y divide-slate-200">
        {rows.map(([a, b]) => (
          <div key={a} className="grid grid-cols-[minmax(90px,34%)_1fr] gap-3 px-3 py-2 text-[13px]">
            <b className="text-slate-900">{a}</b>
            <span className="text-slate-700">{b}</span>
          </div>
        ))}
      </div>
    </div>
  )
}

function QuestionCard({ num, q, value, submitted, onChange }: {
  num: number
  q: SchoolQuestion
  value: string | number | undefined
  submitted: boolean
  onChange: (v: string | number) => void
}) {
  const { t } = useTranslation()
  const right = submitted && isCorrect(q, value)
  const wrong = submitted && !right
  const options: { label: string; value: string | number }[] = q.kind === 'tf'
    ? TF_OPTIONS.map(o => ({ label: o, value: o }))
    : (q.options ?? []).map((o, i) => ({ label: `${'ABCD'[i]}) ${o}`, value: i }))
  const answerLabel = q.kind === 'tf' ? String(q.answer) : `${'ABCD'[q.answer as number]}) ${q.options?.[q.answer as number]}`

  return (
    <div className={`rounded-xl p-3.5 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10'
                       : wrong ? 'border-rose-500/60 bg-rose-500/10'
                       : 'border-slate-300 bg-white/60'}`}>
      <p className="text-[13px] text-slate-800 mb-2 leading-snug">
        <b className="text-slate-900 mr-2">{num}.</b>{q.prompt}
      </p>
      <div className={`flex gap-1.5 flex-wrap ${q.kind === 'mcq' ? 'flex-col' : ''}`}>
        {options.map(o => {
          const selected = value === o.value
          const isAnswer = submitted && o.value === q.answer
          return (
            <button key={String(o.value)} type="button" disabled={submitted} onClick={() => onChange(o.value)}
                    className={`text-left rounded-lg px-3 py-1.5 text-[12.5px] transition
                                ${q.kind === 'mcq' ? 'w-full' : ''}
                                ${isAnswer ? 'bg-emerald-600 border border-emerald-700 text-white'
                                  : selected ? (submitted ? 'bg-rose-500 border border-rose-600 text-white' : 'bg-blue-600 border border-blue-700 text-white')
                                  : 'border border-slate-300 text-slate-700 bg-white hover:bg-slate-100'}
                                disabled:cursor-default`}>
              {o.label}
            </button>
          )
        })}
      </div>
      {submitted && (
        <p className="mt-2 text-[12px] leading-5 text-slate-700">
          {wrong && value === undefined && <span className="font-semibold text-rose-700">{t('dtm.history.school.noAnswer')} </span>}
          {wrong && <span className="font-semibold">{t('dtm.history.school.answerIs', { a: answerLabel })} </span>}
          {q.explain}
        </p>
      )}
    </div>
  )
}
