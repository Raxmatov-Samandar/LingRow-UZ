// DTM Tarix — test: mavzu bo'yicha (?topic=...) yoki aralash 20 savol.
import { useMemo, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { useActivity } from '@/store/activity'
import { HISTORY_QUESTIONS, HISTORY_TOPICS, shuffle, type HistoryTopic } from '@/data/dtm/history'

const MIXED_COUNT = 20

interface Item { id: string; q: string; options: string[]; correct: number; note?: string }

function build(topic: HistoryTopic | null): Item[] {
  const pool = topic ? HISTORY_QUESTIONS.filter(q => q.topic === topic) : shuffle(HISTORY_QUESTIONS).slice(0, MIXED_COUNT)
  return shuffle(pool).map(q => {
    const order = shuffle([0, 1, 2, 3])
    return { id: q.id, q: q.q, note: q.note, options: order.map(i => q.options[i]), correct: order.indexOf(q.answer) }
  })
}

export default function DtmHistoryTest() {
  const { t } = useTranslation()
  const [params] = useSearchParams()
  const raw = params.get('topic')
  const topic = (HISTORY_TOPICS as readonly string[]).includes(raw ?? '') ? (raw as HistoryTopic) : null
  const [seed, setSeed] = useState(0)
  const items = useMemo(() => build(topic), [topic, seed]) // eslint-disable-line react-hooks/exhaustive-deps
  const [idx, setIdx] = useState(0)
  const [picked, setPicked] = useState<number | null>(null)
  const [score, setScore] = useState(0)
  const [done, setDone] = useState(false)
  const log = useActivity(s => s.log)

  const title = topic ? t(`dtm.history.t.${topic}`) : t('dtm.history.test.mixed')
  const cur = items[idx]

  const choose = (i: number) => {
    if (picked !== null) return
    setPicked(i)
    if (i === cur.correct) setScore(s => s + 1)
  }
  const next = () => {
    if (idx + 1 >= items.length) {
      setDone(true)
      log('quiz_submitted', { source: 'dtm_history', topic: topic ?? 'mixed', score, total: items.length })
      return
    }
    setIdx(idx + 1)
    setPicked(null)
  }
  const restart = () => {
    setSeed(s => s + 1)
    setIdx(0)
    setPicked(null)
    setScore(0)
    setDone(false)
  }

  const pct = Math.round((score / items.length) * 100)

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage="/icons/dtm/history-scroll.webp"
                bannerTitle={t('dtm.history.test.title')} bannerSubtitle={title} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col items-center gap-5 pb-6">
          <div className="w-full max-w-2xl">
            <Link to="/dtm/history" className="text-xs text-slate-400 hover:text-white">← {t('dtm.history.title')}</Link>
          </div>

          {done ? (
            <div className="glass-panel w-full max-w-2xl p-8 text-center">
              <p className="text-5xl font-extrabold text-white">{score}/{items.length}</p>
              <p className={`mt-2 text-lg font-bold ${pct >= 70 ? 'text-cosmic-mint' : 'text-amber-300'}`}>{pct}%</p>
              <p className="mt-2 text-sm text-slate-300">{pct >= 70 ? t('dtm.history.test.good') : t('dtm.history.test.again')}</p>
              <div className="mt-6 flex justify-center gap-3 flex-wrap">
                <button onClick={restart} className="btn-mint">{t('dtm.history.test.retry')}</button>
                <Link to="/dtm/history" className="btn-ghost">{t('dtm.history.test.back')}</Link>
              </div>
            </div>
          ) : (
            <div className="glass-panel w-full max-w-2xl p-6">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span>{t('dtm.history.test.progress', { n: idx + 1, total: items.length })}</span>
                <span>{t('dtm.history.test.score', { n: score })}</span>
              </div>
              <div className="mt-2 h-1.5 rounded-full bg-white/8 overflow-hidden">
                <div className="h-full bg-gradient-to-r from-cosmic-mint to-cosmic-sky transition-all"
                     style={{ width: `${((idx + (picked !== null ? 1 : 0)) / items.length) * 100}%` }} />
              </div>
              <h2 lang="uz" className="mt-5 text-lg font-bold text-white leading-snug">{cur.q}</h2>
              <div lang="uz" className="mt-4 flex flex-col gap-2.5">
                {cur.options.map((o, i) => {
                  const state = picked === null ? 'border-white/12 bg-white/[0.04] hover:bg-white/[0.08]'
                    : i === cur.correct ? 'border-emerald-400 bg-emerald-500/25'
                    : i === picked ? 'border-rose-400 bg-rose-500/25' : 'border-white/12 bg-white/[0.04] opacity-50'
                  return (
                    <button key={i} onClick={() => choose(i)} disabled={picked !== null}
                            className={`text-left rounded-xl border px-4 py-3 text-sm text-white transition active:scale-[0.99] ${state}`}>
                      <span className="mr-2 font-bold text-slate-400">{'ABCD'[i]})</span>{o}
                    </button>
                  )
                })}
              </div>
              {picked !== null && (
                <div className="mt-4 flex flex-col gap-3">
                  <p className={`text-sm font-bold ${picked === cur.correct ? 'text-emerald-300' : 'text-rose-300'}`}>
                    {picked === cur.correct ? t('dtm.history.test.correct') : t('dtm.history.test.wrong', { a: cur.options[cur.correct] })}
                  </p>
                  {cur.note && <p lang="uz" className="text-[12.5px] text-slate-300 leading-relaxed">{cur.note}</p>}
                  <button onClick={next} className="btn-mint self-end">
                    {idx + 1 >= items.length ? t('dtm.history.test.finish') : t('dtm.history.test.next')}
                  </button>
                </div>
              )}
            </div>
          )}
        </section>
      </AppShell>
    </>
  )
}
