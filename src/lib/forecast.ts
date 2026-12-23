// Imtihon prognozi — ilovadagi lib/data/forecast.dart bilan bir xil: har savolga to'g'ri javob ehtimoli mavzular modeli
// va so'zlar xotirasidan olinadi, ular qo'shilib natijalar taqsimoti chiqadi (Poisson–binomial).
import { recall, type History } from '@/lib/adaptive'
import { skillKey, skillNow, topicOf } from '@/lib/skills'

const SLIP = 0.1, GUESS = 0.25, UNSEEN = 0.35
const clamp = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x))
const mean = (xs: number[]) => xs.reduce((a, b) => a + b, 0) / xs.length

export const rightChance = (known: number, slip = SLIP) => known * (1 - slip) + (1 - known) * GUESS

/** Model har javobga 10% "o'rgandi" qo'shadi; prognoz uchun ehtiyotkorroq — shu qo'shimchasiz. */
export const sure = (known: number) => clamp((known - 0.1) / 0.9, 0.01, 0.99)

/** d[k] — aynan k ta to'g'ri javob ehtimoli. */
export function scoreDistribution(ps: number[]): number[] {
  return ps.reduce((d, p) => Array.from({ length: d.length + 1 }, (_, k) => (d[k] ?? 0) * (1 - p) + (k ? d[k - 1] * p : 0)), [1])
}

const shift = (p: number, by: number) => 1 / (1 + Math.exp(-(Math.log(p / (1 - p)) + by)))

export interface Forecast {
  /** Natija 10 tadan 8 marta shu oraliqda. */
  low: number; high: number; total: number
  pass: number
  seen: number; topics: number
  gains: { lesson: string; gain: number }[]
  /** Mavzularning yarmi ham ishlanmagan bo'lsa, foiz ko'rsatilmaydi. */
  reliable: boolean
}

export function examForecast(
  sections: { id: string; questions: { id: string }[] }[], words: string[], needed: number, history: History, now = Date.now(),
): Forecast {
  const lessonOf = (id: string) => topicOf(id), skill = (l: string) => history[skillKey(l)]
  const grammar = sections.filter(s => s.id === 'grammar').flatMap(s => s.questions)
  const seenNow = grammar.flatMap(q => { const l = lessonOf(q.id), m = l && skill(l); return m ? [sure(skillNow(m, now))] : [] })
  const general = seenNow.length ? mean(seenNow) : UNSEEN
  const newTopic = (general + UNSEEN) / 2, newWord = Math.max(UNSEEN, 0.75 * general)
  const vocab = words.length ? mean(words.map(w => (history[w] ? recall(history[w], now) : newWord))) : UNSEEN

  const asked = new Map<string, number>(), known = new Map<string, number>()
  const plan: { known: number; slip: number }[] = []
  for (const s of sections) {
    if (s.id === 'reading') continue
    for (const q of s.questions) {
      const l = lessonOf(q.id)
      if (s.id === 'vocab' || !l) { plan.push({ known: vocab, slip: 0 }); continue }
      const m = skill(l)
      asked.set(l, (asked.get(l) ?? 0) + 1)
      known.set(l, m ? sure(skillNow(m, now)) : newTopic)
      plan.push({ known: known.get(l)!, slip: SLIP })
    }
  }
  const average = mean(plan.map(p => p.known))
  for (const s of sections) if (s.id === 'reading') plan.push(...s.questions.map(() => ({ known: average, slip: SLIP })))

  const d = Array<number>(plan.length + 1).fill(0)
  for (const [by, weight] of [[-0.35, 0.25], [0, 0.5], [0.35, 0.25]]) {
    scoreDistribution(plan.map(p => rightChance(shift(clamp(p.known, 0.02, 0.98), by), p.slip))).forEach((v, k) => { d[k] += weight * v })
  }
  const quantile = (q: number) => { let sum = 0; return Math.max(0, d.findIndex(v => (sum += v) >= q)) }
  return {
    low: quantile(0.1), high: quantile(0.9), total: plan.length,
    pass: clamp(d.slice(needed).reduce((a, b) => a + b, 0), 0, 1),
    seen: [...asked.keys()].filter(skill).length, topics: asked.size,
    reliable: [...asked.keys()].filter(skill).length * 2 >= asked.size,
    gains: [...asked].filter(([l]) => known.get(l)! < 0.9)
      .map(([lesson, n]) => ({ lesson, gain: n * (0.95 - known.get(lesson)!) * (1 - SLIP - GUESS) }))
      .sort((a, b) => b.gain - a.gain || a.lesson.localeCompare(b.lesson)),
  }
}
