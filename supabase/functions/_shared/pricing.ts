// Single source of truth for plan prices (so'm), shared by payme-merchant and
// click-merchant. Previously duplicated verbatim in both files — a price
// change applied to one and not the other would have silently desynced billing.
export const PLAN_PRICE_UZS: Partial<Record<'premium' | 'family', number>> = {
  // Prices are set by the owner after the real AI cost is measured. Until then the
  // merchant functions refuse every payment, because no amount matches.
};
