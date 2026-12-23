// Tilmo: so'z shakllari. Lug'at (6302 so'z) va noto'g'ri fe'llar jadvalidan har so'zning turi va shakli aniqlanadi.
import data from '@/data/tutor/shakllar.json'
import common from '@/data/tutor/tanish.json'

export interface Entry { en: string; rank?: number; pos: string; ipaUs?: string; ipaUk?: string; uz: string; ru?: string; defEn?: string; defUz?: string; exampleEn?: string; exampleUz?: string }
export type VerbForm = 'base' | 's' | 'past' | 'pp' | 'ing'

const V: Record<string, [past: string, pp: string]> = data.verbs as unknown as Record<string, [string, string]>
const PLURAL: Record<string, string> = data.plurals, COMPARE: Record<string, [string, string]> = data.compare as unknown as Record<string, [string, string]>
export const UNCOUNTABLE = new Set<string>(data.uncountable)
const first = (s: string) => s.split('/')[0]

const VOWEL = /[aeiou]/
/** Oxirgi undosh ikkilanadimi: stop → stopping, lekin open → opening. */
const doubles = (w: string) => /^[^aeiou]*[aeiou][bdfgklmnprtvz]$/.test(w) || /(?:refer|prefer|occur|begin|forget|admit|permit|regret|travel|cancel|control|plan|submit|commit)$/.test(w)
export function verbS(v: string) { return v === 'be' ? 'is' : v === 'have' ? 'has' : /(?:s|x|z|ch|sh|o)$/.test(v) ? v + 'es' : /[^aeiou]y$/.test(v) ? v.slice(0, -1) + 'ies' : v + 's' }
export function verbIng(v: string) { return v === 'be' ? 'being' : /ie$/.test(v) ? v.slice(0, -2) + 'ying' : /[^eoy]e$/.test(v) ? v.slice(0, -1) + 'ing' : doubles(v) ? v + v.at(-1) + 'ing' : v + 'ing' }
const regular = (v: string) => (/e$/.test(v) ? v + 'd' : /[^aeiou]y$/.test(v) ? v.slice(0, -1) + 'ied' : doubles(v) ? v + v.at(-1) + 'ed' : v + 'ed')
export const verbPast = (v: string) => (V[v] ? V[v][0] : regular(v))
export const verbPp = (v: string) => (V[v] ? V[v][1] : regular(v))
export const irregular = (v: string) => !!V[v]
export function plural(n: string) { return PLURAL[n] ?? (/(?:s|x|z|ch|sh)$/.test(n) ? n + 'es' : /[^aeiou]y$/.test(n) ? n.slice(0, -1) + 'ies' : n + 's') }
export const irregularPlural = (n: string) => !!PLURAL[n]
export function compare(a: string): [string, string] {
  if (COMPARE[a]) return COMPARE[a]
  const syll = (a.replace(/e$/, '').match(/[aeiouy]+/g) ?? []).length
  if (syll > 2 || (syll === 2 && !/(?:y|ow|le|er|et)$/.test(a)) || /(?:ed|ing|ful|less|ous)$/.test(a)) return ['more ' + a, 'the most ' + a]
  const stem = /[^aeiou]y$/.test(a) ? a.slice(0, -1) + 'i' : /e$/.test(a) ? a.slice(0, -1) : /^[^aeiou]*[aeiou][bdgmnpt]$/.test(a) ? a + a.at(-1) : a
  return [stem + 'er', 'the ' + stem + 'est']
}

const BITS = Uint8Array.from(atob(common.data), c => c.charCodeAt(0))
const fnv = (s: string, seed: number) => { let h = (2166136261 ^ seed) >>> 0; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; return h }
/** Ko'p ishlatiladigan ~40 ming so'z ichida bormi (scripts/tilmo/tanish.py). */
export function commonWord(w: string): boolean {
  const a = fnv(w, 0), b = (fnv(w, 0x9e3779b9) | 1) >>> 0
  for (let k = 0; k < common.k; k++) { const i = (a + k * b) % common.bits; if (!(BITS[i >> 3] & (1 << (i & 7)))) return false }
  return true
}

export class Words {
  readonly byEn = new Map<string, Entry>()
  readonly nouns = new Set<string>()
  readonly adjs = new Set<string>()
  readonly advs = new Set<string>()
  private verbs = new Map<string, { base: string; forms: Set<VerbForm> }>()
  private plurals = new Map<string, string>()
  constructor(readonly list: Entry[]) {
    for (const e of list) { const k = e.en.toLowerCase(); if (!this.byEn.has(k)) this.byEn.set(k, e) }
    const add = (w: string, base: string, f: VerbForm) => { for (const x of w.split('/')) { const e = this.verbs.get(x); if (!e) this.verbs.set(x, { base, forms: new Set([f]) }); else if (e.base === base) e.forms.add(f) } }
    const bases = new Set<string>([...Object.keys(V), ...data.verbExtra, ...list.filter(e => e.pos === 'verb').map(e => e.en.toLowerCase())])
    // Fe'l bo'lgan so'zning asosiy shakli boshqasining tuslangan shaklidan ustun (found ≠ find emas: avval noto'g'ri fe'llar).
    for (const v of bases) add(v, v, 'base')
    for (const v of bases) { add(verbPast(v), v, 'past'); add(verbPp(v), v, 'pp'); add(verbS(v), v, 's'); add(verbIng(v), v, 'ing') }
    for (const v of ['found', 'felt', 'left', 'saw', 'lay']) { const b = Object.entries(V).find(([, [p]]) => first(p) === v)?.[0]; if (b) this.verbs.set(v, { base: b, forms: new Set<VerbForm>(first(V[b][1]) === v ? ['past', 'pp'] : ['past']) }) }
    for (const e of list) {
      const k = e.en.toLowerCase()
      if (e.pos === 'noun') this.nouns.add(k)
      else if (e.pos.startsWith('adj')) this.adjs.add(k)
      else if (e.pos === 'adv') this.advs.add(k)
    }
    for (const n of data.nounExtra) this.nouns.add(n)
    for (const a of data.adjExtra) this.adjs.add(a)
    for (const n of this.nouns) if (!UNCOUNTABLE.has(n)) this.plurals.set(plural(n), n)
    for (const [s, p] of Object.entries(PLURAL)) { this.nouns.add(s); this.plurals.set(p, s) }
  }
  verb(w: string) { return this.verbs.get(w.toLowerCase()) }
  isVerb(w: string, f: VerbForm) { return !!this.verb(w)?.forms.has(f) }
  /** Ko'plik shakli bo'lsa — birligi. */
  singular(w: string) { const s = this.plurals.get(w.toLowerCase()); return s && s !== w.toLowerCase() ? s : undefined }
  known(w: string) { const k = w.toLowerCase(); return this.byEn.has(k) || commonWord(k) || this.verbs.has(k) || this.plurals.has(k) || this.nouns.has(k) || this.adjs.has(k) || !!COMPARED.get(k) || KNOWN.has(k) || (/ly$/.test(k) && (this.adjs.has(k.slice(0, -2)) || this.adjs.has(k.slice(0, -3) + 'y') || this.adjs.has(k.slice(0, -1) + 'e'))) }
  /** Lug'atdagi asosiy shakl: benefits → benefit, went → go. */
  lookup(w: string): Entry | undefined {
    const k = w.toLowerCase().trim(), v = this.verb(k)
    return this.byEn.get(k) ?? this.byEn.get(this.singular(k) ?? '') ?? (v && this.byEn.get(v.base)) ?? this.byEn.get(COMPARED.get(k) ?? '') ?? (/ly$/.test(k) ? this.byEn.get(k.slice(0, -2)) ?? this.byEn.get(k.slice(0, -3) + 'y') : undefined)
  }
  /** Imlo xatosi bilan yozilgan so'zga eng yaqini; tez-tez ishlatiladigani ustun. */
  nearest(w: string, max = w.length > 6 ? 2 : 1): Entry | undefined {
    const k = w.toLowerCase()
    if (MISSPELT[k]) return this.byEn.get(MISSPELT[k])
    if (k.length < 4) return undefined
    let best: Entry | undefined, score = Infinity
    for (const e of this.list) {
      const c = e.en.toLowerCase()
      if (Math.abs(c.length - k.length) > max || (c[0] !== k[0] && c[1] !== k[1])) continue
      const d = distance(k, c, max)
      if (d > max) continue
      const s = d * 4 + Math.log((e.rank ?? 9000) + 50) / 3 + (c[0] === k[0] ? 0 : 1.5)
      if (s < score) { score = s; best = e }
    }
    return best
  }
}
const COMPARED = new Map(Object.entries(COMPARE).flatMap(([a, [c, s]]) => [...c.split('/'), ...s.split('/')].map(x => [x, a] as const)))
const KNOWN = new Set<string>(data.known)
export const MISSPELT: Record<string, string> = data.misspelt

/** Qo'shni harflar almashishini ham bitta xato deb oladigan tahrir masofasi. */
export function distance(a: string, b: string, max = 2): number {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]) as number[][]
  for (let j = 1; j <= b.length; j++) d[0][j] = j
  for (let i = 1; i <= a.length; i++) {
    let low = Infinity
    for (let j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1))
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1)
      low = Math.min(low, d[i][j])
    }
    if (low > max) return max + 1
  }
  return d[a.length][b.length]
}
/** a yoki an: tovushga qarab (a university, an hour). */
export function article(w: string): 'a' | 'an' {
  const k = w.toLowerCase()
  if (/^(?:hour|honest|honour|honor|heir)/.test(k)) return 'an'
  if (/^(?:uni(?!n|m)|use|usu|uk|euro|ewe|one|once|ubiq|util|utop|eu|uri)/.test(k)) return 'a'
  if (/^(?:mp|fbi|x-|sms|f$|h$|l$|m$|n$|r$|s$|x$)/.test(k)) return 'an'
  return VOWEL.test(k[0]) || /^8|^11|^18/.test(k) ? 'an' : 'a'
}
