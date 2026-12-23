import { useState, type FormEvent } from 'react'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Check, Ticket } from 'lucide-react'
import { AppShell } from '@/components/layout/AppShell'
import { Cosmos } from '@/components/layout/Cosmos'
import { Topbar } from '@/components/layout/Topbar'
import { tutor } from '@/lib/api'
import { EMAIL_SUPPORT, mailto } from '@/lib/contacts'
import { formatCode, isFullCode, LIMITS, plans, type Usage } from '@/lib/plan'

/** Tariff: what is open now, today's AI allowance, and the box for a one-time code. */
export function PlanPage() {
  const { t, i18n } = useTranslation(), qc = useQueryClient()
  const { data, isError } = useQuery({ queryKey: ['plan'], queryFn: plans.mine })
  const [code, setCode] = useState('')
  const redeem = useMutation({
    mutationFn: () => plans.redeem(code),
    onSuccess: r => {
      if (r.status !== 'ok') return
      setCode('')
      tutor.reset()   // the tutor may have been resting because of the free allowance
      void qc.invalidateQueries({ queryKey: ['plan'] })
    },
  })
  const submit = (e: FormEvent) => { e.preventDefault(); if (isFullCode(code) && !redeem.isPending) redeem.mutate() }
  const date = (iso: string) => new Date(iso).toLocaleDateString(i18n.language === 'uz' ? 'uz-Latn-UZ' : i18n.language, { day: 'numeric', month: 'long', year: 'numeric' })
  const paid = !!data && data.plan !== 'free', result = redeem.data

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={<Ticket size="1em" className="text-cosmic-mint" aria-hidden />} bannerTitle={t('plan.title')} bannerSubtitle={t('plan.sub')} />
        <section className="flex min-h-0 flex-1 flex-col gap-4 overflow-auto pb-24 lg:gap-5 lg:pb-6">
          <div className="grid gap-4 lg:grid-cols-2 lg:gap-5">
            <div className="glass-panel p-5 sm:p-6" data-testid="plan-now">
              <h2 className="text-sm text-slate-300">{t('plan.now')}</h2>
              <p className="mt-1 text-3xl font-extrabold text-white">{data ? t(`ui.par.plan_${data.plan}`) : '…'}</p>
              <p className="mt-1 text-sm text-slate-300">{isError ? t('plan.loadError') : paid && data.until ? t('plan.until', { date: date(data.until) }) : t('plan.freeNote')}</p>
              {data && (
                <div className="mt-5 flex flex-col gap-4">
                  <Meter label={t('plan.check')} usage={data.check} />
                  <Meter label={t('plan.chat')} usage={data.chat} />
                  <p className="text-xs text-slate-300">{t('plan.resets')}</p>
                </div>
              )}
            </div>

            <form onSubmit={submit} className="glass-panel flex flex-col p-5 sm:p-6">
              <h2 className="text-xl font-extrabold text-white">{t('plan.haveCode')}</h2>
              <p id="code-help" className="mt-1 text-sm leading-relaxed text-slate-300">{t('plan.codeHelp')}</p>
              <label htmlFor="access-code" className="sr-only">{t('plan.code')}</label>
              <input id="access-code" value={code} onChange={e => { setCode(formatCode(e.target.value)); redeem.reset() }} aria-describedby="code-help" placeholder="LR-XXXXX-XXXXX" autoComplete="off" autoCapitalize="characters" spellCheck={false}
                     className="mt-4 h-14 w-full rounded-xl border border-white/20 bg-black/25 px-4 text-xl font-bold tracking-wider text-white outline-none placeholder:text-slate-500 focus:border-cosmic-mint" />
              <button type="submit" className="btn-mint mt-3 w-full disabled:opacity-50" disabled={!isFullCode(code) || redeem.isPending}>{t(redeem.isPending ? 'plan.checking' : 'plan.open')}</button>
              <div aria-live="polite" className="mt-3 text-sm font-semibold">
                {redeem.isError && <p className="text-rose-300">{t('plan.netError')}</p>}
                {result && (result.status === 'ok'
                  ? <p className="text-cosmic-mint">{t('plan.done', { plan: t(`ui.par.plan_${result.plan}`), date: date(result.until!) })}</p>
                  : <p className="text-rose-300">{t(`plan.st_${result.status}`)}</p>)}
              </div>
            </form>
          </div>

          <div className="glass-panel overflow-x-auto p-5 sm:p-6">
            <table className="w-full min-w-[19rem] text-left text-sm text-slate-200">
              <caption className="mb-3 text-left text-xl font-extrabold text-white">{t('plan.compare')}</caption>
              <thead><tr className="border-b border-white/15 text-slate-300"><th scope="col" className="py-2 pr-3 font-normal"><span className="sr-only">{t('plan.what')}</span></th><th scope="col" className="px-3 py-2 font-bold">{t('ui.par.plan_free')}</th><th scope="col" className="px-3 py-2 font-bold text-cosmic-mint">{t('plan.paid')}</th></tr></thead>
              <tbody>
                {(['lessons', 'tilmo'] as const).map(k => <tr key={k} className="border-b border-white/10"><th scope="row" className="py-3 pr-3 font-normal">{t(`plan.row_${k}`)}</th>{[0, 1].map(i => <td key={i} className="px-3 py-3"><Check aria-label={t('plan.yes')} className="h-5 w-5 text-cosmic-mint" /></td>)}</tr>)}
                {(['check', 'chat'] as const).map(k => <tr key={k} className="border-b border-white/10 last:border-0"><th scope="row" className="py-3 pr-3 font-normal">{t(`plan.row_${k}`)}</th>{(['free', 'paid'] as const).map(p => <td key={p} className="whitespace-nowrap px-3 py-3 font-bold tabular-nums text-white">{t('plan.perDay', { n: LIMITS[p][k] })}</td>)}</tr>)}
              </tbody>
            </table>
            <p className="mt-4 max-w-[70ch] text-sm leading-relaxed text-slate-300">{t('plan.where')} <a className="font-bold text-cosmic-mint underline" href={mailto(EMAIL_SUPPORT, 'LingRow tarif')}>{EMAIL_SUPPORT}</a></p>
          </div>
        </section>
      </AppShell>
    </>
  )
}

function Meter({ label, usage }: { label: string; usage: Usage }) {
  const part = Math.min(1, usage.used / Math.max(1, usage.limit))
  return (
    <div>
      <p className="flex justify-between gap-3 text-sm text-slate-200"><span>{label}</span><b className="tabular-nums text-white">{usage.used} / {usage.limit}</b></p>
      <div role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={usage.limit} aria-valuenow={usage.used} className="mt-1.5 h-2 overflow-hidden rounded-full bg-white/10">
        <div className={`h-full rounded-full ${part >= 1 ? 'bg-amber-300' : 'bg-cosmic-mint'}`} style={{ width: `${part * 100}%` }} />
      </div>
    </div>
  )
}
