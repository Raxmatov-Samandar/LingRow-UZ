// So'z testlari uchun: ikki tarjimada umumiy ma'no bormi. "kasal" (ill) va "kasal" (sick), "sovg'a" (gift) va
// "hozirgi; sovg'a" (present) — bir savolda birga chiqsa, ikkita to'g'ri javob bo'lib qoladi.
// Ilovadagi nusxasi: lib/data/same_sense.dart.

/** Tarjimadagi alohida ma'nolar: qavsdagi izohsiz, `;`, `,` va `/` bo'yicha bo'linadi. */
export const senses = (gloss: string): string[] =>
  gloss.toLowerCase().replace(/\([^)]*\)/g, ' ').split(/[;,/]/).map(s => s.trim().replace(/\s+/g, ' ')).filter(Boolean)

export function sameSense(a: string, b: string): boolean {
  const x = new Set(senses(a))
  return senses(b).some(s => x.has(s))
}
