// DTM ball prognozi va zaif mavzular (lib/dtmModel.ts). "Mening progressim" sahifasida.
import { useMemo } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { WeakRow } from '@/components/path/learner'
import { DTM_SUBJECTS, type DtmSubject } from '@/data/dtm/bank'
import { dtmForecast, weakDtm } from '@/lib/dtmModel'
import { useHistory } from '@/lib/path/useLearner'
import { useDtmGoal } from '@/store/dtmGoal'

export function DtmForecastPanel() {
  const { t } = useTranslation()
  const { first, second, target, set } = useDtmGoal()
  const history = useHistory()
  const f = useMemo(() => dtmForecast(history, first, second), [history, first, second])
  const at = (n: number) => `${(n / f.max) * 100}%`
  const pick = (value: DtmSubject, label: string, onChange: (s: DtmSubject) => void) => (
    <label className="flex min-w-0 flex-1 flex-col gap-1 text-xs text-slate-300">{label}
      <select value={value} onChange={e => onChange(e.target.value as DtmSubject)} className="input-glass !py-2 text-sm">
        {DTM_SUBJECTS.map(s => <option key={s} value={s} className="bg-slate-900">{t(`dtm.subjects.${s}.title`)}</option>)}
      </select>
    </label>
  )
  return (
    <section data-testid="dtm-forecast" className="glass-panel p-5 sm:p-6">
      <div className="flex flex-wrap items-baseline justify-between gap-3">
        <h2 className="text-lg font-bold text-white">{t('practice.dtm.title')}</h2>
        {f.reliable && <p className="text-2xl font-extrabold tabular-nums text-cosmic-mint">{f.low}–{f.high} <span className="text-sm font-semibold text-slate-400">/ {f.max}</span></p>}
      </div>
      <p className="mt-1.5 text-[13px] leading-relaxed text-slate-300">{f.reliable ? t('practice.dtm.how') : t('practice.dtm.more')}</p>
      {f.reliable && (
        <div className="relative mt-5 h-2.5 rounded-full bg-white/10" role="img" aria-label={t('practice.dtm.range', { a: f.low, b: f.high, n: target })}>
          <span className="absolute inset-y-0 rounded-full bg-gradient-to-r from-cosmic-mint to-cosmic-sky" style={{ left: at(f.low), width: at(f.high - f.low) }} />
          <span className="absolute -inset-y-1.5 w-0.5 bg-amber-300" style={{ left: at(target) }} />
        </div>
      )}
      <div className="mt-5 flex flex-wrap gap-3">
        {pick(first, t('practice.dtm.first'), s => set({ first: s }))}
        {pick(second, t('practice.dtm.second'), s => set({ second: s }))}
        <label className="flex w-28 flex-col gap-1 text-xs text-slate-300">{t('practice.dtm.target')}
          <input type="number" min={1} max={f.max} defaultValue={target} key={target} onBlur={e => set({ target: Number(e.target.value) })} className="input-glass !py-2 text-sm" />
        </label>
      </div>
      {f.reliable && (
        <ul className="mt-5 grid gap-x-6 gap-y-2.5 sm:grid-cols-2">
          {f.parts.map(p => (
            <li key={p.block + p.subject} className="flex items-baseline justify-between gap-3 text-[13px]">
              <span className="min-w-0 text-slate-200">{t(`dtm.subjects.${p.subject}.title`)} <span className="text-slate-400">· {p.questions} × {p.points}</span></span>
              <span className="shrink-0 tabular-nums font-semibold text-white">{p.expected.toFixed(0)} <span className="font-normal text-slate-400">/ {(p.questions * p.points).toFixed(0)}</span></span>
            </li>
          ))}
        </ul>
      )}
    </section>
  )
}

export function WeakDtmList() {
  const { t } = useTranslation()
  const history = useHistory()
  const weak = useMemo(() => weakDtm(history).slice(0, 8), [history])
  if (!weak.length) return null
  return (
    <section className="glass-panel p-5 sm:p-6">
      <h2 className="text-lg font-bold text-white">{t('practice.weakTitle')}</h2>
      <p className="mt-1 text-[13px] leading-relaxed text-slate-300">{t('practice.weakHint')}</p>
      <ul className="mt-4 grid gap-3 sm:grid-cols-2">
        {weak.map(w => (
          <WeakRow key={w.topic} title={w.titleKey ? t(w.titleKey) : w.title!} known={w.known}>
            <Link to={w.to} className="rounded-lg bg-cosmic-mint/15 px-3 py-1.5 text-xs font-bold text-cosmic-mint transition hover:bg-cosmic-mint/25">{t('practice.open')}</Link>
            <span className="self-center text-xs text-slate-400">{t(`dtm.subjects.${w.subject}.title`)}</span>
          </WeakRow>
        ))}
      </ul>
    </section>
  )
}
