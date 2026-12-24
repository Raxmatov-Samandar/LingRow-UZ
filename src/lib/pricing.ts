// Frontend mirror of supabase/functions/_shared/pricing.ts — the browser
// bundle can't import a Deno module directly, so this must be kept in sync
// by hand. These are the amounts Payme/Click actually charge; the old
// Billing page showed unrelated made-up USD prices that didn't match.
export const PLAN_PRICE_UZS: Partial<Record<'premium' | 'family', number>> = {
  // Prices are set by the owner after the real AI cost is measured. Until then the
  // merchant functions refuse every payment, because no amount matches.
};

export function formatUzs(amount: number): string {
  return `${amount.toLocaleString('en-US')} so'm`;
}
