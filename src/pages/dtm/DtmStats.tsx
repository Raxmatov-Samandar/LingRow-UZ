// DTM — Mening progressim: yechilgan savollar, aniqlik, ketma-ket kunlar, oxirgi to'liq mock va fanlar kesimi.
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { DtmForecastPanel, WeakDtmList } from '@/components/dtm/Forecast'
import { DTM_SUBJECTS, type DtmSubject, type SubjectTally } from '@/data/dtm/bank'
import { ENGLISH_TOPICS } from '@/data/dtm/englishLessons'
import { MATH_TOPICS } from '@/data/dtm/math'
import { NATIVE_TOPICS } from '@/data/dtm/nativeLessons'
import { READY_BOOKS, bookTopics, passedOf } from '@/data/dtm/school'
import { streakOf } from '@/lib/streak'
import { useActivity, type ActivityEvent } from '@/store/activity'
import { useDtmMock } from '@/store/dtmMock'
import { useHistorySchool } from '@/store/historySchool'
import { useEnglishLessons, useMathLessons, useNativeLessons } from '@/store/mathLessons'
import { useHistory } from '@/lib/path/useLearner'
import { xpOf } from '@/store/progress'

const dayOf = (ts: number) => new Date(ts).toDateString()

function summarize(events: ActivityEvent[]) {
  const by: Record<DtmSubject, { correct: number; total: number }> = {
    math: { correct: 0, total: 0 }, english: { correct: 0, total: 0 }, native: { correct: 0, total: 0 }, history: { correct: 0, total: 0 },
  }
  const days = new Set<string>()
  let correct = 0
  let total = 0
  for (const { kind, ts, meta } of events) {
    const source = String(meta?.source ?? '')
    if (kind !== 'quiz_submitted' || !source.startsWith('dtm_')) continue
    const own = { correct: Number(meta?.correct ?? meta?.score) || 0, total: Number(meta?.total) || 0 }
    days.add(dayOf(ts))
    correct += own.correct
    total += own.total
    // Aralash testlarda fanlar kesimi `subjects` da; bitta fanli testda fan `source` dan ma'lum.
    const single = DTM_SUBJECTS.find(s => source.startsWith(`dtm_${s}`))
    const split: SubjectTally = (meta?.subjects as SubjectTally | undefined) ?? (single ? { [single]: own } : {})
    for (const s of DTM_SUBJECTS) {
      by[s].correct += split[s]?.correct ?? 0
      by[s].total += split[s]?.total ?? 0
    }
  }
  return { by, correct, total, streak: streakOf(days) }
}

export function DtmStats() {
  const { t } = useTranslation()
  const { by, correct, total, streak } = summarize(useActivity(s => s.events))
  const lastFull = useDtmMock(s => s.results.find(r => r.mode === 'full'))
  const xp = xpOf(useHistory())
  const math = useMathLessons(s => s.results)
  const english = useEnglishLessons(s => s.results)
  const native = useNativeLessons(s => s.results)
  const history = useHistorySchool(s => s.results)

  const passed = (ids: string[], results: Record<string, { correct: number; total: number }>) => ({ n: ids.filter(id => passedOf(results[id])).length, all: ids.length })
  const topics: Record<DtmSubject, { n: number; all: number }> = {
    math: passed(MATH_TOPICS.map(x => x.id), math),
    english: passed(ENGLISH_TOPICS.map(x => x.id), english),
    native: passed(NATIVE_TOPICS.map(x => x.id), native),
    history: passed(READY_BOOKS.flatMap(b => bookTopics(b.data!).map(x => x.id)), history),
  }
  const pct = (c: number, n: number) => Math.round((c * 100) / n)

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="📊" bannerTitle={t('dtm.stats.title')} bannerSubtitle={t('dtm.stats.subtitle')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 pb-6 [&>*]:shrink-0">
          <div className="grid grid-cols-2 gap-4 lg:grid-cols-5 [&>*:last-child]:col-span-2 lg:[&>*:last-child]:col-span-1">
            <Tile label={t('dtm.stats.solved')} value={String(total)} />
            <Tile label={t('dtm.stats.accuracy')} value={total ? `${pct(correct, total)}%` : '—'} />
            <Tile label={t('dtm.stats.streak')} value={String(streak)} />
            <Tile label={t('dashboard.xp')} value={xp.toLocaleString('ru')} />
            <Tile label={t('dtm.stats.lastMock')} value={lastFull ? `${lastFull.score} / ${lastFull.max}` : '—'} />
          </div>
          {total === 0 && <p className="glass-panel p-6 text-center text-sm text-slate-300">{t('dtm.stats.empty')}</p>}
          <DtmForecastPanel />
          <WeakDtmList />
          <div className="grid gap-4 md:grid-cols-2">
            {DTM_SUBJECTS.map(s => (
              <Link key={s} to={`/dtm/${s}`} className="glass-panel block p-5 transition hover:bg-white/[0.08] active:scale-[0.99]">
                <p className="flex items-baseline justify-between gap-3">
                  <span className="font-bold text-white">{t(`dtm.subjects.${s}.title`)}</span>
                  <span className="text-xl font-extrabold text-white">{by[s].total ? `${pct(by[s].correct, by[s].total)}%` : '—'}</span>
                </p>
                <span className="mt-3 block h-1.5 overflow-hidden rounded-full bg-white/10">
                  <span className="block h-full bg-gradient-to-r from-cosmic-mint to-cosmic-sky" style={{ width: `${by[s].total ? pct(by[s].correct, by[s].total) : 0}%` }} />
                </span>
                <span className="mt-2.5 flex justify-between gap-3 text-xs text-slate-400">
                  <span>{t('dtm.stats.answers', { c: by[s].correct, n: by[s].total })}</span>
                  <span>{t('dtm.stats.topics', { c: topics[s].n, n: topics[s].all })}</span>
                </span>
              </Link>
            ))}
          </div>
          <p className="text-xs text-slate-400">{t('dtm.stats.hint')}</p>
        </section>
      </AppShell>
    </>
  )
}

function Tile({ label, value }: { label: string; value: string }) {
  return (
    <div className="glass-panel p-5">
      <p className="text-2xl sm:text-3xl font-extrabold text-white">{value}</p>
      <p className="text-xs uppercase tracking-wider text-cosmic-mint mt-1.5 font-bold">{label}</p>
    </div>
  )
}
