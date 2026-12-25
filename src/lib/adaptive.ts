// =============================================================================
// Testlarni o'quvchiga moslash. Ilovadagi lib/data/adaptive.dart va word_memory.dart bilan bir xil:
//   - har savolning tarixi FSRS-5 holatida (barqarorlik, qiyinlik, vaqt) saqlanadi;
//   - xato qilingan yoki vaqti kelgan savol har testda har ikkinchi o'rinda qaytadi, qolgani — keraklisi oldinroq;
//   - akkauntga word_memory (0041) orqali yoziladi, shuning uchun ilova va sayt bitta tarixdan foydalanadi.
// Kalit: so'zning o'zi yoki `#idiom:…`, `#dna:…`, `#place:…`, `#dtm:…`, `#ex:…`; `#skill:…` — mavzu (lib/skills.ts),
// `#text:…` — Reading/Listening ko'nikmasi (lib/textSkill.ts); `#xp:…`, `#saved:…` — store/progress.ts.
// =============================================================================
import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { useAuth } from '@/store/auth'

/** [barqarorlik (kun), qiyinlik 1–10, oxirgi vaqt (ms), takrorlar, unutishlar] */
export type Memory = [number, number, number, number, number]
export type History = Readonly<Record<string, Memory>>

const W = [0.40255, 1.18385, 3.173, 15.69105, 7.1949, 0.5345, 1.4604, 0.0046, 1.54575, 0.1192,
  1.01925, 1.9395, 0.11, 0.29605, 2.2698, 0.2315, 2.9898, 0.51655, 0.6621]
const DAY = 86_400_000
const clamp = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x))
const d0 = (g: number) => W[4] - Math.exp(W[5] * (g - 1)) + 1

export const recall = (m: Memory, now: number) => Math.pow(1 + (19 / 81) * Math.max(0, now - m[2]) / DAY / m[0], -0.5)

/** Takrorlash kuni boshlanganmi (soatsiz). */
export function isDue(m: Memory, now: number): boolean {
  const due = new Date(m[2])
  due.setHours(0, 0, 0, 0)
  due.setDate(due.getDate() + clamp(Math.round(m[0]), 1, 365))
  return due.getTime() <= now
}

/** Kartochkadagi baho: 1 — esimda yo'q, 2 — qiyin, 3 — yaxshi, 4 — oson. */
export type Grade = 1 | 2 | 3 | 4

/** Javobdan keyingi holat. Testda faqat xato (1) va to'g'ri (3). */
export function review(m: Memory | undefined, answer: boolean | Grade, now: number): Memory {
  const g = answer === true ? 3 : answer === false ? 1 : answer, ok = g > 1
  if (!m) return [W[g - 1], clamp(d0(g), 1, 10), now, 1, ok ? 0 : 1]
  const [s, d, last, reps, lapses] = m
  const r = recall(m, now)
  let next: number
  if (now - last < DAY) next = s * Math.exp(W[17] * (g - 3 + W[18]))
  else if (!ok) next = Math.min(s / Math.exp(W[17] * W[18]), W[11] * Math.pow(d, -W[12]) * (Math.pow(s + 1, W[13]) - 1) * Math.exp(W[14] * (1 - r)))
  else next = s * (1 + Math.exp(W[8]) * (11 - d) * Math.pow(s, -W[9]) * (Math.exp(W[10] * (1 - r)) - 1) * (g === 2 ? W[15] : g === 4 ? W[16] : 1))
  const step = d - W[6] * (g - 3) * (10 - d) / 9
  return [clamp(next, 0.1, 3650), clamp(W[7] * d0(4) + (1 - W[7]) * step, 1, 10), now, reps + 1, lapses + (ok ? 0 : 1)]
}

export function hash(s: string): string {
  let h = 2166136261 | 0
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) & 0x7fffffff
  return h.toString(36)
}
export function itemKey(kind: 'idiom' | 'dna' | 'place' | 'dtm' | 'ex' | 'exam' | 'rl', id: string): string {
  const k = `#${kind}:${id}`
  return k.length <= 80 ? k : `#${kind}:${hash(id)}`
}
/** Dars mashqi: ilovadagi kalit bilan bir xil (savol|tinglash matni), shuning uchun xatolar ikkalasida umumiy. */
export const exerciseKey = (lesson: string, question: string) => itemKey('ex', `${lesson}:${hash(question + '|')}`)
export const dnaKey = (q: { options: string[] }) => itemKey('dna', hash([...q.options].sort().join('|')))

/** Savol hozir qanchalik kerak (0–1): xato qilingani yuqori, yangisi o'rtada, yaqinda bilgani past. */
export function itemNeed(m: Memory | undefined, now: number): number {
  if (!m) return 0.55
  if (m[0] < 1) return 0.9
  const forgotten = 1 - recall(m, now)
  return isDue(m, now) ? Math.max(0.6, forgotten) : forgotten
}

/** Tarix bo'lmasa oddiy aralashtirish. `boost` — qo'shimcha ko'paytuvchi (masalan, mavzu zaifligi). */
export function adaptiveOrder<T>(items: readonly T[], key: (item: T) => string, history: History, now = Date.now(), boost: (item: T) => number = () => 1): T[] {
  const scored = items.map(item => {
    const need = itemNeed(history[key(item)], now)
    return { item, need, at: Math.log(1 - Math.random()) / ((0.03 + need * need) * boost(item)) }
  }).sort((a, b) => b.at - a.at)
  const urgent = scored.filter(s => s.need >= 0.6), other = scored.filter(s => s.need < 0.6)
  const out: T[] = []
  for (let i = 0; i < Math.max(urgent.length, other.length); i++) {
    if (urgent[i]) out.push(urgent[i].item)
    if (other[i]) out.push(other[i].item)
  }
  return out
}

// ── Saqlash: har akkaunt alohida ─────────────────────────────────────────────

interface MemoryState {
  byUser: Record<string, Record<string, Memory>>
  merge: (user: string, rows: Record<string, Memory>) => void
}
const EMPTY: History = {}
export const XP_PREFIX = '#xp:'
/** Oxirgi vaqtdagi holat yangiroq; XP hisoblagichi esa faqat o'sadi — kattasi. */
const newer = (k: string, a: Memory, b: Memory) => (k.startsWith(XP_PREFIX) ? a[3] > b[3] : a[2] > b[2])
const uid = () => useAuth.getState().user?.id ?? 'guest'

export const useMemory = create<MemoryState>()(persist((set) => ({
  byUser: {},
  /** Har kalitda oxirgi vaqtdagi holat qoladi. */
  merge: (user, rows) => set(s => {
    const own = { ...s.byUser[user] }
    for (const [k, m] of Object.entries(rows)) if (!own[k] || newer(k, m, own[k])) own[k] = m
    return { byUser: { ...s.byUser, [user]: own } }
  }),
}), { name: 'lr-memory' }))

export const historyNow = (): History => useMemory.getState().byUser[uid()] ?? EMPTY

export const saveMemory = (rows: Record<string, Memory>) => useMemory.getState().merge(uid(), rows)

/** Test javoblari: kalit → to'g'rimi (kartochkada — baho). */
export function remember(answers: Record<string, boolean | Grade>) {
  const now = Date.now(), old = historyNow()
  saveMemory(Object.fromEntries(Object.entries(answers).map(([k, ok]) => [k, review(old[k], ok, now)])))
}
