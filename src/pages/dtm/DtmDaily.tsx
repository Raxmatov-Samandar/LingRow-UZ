// DTM — kunlik isish: 10 ta aralash savol, oxirida fanlar bo'yicha natija.
import { useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { QuizRunner } from '@/components/dtm/QuizRunner'
import { DTM_SUBJECTS, tally } from '@/data/dtm/bank'
import { dailySet } from '@/data/dtm/daily'
import { useActivity } from '@/store/activity'
import { useDtmDaily } from '@/store/dtmDaily'
import { historyNow } from '@/lib/adaptive'
import { learnDtm } from '@/lib/dtmModel'

export function DtmDaily() {
  const { t } = useTranslation()
  // Natija saqlangach do'kondagi raqam oshadi, lekin ekranda tugagan mashq turadi.
  const [round, setRound] = useState(() => useDtmDaily.getState().round)
  const [right, setRight] = useState<boolean[] | null>(null)
  const items = useMemo(() => dailySet(historyNow()), [round]) // eslint-disable-line react-hooks/exhaustive-deps
  const save = useDtmDaily(s => s.finish)
  const log = useActivity(s => s.log)

  const correct = right?.filter(Boolean).length ?? 0
  const finish = (r: boolean[]) => {
    const n = r.filter(Boolean).length
    setRight(r)
    save(round, n, items.length)
    learnDtm(items.map((q, i) => ({ id: q.id, topic: q.topic, ok: r[i] })))
    log('quiz_submitted', { source: 'dtm_daily', correct: n, total: items.length, subjects: tally(items, r) })
  }
  const again = () => {
    setRight(null)
    setRound(useDtmDaily.getState().round)
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={t('dtm.daily.title')} bannerSubtitle={t('dtm.daily.subtitle')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col items-center gap-5 pb-6 [&>*]:shrink-0">
          <div className="w-full max-w-2xl">
            <Link to="/dtm/home" className="text-xs text-slate-400 hover:text-white">← {t('dtm.daily.home')}</Link>
          </div>

          {right ? (
            <div className="glass-panel w-full max-w-2xl p-8 text-center">
              <p className="text-5xl font-extrabold text-white">{correct}/{items.length}</p>
              <p className="mt-2 text-sm text-slate-300">{correct >= 7 ? t('dtm.daily.good') : t('dtm.daily.again')}</p>
              <ul className="mt-6 grid grid-cols-2 sm:grid-cols-4 gap-3">
                {DTM_SUBJECTS.map(s => {
                  const own = tally(items, right)[s] ?? { correct: 0, total: 0 }
                  return (
                    <li key={s} className="rounded-xl border border-white/12 bg-white/[0.04] p-3">
                      <p className="text-xl font-extrabold text-white">{own.correct}/{own.total}</p>
                      <p className="mt-1 text-[11.5px] text-slate-400">{t(`dtm.subjects.${s}.title`)}</p>
                    </li>
                  )
                })}
              </ul>
              <div className="mt-6 flex justify-center gap-3 flex-wrap">
                <button onClick={again} className="btn-mint">{t('dtm.daily.more')}</button>
                <Link to="/dtm/home" className="btn-ghost">{t('dtm.daily.home')}</Link>
              </div>
            </div>
          ) : (
            <QuizRunner key={round} items={items} label={it => t(`dtm.subjects.${it.subject}.title`)} onFinish={finish} />
          )}
        </section>
      </AppShell>
    </>
  )
}
