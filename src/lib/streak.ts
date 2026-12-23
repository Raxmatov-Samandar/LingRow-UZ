/** Bugun (yoki kecha)dan orqaga uzilmagan kunlar soni; kunlar — `toDateString()` ko'rinishida. */
export function streakOf(days: Set<string>): number {
  const d = new Date()
  if (!days.has(d.toDateString())) d.setDate(d.getDate() - 1)
  let n = 0
  while (days.has(d.toDateString())) {
    n += 1
    d.setDate(d.getDate() - 1)
  }
  return n
}
