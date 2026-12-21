// =============================================================================
// DTM mock imtihon. To'liq mock 2026/2027 qabul mezonlariga mos: majburiy blok
// (ona tili, matematika, O'zbekiston tarixi — 10 tadan, 1.1 ball), 1-fan 30 × 3.1,
// 2-fan 30 × 2.1 — jami 90 savol, 189 ball.
// =============================================================================
import { BANK, DTM_SUBJECTS, toItem, type BankItem, type DtmItem, type DtmSubject } from './bank'
import { shuffle } from './history'

export type MockMode = 'full' | 'mini' | 'timed'
export type MockBlock = 'core' | 'first' | 'second'
export type MockItem = DtmItem & { points: number; block?: MockBlock }

export const MOCK_MINUTES: Record<MockMode, number> = { full: 180, mini: 40, timed: 60 }
export const CORE_SUBJECTS = ['native', 'math', 'history'] as const satisfies readonly DtmSubject[]

export interface MockPart { subject: DtmSubject; block?: MockBlock; correct: number; total: number; score: number; max: number }

const round1 = (n: number) => Math.round(n * 10) / 10

/** `subjects`: full — [1-fan, 2-fan]; timed — [fan]; mini — bo'sh. `seen` — avval chiqqan savollar, imkon bo'lsa takrorlanmaydi. */
export function buildMock(mode: MockMode, subjects: DtmSubject[], seen: readonly string[]): MockItem[] {
  const old = new Set(seen)
  const used = new Set<string>()
  const take = (pool: BankItem[], n: number, points: number, block?: MockBlock): MockItem[] => {
    const free = shuffle(pool.filter(q => !used.has(q.id)))
    const picked = [...free.filter(q => !old.has(q.id)), ...free.filter(q => old.has(q.id))].slice(0, n)
    picked.forEach(q => used.add(q.id))
    return picked.map(q => ({ ...toItem(q), points, block }))
  }
  if (mode === 'mini') return DTM_SUBJECTS.flatMap(s => take(BANK[s], 5, 1))
  if (mode === 'timed') return take(BANK[subjects[0]], 30, 1)
  return [
    ...CORE_SUBJECTS.flatMap(s => take(BANK[s].filter(q => q.core), 10, 1.1, 'core')),
    ...take(BANK[subjects[0]], 30, 3.1, 'first'),
    ...take(BANK[subjects[1]], 30, 2.1, 'second'),
  ]
}

/** Natija bloklar va fanlar bo'yicha, savollar tartibida. */
export function mockParts(items: readonly MockItem[], answers: readonly (number | null)[]): MockPart[] {
  const parts: MockPart[] = []
  items.forEach((it, i) => {
    let part = parts.find(p => p.subject === it.subject && p.block === it.block)
    if (!part) parts.push(part = { subject: it.subject, block: it.block, correct: 0, total: 0, score: 0, max: 0 })
    const ok = answers[i] === it.correct
    part.total += 1
    part.max = round1(part.max + it.points)
    if (ok) {
      part.correct += 1
      part.score = round1(part.score + it.points)
    }
  })
  return parts
}

export const sumParts = (parts: readonly MockPart[]) => ({
  correct: parts.reduce((n, p) => n + p.correct, 0),
  total: parts.reduce((n, p) => n + p.total, 0),
  score: round1(parts.reduce((n, p) => n + p.score, 0)),
  max: round1(parts.reduce((n, p) => n + p.max, 0)),
})
