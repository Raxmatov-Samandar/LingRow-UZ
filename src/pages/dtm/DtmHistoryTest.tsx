// DTM Tarix — test: mavzu bo'yicha (?topic=...) yoki aralash 20 savol.
import { useMemo, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { QuizRunner, type QuizItem } from '@/components/dtm/QuizRunner'
import { useActivity } from '@/store/activity'
import { HISTORY_QUESTIONS, HISTORY_TOPICS, shuffle, type HistoryTopic } from '@/data/dtm/history'
import { adaptiveOrder, historyNow, itemKey } from '@/lib/adaptive'
import { learnDtm } from '@/lib/dtmModel'

const MIXED_COUNT = 20

function build(topic: HistoryTopic | null): QuizItem[] {
  const pool = topic ? HISTORY_QUESTIONS.filter(q => q.topic === topic)
    : adaptiveOrder(HISTORY_QUESTIONS, q => itemKey('dtm', q.id), historyNow()).slice(0, MIXED_COUNT)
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
  const [score, setScore] = useState<number | null>(null)
  const log = useActivity(s => s.log)

  const title = topic ? t(`dtm.history.t.${topic}`) : t('dtm.history.test.mixed')
  const finish = (right: boolean[]) => {
    const n = right.filter(Boolean).length
    setScore(n)
    learnDtm(items.map((q, i) => ({ id: q.id, topic: `history-${HISTORY_QUESTIONS.find(x => x.id === q.id)!.topic}`, ok: right[i] })))
    log('quiz_submitted', { source: 'dtm_history', topic: topic ?? 'mixed', score: n, total: items.length })
  }
  const restart = () => {
    setSeed(s => s + 1)
    setScore(null)
  }

  const pct = Math.round(((score ?? 0) / items.length) * 100)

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

          {score !== null ? (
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
            <QuizRunner key={`${topic}-${seed}`} items={items} onFinish={finish} />
          )}
        </section>
      </AppShell>
    </>
  )
}
