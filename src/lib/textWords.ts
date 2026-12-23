// Matndagi o'quvchiga hali notanish so'zlar (tarjimasi bilan): blok matnidan oldin, IELTS testidan keyin ko'rsatiladi.
// So'zni asosiy shakliga keltirish qoidasi ilovadagi lib/data/lemma.dart bilan bir xil.
import { loadFullDictionary, type LookupEntry } from '@/data/vocabulary/lookup'
import { wordKnown } from '@/lib/articleFit'
import type { History } from '@/lib/adaptive'
import type { LessonLevel } from '@/types'

let data: Promise<{ words: Map<string, LookupEntry>; irregular: Record<string, string | undefined>; taught: Record<string, number | undefined> }> | null = null
const load = () => (data ??= Promise.all([loadFullDictionary(), import('@/data/path/words.json')]).then(([all, w]) => ({
  words: new Map(all.map(e => [e.en.toLowerCase(), e])),
  irregular: w.default.irregular as Record<string, string | undefined>, taught: w.default.taught as Record<string, number | undefined>,
})))

const CUTS: [end: string, cuts: [number, string?][]][] = [
  ['ies', [[3, 'y']]], ['ied', [[3, 'y']]], ['es', [[2], [1]]], ['ed', [[2], [1]]], ['s', [[1]]], ['ing', [[3], [3, 'e']]], ['ier', [[3, 'y']]],
  ['iest', [[4, 'y']]], ['er', [[2], [1]]], ['est', [[3], [2]]], ['ly', [[2]]],
]
export function lemma(token: string, known: (w: string) => boolean, irregular: Record<string, string | undefined>): string | null {
  const w = token.toLowerCase().replace(/’/g, "'").replace(/('s|')$/, '')
  if (known(w)) return w
  const base = irregular[w]
  if (base && known(base)) return base
  for (const [end, cuts] of CUTS) {
    if (!w.endsWith(end)) continue
    for (const [n, add = ''] of cuts) {
      const x = w.slice(0, -n) + add
      if (x.length < 2) continue
      if (known(x)) return x
      if (x.length > 3 && x.at(-1) === x.at(-2) && known(x.slice(0, -1))) return x.slice(0, -1)
    }
  }
  return null
}

export interface TextWords {
  /** Tanish so'zlar ulushi (0–1). */
  coverage: number
  /** Bilish ehtimoli yarmidan past so'zlar: matnda ko'p uchraydigani birinchi. */
  unknown: LookupEntry[]
}

export async function textWords(text: string, level: LessonLevel | undefined, doneShare: number, history: History, now = Date.now()): Promise<TextWords> {
  const { words, irregular, taught } = await load()
  // Gap o'rtasida ham bosh harf bilan yozilib, kichik harfda uchramaydigan so'z — ism yoki joy nomi.
  const found = [...text.matchAll(/[A-Za-z]+(?:['’-][A-Za-z]+)*/g)].map(m => ({ x: m[0], first: /(^|[.!?:]["'”’)]*\s+|\n\s*|["“‘(])$/.test(text.slice(Math.max(0, m.index - 6), m.index)) || m.index === 0 }))
  const lower = new Set(found.filter(({ x }) => /^[a-z]/.test(x)).map(({ x }) => x))
  const names = new Set(found.filter(({ x, first }) => !first && /^[A-Z]/.test(x) && x !== 'I' && !lower.has(x.toLowerCase())).map(({ x }) => x))
  const count = new Map<string, number>()
  let extra = 0
  for (const { x } of found) {
    if (names.has(x)) continue
    const w = lemma(x, s => words.has(s), irregular)
    if (w) count.set(w, (count.get(w) ?? 0) + 1)
    else extra++
  }
  let total = extra, sum = extra * 0.2
  const unknown: { e: LookupEntry; n: number; p: number }[] = []
  for (const [w, n] of count) {
    const e = words.get(w)!, p = wordKnown(history[e.en], e.rank ?? 5000, taught[w] ?? -1, level, doneShare, now)
    total += n
    sum += n * p
    if (p < 0.5 && e.uz) unknown.push({ e, n, p })
  }
  return { coverage: total ? sum / total : 1, unknown: unknown.sort((a, b) => b.n - a.n || a.p - b.p).map(x => x.e) }
}
