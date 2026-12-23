// Moslashuvchan daraja testi (CAT) — ilovadagi lib/data/placement.dart (AdaptivePlacement) nusxasi.
// Bilim — bitta son (0 = A1 … 4 = C1 savollarining qiyinligi) va chegara keskinligi (kimdadir asta kamayadi, kimdadir
// «shu yergacha biladi»). Har javobdan keyin taqsimot yangilanadi, keyingi savol natijaga eng ko'p aniqlik qo'shadigan
// bosqichdan olinadi, 85% ishonchda test tugaydi.
import { tilt } from '@/lib/calibration'
import { shuffle, shuffleOptions, type ChoiceQuestion } from '@/lib/shuffle'
import type { LessonLevel } from '@/types'

export const PLACEMENT_MIN = 10, PLACEMENT_MAX = 20
const CONFIDENCE = 0.85, GUESS = 0.25
/** [bilim, keskinlik] juftliklari. */
const GRID = [1.6, 3, 6].flatMap(a => Array.from({ length: 86 }, (_, i): [number, number] => [-2 + 0.1 * i, a]))
const MEAN: Record<LessonLevel, number> = { beginner: 0.5, elementary: 1.2, intermediate: 2.5, advanced: 4 }

const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0)
const knows = ([t, a]: [number, number], stage: number) => 1 / (1 + Math.exp(-a * (t - stage)))
const entropy = (q: number[]) => q.reduce((a, v) => (v > 0 ? a - v * Math.log(v) : a), 0)

export class AdaptivePlacement {
  asked = 0
  private p: number[]
  private pools: ChoiceQuestion[][]

  /** `harder` — savolning bosqichdagi boshqa savollarga nisbatan qiyinligi (lib/calibration.ts). */
  constructor(stages: { questions: ChoiceQuestion[] }[], level?: LessonLevel, seen: (id: string) => boolean = () => false, private harder: (id: string) => number = () => 0) {
    const mean = level ? MEAN[level] : 1.5
    this.p = GRID.map(([t]) => Math.exp(-0.5 * ((t - mean) / 2) ** 2))
    this.normalize()
    this.pools = stages.map(s => {
      const all = shuffle(s.questions).map(shuffleOptions)
      return [...all.filter(q => !seen(q.id)), ...all.filter(q => seen(q.id))]
    })
  }

  private normalize() { const n = sum(this.p); this.p = this.p.map(v => v / n) }

  private levels(p: number[]) {
    const out = Array<number>(this.pools.length + 1).fill(0)
    p.forEach((v, i) => { out[Math.min(this.pools.length, Math.max(0, Math.floor(GRID[i][0] - Math.LN2 / GRID[i][1]) + 1))] += v })
    return out
  }

  get done() {
    return this.asked >= PLACEMENT_MAX || this.pools.every(q => !q.length)
      || (this.asked >= PLACEMENT_MIN && Math.max(...this.levels(this.p)) >= CONFIDENCE)
  }

  next(): { stage: number; question: ChoiceQuestion } | null {
    if (this.done) return null
    let best: [number, number] | null = null
    this.pools.forEach((pool, s) => {
      if (!pool.length) return
      const right = this.p.map((v, i) => v * (knows(GRID[i], s) * (1 - GUESS) + GUESS))
      const left = (part: number[]) => { const m = sum(part); return m <= 0 ? 0 : m * entropy(this.levels(part).map(v => v / m)) }
      const e = left(right) + left(this.p.map((v, i) => v - right[i]))
      if (!best || e < best[0]) best = [e, s]
    })
    const stage = best![1]
    return { stage, question: this.pools[stage].shift()! }
  }

  /** Hozirgi bahoga ko'ra shu bosqich savoliga to'g'ri javob ehtimoli. */
  chance(stage: number, skipped = false) {
    const guess = skipped ? 0 : GUESS
    return sum(this.p.map((v, i) => { const k = knows(GRID[i], stage); return v * (k + (1 - k) * guess) }))
  }

  answered(stage: number, ok: boolean, skipped = false, id = '') {
    this.asked++
    const harder = this.harder(id)
    this.p = this.p.map((v, i) => {
      const k = tilt(knows(GRID[i], stage), harder)
      return v * (ok ? k + (1 - k) * GUESS : skipped ? 1 - k : (1 - k) * (1 - GUESS))
    })
    this.normalize()
  }

  /** Har natija ehtimoli: [A1 gacha, A1, …, C1]. */
  get shares() { return this.levels(this.p) }

  /** O'tilgan bosqichlar soni (0–5). */
  get passed() { const q = this.shares; return q.indexOf(Math.max(...q)) }
}
