import { CreditCard, Check } from 'lucide-react';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useAuth } from '@/store/auth';
import { billing } from '@/lib/api';
import { PLAN_PRICE_UZS, formatUzs } from '@/lib/pricing';
import type { Plan } from '@/types';

/** Names and features: ui.par.plan_<id>, ui.par.f_<id>0 … 2. No `ages` = any age. */
const PLANS: { id: Exclude<Plan, 'free' | 'dtm'>; ages?: string }[] = [
  { id: 'kids', ages: '10–14' },
  { id: 'teen', ages: '14–18' },
  { id: 'ielts', ages: '18–30' },
  { id: 'family' },
  { id: 'corporate', ages: '25+' },
];

/** The checkout link works only after Payme gives a merchant id. */
const PAY_READY = !!import.meta.env.VITE_PAYME_MERCHANT_ID;

export function Billing() {
  const { t } = useTranslation();
  const user = useAuth(s => s.user);
  const qc = useQueryClient();
  const [confirmingCancel, setConfirmingCancel] = useState(false);

  const { data: subscription } = useQuery({
    queryKey: ['billing.subscription'],
    queryFn: () => billing.getCurrentSubscription(),
  });
  const { data: invoices } = useQuery({
    queryKey: ['billing.invoices'],
    queryFn: () => billing.getInvoices(),
  });

  const cancel = useMutation({
    mutationFn: () => billing.cancelSubscription(),
    onSuccess: () => {
      setConfirmingCancel(false);
      qc.invalidateQueries({ queryKey: ['billing.subscription'] });
    },
  });

  function switchTo(planId: Plan) {
    if (!user) return;
    const amountUzs = PLAN_PRICE_UZS[planId];
    const url = billing.paymeCheckoutUrl({ userId: user.id, plan: planId as 'kids'|'teen'|'ielts'|'family'|'corporate', amountUzs });
    window.location.href = url;
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={<CreditCard size="1em" className="text-cosmic-mint" aria-hidden />} bannerTitle={t('parent.billing.title')} bannerSubtitle={t('parent.billing.subtitle')} />

        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5">
          <div className="glass-panel p-5">
            {subscription ? (
              <>
                <p className="text-xs text-slate-400">{t('parent.billing.currentPlan')}</p>
                <p className="text-2xl font-extrabold text-white mt-1 capitalize">
                  {t(`ui.par.plan_${subscription.plan}`)} · {formatUzs(PLAN_PRICE_UZS[subscription.plan] ?? 0)}{t('ui.par.perMonth')}
                </p>
                <p className="text-sm text-slate-300 mt-1">
                  {t(subscription.cancelAtPeriodEnd ? 'ui.par.cancelsOn' : 'ui.par.renewsOn', { date: new Date(subscription.currentPeriodEnd).toLocaleDateString() })}
                </p>
                {!subscription.cancelAtPeriodEnd && (
                  confirmingCancel ? (
                    <div className="mt-3 flex items-center gap-2">
                      <span className="text-xs text-slate-300">{t('ui.par.cancelAsk')}</span>
                      <button className="btn-mint text-xs px-3 py-1.5" disabled={cancel.isPending}
                              onClick={() => cancel.mutate()}>
                        {cancel.isPending ? t('ui.par.cancelling') : t('ui.par.cancelYes')}
                      </button>
                      <button className="btn-ghost text-xs px-3 py-1.5" onClick={() => setConfirmingCancel(false)}>{t('ui.par.keep')}</button>
                    </div>
                  ) : (
                    <div className="mt-3">
                      <button className="btn-ghost text-xs px-4 py-2" onClick={() => setConfirmingCancel(true)}>{t('parent.billing.cancel')}</button>
                    </div>
                  )
                )}
                {subscription.cancelAtPeriodEnd && (
                  <p className="mt-3 text-xs text-amber-300">{t('ui.par.wontRenew')}</p>
                )}
              </>
            ) : (
              <>
                <p className="text-xs text-slate-400">{t('parent.billing.currentPlan')}</p>
                <p className="text-2xl font-extrabold text-white mt-1">{t('ui.par.noSub')}</p>
                <p className="text-sm text-slate-300 mt-1">{t('ui.par.pick')}</p>
              </>
            )}
          </div>

          <div>
            <h3 className="text-lg font-bold text-white mb-3">{t('parent.billing.available')}</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
              {PLANS.map(p => {
                const isCurrent = subscription?.plan === p.id && !subscription.cancelAtPeriodEnd;
                return (
                  <div key={p.id}
                       className={`glass-panel p-5 relative flex flex-col gap-3
                                   ${isCurrent ? 'ring-2 ring-cosmic-mint/50' : ''}`}>
                    {isCurrent && (
                      <span className="absolute -top-2 left-1/2 -translate-x-1/2 px-3 py-0.5 text-[10px] font-bold rounded-full
                                       bg-cosmic-mint text-slate-900">{t('ui.par.current')}</span>
                    )}
                    <p className="font-bold text-white">{t(`ui.par.plan_${p.id}`)}</p>
                    <p className="text-xs text-slate-400">{p.ages ? t('ui.par.ages', { a: p.ages }) : t('ui.par.anyAge')}</p>
                    <p className="text-xl font-extrabold text-white">
                      {formatUzs(PLAN_PRICE_UZS[p.id])}<span className="text-xs font-normal text-slate-400">{t('ui.par.perMonth')}</span>
                    </p>
                    <ul className="text-xs text-slate-300 flex flex-col gap-1.5 mt-1">
                      {[0, 1, 2].map(f => <li key={f}><Check size="1em" className="inline-block align-[-0.13em] shrink-0" aria-hidden /> {t(`ui.par.f_${p.id}${f}`)}</li>)}
                    </ul>
                    <button
                      className={isCurrent ? 'btn-ghost mt-auto py-2 text-xs opacity-50 cursor-default' : 'btn-mint mt-auto py-2 text-xs'}
                      disabled={isCurrent || !PAY_READY}
                      onClick={() => switchTo(p.id)}
                    >
                      {isCurrent ? t('parent.billing.currentPlanBtn') : PAY_READY ? t('parent.billing.switch') : t('plan.paySoon')}
                    </button>
                  </div>
                );
              })}
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
            <div className="glass-panel p-5">
              <h3 className="text-lg font-bold text-white mb-3">{t('parent.billing.paymentMethod')}</h3>
              <p className="text-sm text-slate-300">
                {t('ui.par.secure')}
              </p>
              <p className="mt-3 text-xs text-slate-400">{t('parent.billing.acceptingNote')}</p>
            </div>

            <div className="glass-panel p-5">
              <h3 className="text-lg font-bold text-white mb-3">{t('parent.billing.invoices')}</h3>
              {!invoices || invoices.length === 0 ? (
                <p className="text-sm text-slate-400">{t('ui.par.noInvoices')}</p>
              ) : (
                <ul className="flex flex-col gap-2">
                  {invoices.map(inv => (
                    <li key={inv.id} className="flex items-center justify-between px-3 py-2 rounded-lg bg-white/[0.03] border border-white/10 text-sm">
                      <span className="text-slate-300">{new Date(inv.date).toLocaleDateString()}</span>
                      <span className="text-white font-bold">{formatUzs(inv.amountUzs)}</span>
                      <span className="text-slate-400 text-xs capitalize">{t(`ui.par.st_${inv.status}`, { defaultValue: inv.status })}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>
        </section>
      </AppShell>
    </>
  );
}
