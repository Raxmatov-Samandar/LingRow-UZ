import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import type { DailyLimit } from '@/lib/api'
import { LIMITS } from '@/lib/plan'
import { canShowPayments } from '@/lib/platform'

/** "Today's AI checks are used up": when they come back, and where a code can be entered (website only). */
export function AiLimit({ limit, paper = false }: { limit: DailyLimit; paper?: boolean }) {
  const { t } = useTranslation()
  return (
    <div role="alert" data-testid="ai-limit" className={paper ? 'rounded-xl border border-amber-600/50 bg-amber-100/70 p-3.5 text-[15px] leading-relaxed text-slate-900' : 'rounded-xl border border-amber-300/40 bg-amber-300/10 p-3.5 text-sm leading-relaxed text-slate-100'}>
      <p>{t(`plan.${limit.kind === 'chat' ? 'chatOver' : 'checkOver'}`, { n: limit.limit })}</p>
      {!limit.paid && canShowPayments() && <Link to="/tarif" className={paper ? 'mt-1 inline-block font-bold text-slate-900 underline' : 'mt-1 inline-block font-bold text-cosmic-mint underline'}>{t('plan.more', { n: LIMITS.paid[limit.kind] })}</Link>}
    </div>
  )
}
