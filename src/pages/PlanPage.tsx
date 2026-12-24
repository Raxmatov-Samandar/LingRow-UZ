import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Check, Ticket } from 'lucide-react'
import { AppShell } from '@/components/layout/AppShell'
import { Cosmos } from '@/components/layout/Cosmos'
import { Topbar } from '@/components/layout/Topbar'
import { CodeBox } from '@/components/ui/CodeBox'
import { UsageMeter } from '@/components/ui/UsageMeter'
import { EMAIL_SUPPORT, mailto } from '@/lib/contacts'
import { LIMITS, longDate, planKey, plans } from '@/lib/plan'

/** Learner's tariff: what is open now, today's AI allowance, and the box for a one-time code. */
export function PlanPage() {
  const { t } = useTranslation()
  const { data, isError } = useQuery({ queryKey: ['plan'], queryFn: plans.mine })
  const paid = !!data && data.plan !== 'free'

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={<Ticket size="1em" className="text-cosmic-mint" aria-hidden />} bannerTitle={t('plan.title')} bannerSubtitle={t('plan.sub')} />
        <section className="flex min-h-0 flex-1 flex-col gap-4 overflow-auto pb-24 lg:gap-5 lg:pb-6 [&>*]:shrink-0">
          <div className="grid gap-4 lg:grid-cols-2 lg:gap-5">
            <div className="glass-panel p-5 sm:p-6" data-testid="plan-now">
              <h2 className="text-sm text-slate-300">{t('plan.now')}</h2>
              <p className="mt-1 text-3xl font-extrabold text-white">{data ? t(planKey(data.plan)) : '…'}</p>
              <p className="mt-1 text-sm text-slate-300">{isError ? t('plan.loadError') : paid && data.until ? t(data.from_parent ? 'plan.fromParent' : 'plan.until', { date: longDate(data.until) }) : t('plan.freeNote')}</p>
              {data && (
                <div className="mt-5 flex flex-col gap-4">
                  <UsageMeter label={t('plan.check')} usage={data.check} />
                  <UsageMeter label={t('plan.chat')} usage={data.chat} />
                  <p className="text-xs text-slate-300">{t('plan.resets')}</p>
                </div>
              )}
            </div>
            <CodeBox help={t('plan.codeHelp')} />
          </div>

          <div className="glass-panel overflow-x-auto p-5 sm:p-6">
            <table className="w-full min-w-[19rem] text-left text-sm text-slate-200">
              <caption className="mb-3 text-left text-xl font-extrabold text-white">{t('plan.compare')}</caption>
              <thead><tr className="border-b border-white/15 text-slate-300"><th scope="col" className="py-2 pr-3 font-normal"><span className="sr-only">{t('plan.what')}</span></th><th scope="col" className="px-3 py-2 font-bold">{t('ui.par.plan_free')}</th><th scope="col" className="px-3 py-2 font-bold text-cosmic-mint">{t('ui.par.plan_premium')}</th></tr></thead>
              <tbody>
                {(['lessons', 'tilmo'] as const).map(k => <tr key={k} className="border-b border-white/10"><th scope="row" className="py-3 pr-3 font-normal">{t(`plan.row_${k}`)}</th>{[0, 1].map(i => <td key={i} className="px-3 py-3"><Check aria-label={t('plan.yes')} className="h-5 w-5 text-cosmic-mint" /></td>)}</tr>)}
                {(['check', 'chat'] as const).map(k => <tr key={k} className="border-b border-white/10 last:border-0"><th scope="row" className="py-3 pr-3 font-normal">{t(`plan.row_${k}`)}</th>{(['free', 'paid'] as const).map(p => <td key={p} className="whitespace-nowrap px-3 py-3 font-bold tabular-nums text-white">{t('plan.perDay', { n: LIMITS[p][k] })}</td>)}</tr>)}
              </tbody>
            </table>
            <p className="mt-4 max-w-[70ch] text-sm leading-relaxed text-slate-300">{t('plan.familyHint')}</p>
            <p className="mt-2 max-w-[70ch] text-sm leading-relaxed text-slate-300">{t('plan.where')} <a className="font-bold text-cosmic-mint underline" href={mailto(EMAIL_SUPPORT, 'LingRow tarif')}>{EMAIL_SUPPORT}</a></p>
          </div>
        </section>
      </AppShell>
    </>
  )
}
