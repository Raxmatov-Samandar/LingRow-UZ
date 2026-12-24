import { CreditCard } from 'lucide-react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useQuery } from '@tanstack/react-query';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { CodeBox } from '@/components/ui/CodeBox';
import { UsageMeter } from '@/components/ui/UsageMeter';
import { useAuth } from '@/store/auth';
import { billing } from '@/lib/api';
import { EMAIL_SUPPORT, mailto } from '@/lib/contacts';
import { FAMILY_CHILDREN, LIMITS, longDate, planKey, plans } from '@/lib/plan';
import { PLAN_PRICE_UZS, formatUzs } from '@/lib/pricing';

/** The checkout link works only after Payme gives a merchant id and the price is set. */
const PRICE = PLAN_PRICE_UZS.family;
const PAY_READY = !!import.meta.env.VITE_PAYME_MERCHANT_ID && !!PRICE;

/** Parent's tariff: the Family plan covers the first three linked children. */
export function Billing() {
  const { t } = useTranslation();
  const user = useAuth(s => s.user);
  const { data, isError } = useQuery({ queryKey: ['plan'], queryFn: plans.mine });
  const { data: invoices } = useQuery({ queryKey: ['billing.invoices'], queryFn: () => billing.getInvoices() });
  const paid = !!data && data.plan !== 'free', children = data?.children ?? [];

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={<CreditCard size="1em" className="text-cosmic-mint" aria-hidden />} bannerTitle={t('plan.title')} bannerSubtitle={t('parent.billing.subtitle')} />

        <section className="flex min-h-0 flex-1 flex-col gap-4 overflow-auto pb-24 lg:gap-5 lg:pb-6 [&>*]:shrink-0">
          <div className="grid gap-4 lg:grid-cols-2 lg:gap-5">
            <div className="glass-panel p-5 sm:p-6" data-testid="plan-now">
              <h2 className="text-sm text-slate-300">{t('plan.now')}</h2>
              <p className="mt-1 text-3xl font-extrabold text-white">{data ? t(planKey(data.plan)) : '…'}</p>
              <p className="mt-1 text-sm text-slate-300">{isError ? t('plan.loadError') : paid && data.until ? t('plan.until', { date: longDate(data.until) }) : t('parent.billing.freeNote')}</p>
              <h3 className="mt-5 font-bold text-white">{t('parent.billing.children')}</h3>
              {data && children.length === 0 && <p className="mt-1 text-sm leading-relaxed text-slate-300">{t('parent.billing.noChildren')} <Link className="font-bold text-cosmic-mint underline" to="/parent">{t('parent.billing.linkChild')}</Link></p>}
              <ul className="mt-3 flex flex-col gap-4">
                {children.map(c => (
                  <li key={c.id}>
                    <UsageMeter label={c.name} usage={c.check} />
                    <p className="mt-1 text-xs text-slate-300">{t(paid && c.covered ? 'parent.billing.covered' : paid ? 'parent.billing.notCovered' : 'parent.billing.childFree')}</p>
                  </li>
                ))}
              </ul>
            </div>
            <CodeBox help={t('parent.billing.codeHelp')} />
          </div>

          <div className="glass-panel p-5 sm:p-6">
            <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
              <h2 className="text-xl font-extrabold text-white">{t('parent.billing.family')}</h2>
              <p className="text-lg font-extrabold text-white">{PRICE ? <>{formatUzs(PRICE)}<span className="text-xs font-normal text-slate-300">{t('ui.par.perMonth')}</span></> : <span className="text-sm font-bold text-slate-300">{t('parent.billing.priceLater')}</span>}</p>
            </div>
            <ul className="mt-3 flex max-w-[70ch] list-disc flex-col gap-1.5 pl-5 text-sm leading-relaxed text-slate-200">
              <li>{t('parent.billing.f_children', { n: FAMILY_CHILDREN })}</li>
              <li>{t('parent.billing.f_ai', { check: LIMITS.paid.check, chat: LIMITS.paid.chat })}</li>
              <li>{t('parent.billing.f_free')}</li>
            </ul>
            {PAY_READY && user && <a className="btn-mint mt-4 inline-block" href={billing.paymeCheckoutUrl({ userId: user.id, plan: 'family', amountUzs: PRICE! })}>{t('parent.billing.pay')}</a>}
            <p className="mt-4 max-w-[70ch] text-sm leading-relaxed text-slate-300">{t(PAY_READY ? 'ui.par.secure' : 'plan.where')} {!PAY_READY && <a className="font-bold text-cosmic-mint underline" href={mailto(EMAIL_SUPPORT, 'LingRow tarif')}>{EMAIL_SUPPORT}</a>}</p>
          </div>

          {!!invoices?.length && (
            <div className="glass-panel p-5 sm:p-6">
              <h2 className="mb-3 text-lg font-bold text-white">{t('parent.billing.invoices')}</h2>
              <ul className="flex flex-col gap-2">
                {invoices.map(inv => (
                  <li key={inv.id} className="flex items-center justify-between rounded-lg border border-white/10 bg-white/[0.03] px-3 py-2 text-sm">
                    <span className="text-slate-300">{new Date(inv.date).toLocaleDateString()}</span>
                    <span className="font-bold text-white">{formatUzs(inv.amountUzs)}</span>
                    <span className="text-xs capitalize text-slate-300">{t(`ui.par.st_${inv.status}`, { defaultValue: inv.status })}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </section>
      </AppShell>
    </>
  );
}
