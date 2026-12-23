// O'quvchi modeliga tayangan kartalar: Aqlli mashq, so'z takrorlash, zaif mavzular, imtihon prognozi.
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { ArrowRight, Layers, Sparkles } from 'lucide-react'
import { cn } from '@/lib/cn'
import type { Forecast } from '@/lib/forecast'
import type { WeakSpot } from '@/lib/skills'
import { lessonTitle, useLearner } from '@/lib/path/useLearner'
import { Bar } from './parts'

export const practiceLink = (lessons: string[]) => `/practice${lessons.length ? `?focus=${lessons.join(',')}` : ''}`

/** Bosh sahifadagi ikki karta. Takrorlanadigan so'z bo'lmasa, faqat mashq ko'rinadi. */
export function SmartCards() {
  const { t } = useTranslation()
  const { weak, slips, words } = useLearner()
  return (
    <div className={cn('grid gap-3', words.length > 0 && 'sm:grid-cols-2')}>
      <Tile to="/practice" icon={<Sparkles aria-hidden className="w-5 h-5" />} title={t('practice.title')}
        text={slips ? t('practice.slips', { n: slips }) : weak.length ? <>{t('practice.weakest')} <span lang="uz">{weak[0].title}</span></> : t('practice.sub')} />
      {words.length > 0 && <Tile to="/vocabulary/review" icon={<Layers aria-hidden className="w-5 h-5" />} title={t('practice.words')} text={t('practice.wordsDue', { n: words.length })} />}
    </div>
  )
}

function Tile({ to, icon, title, text }: { to: string; icon: React.ReactNode; title: string; text: React.ReactNode }) {
  return (
    <Link to={to} className="glass-panel flex items-center gap-3 px-4 py-3.5 transition hover:bg-white/[0.08] active:scale-[0.99]">
      <span className="grid place-items-center w-10 h-10 shrink-0 rounded-xl bg-white/[0.08] text-cosmic-mint">{icon}</span>
      <span className="min-w-0 flex-1">
        <span className="block text-sm font-bold text-white">{title}</span>
        <span className="block text-xs leading-relaxed text-slate-300 line-clamp-2">{text}</span>
      </span>
      <ArrowRight aria-hidden className="w-4 h-4 shrink-0 text-slate-400" />
    </Link>
  )
}

export function WeakRow({ title, known, children }: Pick<WeakSpot, 'known'> & { title: string; children?: React.ReactNode }) {
  const pct = Math.round(known * 100)
  return (
    <li className="rounded-xl border border-white/10 bg-white/[0.03] p-3.5">
      <p className="flex items-baseline justify-between gap-3">
        <span lang="uz" className="min-w-0 text-sm font-semibold text-white">{title}</span>
        <span className={cn('text-sm font-bold tabular-nums', known < 0.3 ? 'text-rose-300' : 'text-amber-300')}>{pct}%</span>
      </p>
      <Bar value={pct} total={100} className="mt-2" />
      {children && <div className="mt-3 flex flex-wrap gap-2">{children}</div>}
    </li>
  )
}

/** Test natijasidan keyin: shu testda ko'ringan zaif mavzular ustida darhol mashq. */
export function WeakAfterTest({ only }: { only?: (lesson: string) => boolean }) {
  const { t } = useTranslation()
  const top = useLearner().weak.filter(w => !only || only(w.lesson)).slice(0, 3)
  if (!top.length) return null
  return (
    <section data-testid="weak-spots" className="glass-panel p-5 sm:p-6">
      <h2 className="text-base font-bold text-white">{t('practice.weakTitle')}</h2>
      <ul className="mt-3 flex flex-col gap-2">{top.map(w => <WeakRow key={w.lesson} title={w.title} known={w.known} />)}</ul>
      <Link to={practiceLink(top.map(w => w.lesson))} className="btn-mint mt-4">{t('practice.workOn')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} /></Link>
    </section>
  )
}

/** Imtihon oldidan: o'tish ehtimoli va qaysi mavzular eng ko'p ball qo'shishi. */
export function ForecastCard({ forecast: f, needed }: { forecast: Forecast; needed: number }) {
  const { t } = useTranslation()
  const pct = Math.min(99, Math.max(1, Math.round(f.pass * 100)))
  const top = f.gains.flatMap(g => { const title = lessonTitle(g.lesson); return title ? [{ ...g, title }] : [] }).slice(0, 3)
  return (
    <section data-testid="forecast" className="mt-5 rounded-2xl border border-white/12 bg-white/[0.04] p-4">
      <p className="flex items-baseline justify-between gap-3">
        <span className="text-sm font-bold text-white">{t('practice.passChance')}</span>
        {f.reliable && <span className={cn('text-2xl font-extrabold tabular-nums', f.pass >= 0.75 ? 'text-cosmic-mint' : f.pass >= 0.4 ? 'text-amber-300' : 'text-rose-300')}>{pct}%</span>}
      </p>
      {f.reliable && <Bar value={pct} total={100} className="mt-2" />}
      <p className="mt-2.5 text-[13px] leading-relaxed text-slate-300">
        {f.reliable ? t('practice.forecast', { a: f.low, b: f.high, n: needed }) : t('practice.noForecast', { n: f.topics, c: f.seen })}
      </p>
      {top.length > 0 && (
        <>
          <p className="mt-3.5 text-[13px] font-bold text-white">{t('practice.gains')}</p>
          <ul className="mt-1.5 flex flex-col gap-1.5">
            {top.map(g => (
              <li key={g.lesson} className="flex items-baseline justify-between gap-3 text-[13px]">
                <span lang="uz" className="min-w-0 text-slate-200">{g.title}</span>
                <span className="shrink-0 tabular-nums text-cosmic-mint">{t('practice.gain', { n: g.gain.toFixed(1) })}</span>
              </li>
            ))}
          </ul>
          <Link to={practiceLink(top.map(g => g.lesson))} className="btn-ghost mt-3">{t('practice.workOn')}</Link>
        </>
      )}
    </section>
  )
}
