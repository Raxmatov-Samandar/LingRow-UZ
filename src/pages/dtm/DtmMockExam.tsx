// DTM mock imtihon ekrani: taymer, savollar xaritasi, javobni o'zgartirish mumkin;
// izohlar faqat yakunda, natija va xatolar tahlili bilan chiqadi.
import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Clock } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { MathText } from '@/components/ui/MathText'
import { tally } from '@/data/dtm/bank'
import { mockParts, sumParts, type MockItem } from '@/data/dtm/mock'
import { useActivity } from '@/store/activity'
import { useDtmMock, type MockExam } from '@/store/dtmMock'

export function DtmMockExam() {
  const exam = useDtmMock(s => s.exam)
  if (!exam) return <Navigate to="/dtm/mock" replace />
  return (
    <>
      <Cosmos />
      <AppShell>{exam.finishedAt ? <Result exam={exam} /> : <Runner exam={exam} />}</AppShell>
    </>
  )
}

const clock = (sec: number) => {
  const two = (n: number) => String(n).padStart(2, '0')
  const h = Math.floor(sec / 3600)
  return `${h ? `${h}:` : ''}${two(Math.floor(sec / 60) % 60)}:${two(sec % 60)}`
}

function Txt({ it, children }: { it: MockItem; children: string }) {
  return it.math ? <MathText>{children}</MathText> : <>{children}</>
}

function useLabel() {
  const { t } = useTranslation()
  return ({ subject, block }: Pick<MockItem, 'subject' | 'block'>) => {
    // Majburiy blokda tarix — faqat O'zbekiston tarixi.
    const name = block === 'core' && subject === 'history' ? t('dtm.mock.uzHistory') : t(`dtm.subjects.${subject}.title`)
    return block ? `${t(`dtm.mock.block.${block}`)}: ${name}` : name
  }
}

function Runner({ exam }: { exam: MockExam }) {
  const { t } = useTranslation()
  const label = useLabel()
  const { answer, goTo, finish } = useDtmMock()
  const log = useActivity(s => s.log)
  const [now, setNow] = useState(Date.now)
  const [asking, setAsking] = useState(false)
  const viewRef = useRef<HTMLElement>(null)
  const { items, answers, at, endsAt } = exam
  const it = items[at]
  const left = Math.max(0, Math.ceil((endsAt - now) / 1000))
  const empty = answers.filter(a => a === null).length

  const submit = useCallback(() => {
    const r = finish()
    if (!r) return
    log('quiz_submitted', {
      source: 'dtm_mock', mode: r.mode, correct: r.correct, total: r.total,
      subjects: tally(items, items.map((q, i) => answers[i] === q.correct)),
    })
  }, [finish, log, items, answers])

  useEffect(() => {
    const id = setInterval(() => setNow(Date.now()), 1000)
    return () => clearInterval(id)
  }, [])
  // Yangi savol va yakunlash so'rovi doim yuqoridan ko'rinsin (telefonda tugmalar pastda).
  useEffect(() => {
    viewRef.current?.scrollTo({ top: 0 })
  }, [at, asking])
  useEffect(() => {
    if (left === 0) submit()
  }, [left, submit])

  return (
    <>
      <div className="flex items-center gap-3">
        <div className="min-w-0 flex-1 pl-14 lg:pl-0">
          <p className="truncate text-sm font-bold text-white">{t(`dtm.mock.t.${exam.mode}`)}</p>
        </div>
        <p role="timer" className={`flex items-center gap-1.5 rounded-xl border px-3 py-2 text-base font-extrabold tabular-nums
                                    ${left < 300 ? 'border-rose-400/60 bg-rose-500/20 text-rose-200' : 'border-white/15 bg-white/[0.06] text-white'}`}>
          <Clock aria-hidden className="h-4 w-4" />{clock(left)}
        </p>
        <button onClick={() => setAsking(true)} className="btn-ghost shrink-0">{t('dtm.mock.finish')}</button>
      </div>

      <section ref={viewRef} className="grid min-h-0 flex-1 auto-rows-max content-start gap-5 overflow-auto pb-6 lg:grid-cols-[minmax(0,1fr)_320px] lg:items-start">
        <div className="glass-panel min-w-0 p-5 sm:p-6">
          {asking && (
            <div role="alertdialog" aria-label={t('dtm.mock.finish')} className="mb-5 rounded-xl border border-amber-300/50 bg-amber-400/15 p-4">
              <p className="text-sm font-semibold text-white">{empty ? t('dtm.mock.sureEmpty', { n: empty }) : t('dtm.mock.sure')}</p>
              <div className="mt-3 flex flex-wrap gap-2">
                <button onClick={submit} className="btn-mint">{t('dtm.mock.yes')}</button>
                <button onClick={() => setAsking(false)} className="btn-ghost">{t('dtm.mock.no')}</button>
              </div>
            </div>
          )}
          <p className="flex justify-between gap-3 text-xs text-slate-400">
            <span>{t('dtm.history.test.progress', { n: at + 1, total: items.length })}</span>
            <span className="text-right font-semibold text-cosmic-mint">{label(it)}</span>
          </p>
          <h2 lang={it.lang ?? 'uz'} className={`mt-3 text-lg font-bold text-white ${it.math ? 'leading-10' : 'leading-snug'}`}><Txt it={it}>{it.q}</Txt></h2>
          <div lang={it.lang ?? 'uz'} className="mt-4 flex flex-col gap-2.5">
            {it.options.map((o, i) => (
              <button key={i} onClick={() => answer(i)} aria-pressed={answers[at] === i}
                      className={`rounded-xl border px-4 py-3 text-left text-sm text-white transition active:scale-[0.99]
                                  ${answers[at] === i ? 'border-cosmic-mint bg-cosmic-mint/25' : 'border-white/12 bg-white/[0.04] hover:bg-white/[0.08]'}`}>
                <span className="mr-2 font-bold text-slate-400">{'ABCD'[i]})</span><Txt it={it}>{o}</Txt>
              </button>
            ))}
          </div>
          <div className="mt-5 flex justify-between gap-3">
            <button onClick={() => goTo(at - 1)} disabled={at === 0} className="btn-ghost disabled:opacity-40">{t('dtm.mock.prev')}</button>
            {at + 1 < items.length
              ? <button onClick={() => goTo(at + 1)} className="btn-mint">{t('dtm.history.test.next')}</button>
              : <button onClick={() => setAsking(true)} className="btn-mint">{t('dtm.mock.finish')}</button>}
          </div>
        </div>

        <nav aria-label={t('dtm.mock.map')} className="glass-panel min-w-0 p-4">
          <p className="mb-2 text-xs text-slate-300">{t('dtm.history.school.answered', { n: items.length - empty, total: items.length })}</p>
          {mockParts(items, answers).map(part => (
            <div key={`${part.block}-${part.subject}`} className="mt-3 first-of-type:mt-0">
              <p className="mb-1.5 text-[11px] font-semibold text-slate-400">{label(part)}</p>
              <div className="grid grid-cols-10 gap-1 lg:grid-cols-8">
                {items.map((q, i) => q.subject === part.subject && q.block === part.block && (
                  <button key={q.id} onClick={() => goTo(i)} aria-current={i === at ? 'true' : undefined}
                          aria-label={`${i + 1}${answers[i] === null ? '' : ' ✓'}`}
                          className={`h-8 rounded-md border text-[11px] font-bold transition active:scale-95
                                      ${i === at ? 'border-white bg-white/20 text-white' : answers[i] !== null ? 'border-cosmic-mint/50 bg-cosmic-mint/25 text-white' : 'border-white/12 bg-white/[0.04] text-slate-300'}`}>
                    {i + 1}
                  </button>
                ))}
              </div>
            </div>
          ))}
        </nav>
      </section>
    </>
  )
}

function Result({ exam }: { exam: MockExam }) {
  const { t } = useTranslation()
  const label = useLabel()
  const cancel = useDtmMock(s => s.cancel)
  const [all, setAll] = useState(false)
  const { items, answers, mode } = exam
  const parts = mockParts(items, answers)
  const sum = sumParts(parts)
  const full = mode === 'full'
  const shown = items.map((it, i) => ({ it, i, mine: answers[i] })).filter(({ it, mine }) => all || mine !== it.correct)

  return (
    <section className="flex min-h-0 flex-1 flex-col items-center gap-5 overflow-auto pb-6 pt-14 lg:pt-0 [&>*]:shrink-0">
      <div className="glass-panel w-full max-w-3xl p-6 text-center sm:p-8">
        <p className="text-sm text-slate-300">{t(`dtm.mock.t.${mode}`)}</p>
        <p className="mt-2 text-5xl font-extrabold text-white">{full ? sum.score : sum.correct}<span className="text-2xl text-slate-400"> / {full ? sum.max : sum.total}</span></p>
        <p className="mt-2 text-sm text-slate-300">
          {full && `${t('dtm.mock.right', { c: sum.correct, n: sum.total })} · `}
          {Math.round((sum.correct * 100) / sum.total)}% · {t('dtm.mock.minutes', { n: Math.max(1, Math.round((exam.finishedAt! - exam.startedAt) / 60_000)) })}
        </p>
        <ul className="mt-6 grid gap-2 text-left">
          {parts.map(p => (
            <li key={`${p.block}-${p.subject}`} className="flex items-center gap-3 rounded-xl border border-white/12 bg-white/[0.04] px-4 py-3 text-sm">
              <span className="min-w-0 flex-1 text-slate-200">{label(p)}</span>
              <b className="text-white">{p.correct}/{p.total}</b>
              {full && <span className="w-24 text-right text-cosmic-mint">{t('dtm.mock.ball', { n: p.score, max: p.max })}</span>}
            </li>
          ))}
        </ul>
        <Link to="/dtm/mock" onClick={() => setTimeout(cancel)} className="btn-mint mt-6 inline-flex">{t('dtm.mock.back')}</Link>
      </div>

      <div className="flex w-full max-w-3xl items-center justify-between gap-3">
        <h3 className="text-base font-bold text-white">{t('dtm.mock.review')}</h3>
        <button onClick={() => setAll(!all)} className="btn-ghost">{all ? t('dtm.mock.onlyWrong') : t('dtm.mock.showAll')}</button>
      </div>
      {shown.length === 0 && <p className="glass-panel w-full max-w-3xl p-5 text-sm text-slate-300">{t('dtm.mock.noWrong')}</p>}
      {shown.map(({ it, i, mine }) => (
        <article key={it.id} className="glass-panel w-full max-w-3xl p-5">
          <p className="text-xs text-slate-400">{i + 1}. {label(it)}</p>
          <p lang={it.lang ?? 'uz'} className={`mt-2 font-bold text-white ${it.math ? 'leading-10' : ''}`}><Txt it={it}>{it.q}</Txt></p>
          <p className={`mt-2 text-sm ${mine === it.correct ? 'text-emerald-300' : 'text-rose-300'}`}>
            {t('dtm.mock.mine')} {mine === null ? t('dtm.mock.noAnswer') : <span lang={it.lang ?? 'uz'}><Txt it={it}>{it.options[mine]}</Txt></span>}
          </p>
          {mine !== it.correct && <p className="mt-1 text-sm font-semibold text-emerald-300">{t('dtm.mock.rightAnswer')} <span lang={it.lang ?? 'uz'}><Txt it={it}>{it.options[it.correct]}</Txt></span></p>}
          {it.note && <p lang="uz" className={`mt-2 text-[13px] text-slate-300 ${it.math ? 'leading-10' : 'leading-relaxed'}`}><Txt it={it}>{it.note}</Txt></p>}
          {it.link && mine !== it.correct && <Link to={it.link} target="_blank" className="mt-2 inline-block text-xs text-cosmic-sky hover:text-white">{t('dtm.daily.lesson')}</Link>}
        </article>
      ))}
    </section>
  )
}
