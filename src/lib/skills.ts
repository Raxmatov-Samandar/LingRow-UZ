// Mavzuni bilish ehtimoli — Bayesian Knowledge Tracing, ilovadagi lib/data/skill_model.dart bilan bir xil hisob.
// So'zlar bilan bitta tarixda saqlanadi (`#skill:<dars>`): barqarorlik o'rnida ehtimol × 100, takrorlar o'rnida javoblar
// soni. Shuning uchun saytda va ilovada bitta "zaif joylar" ro'yxati chiqadi.
import { historyNow, saveMemory, type History, type Memory } from '@/lib/adaptive'
import { harderBy, noteAnswer, tilt } from '@/lib/calibration'
import evidence from '@/data/path/evidence.json'

const START = 0.35, LEARN = 0.1, SLIP = 0.1, FLOOR = 0.2, HOUR = 3_600_000
/** Bilish ehtimoli shundan past mavzu — zaif joy. */
export const WEAK = 0.6

export const skillKey = (lesson: string) => `#skill:${lesson}`

/** Hozir bilish ehtimoli: uzoq ishlanmagan mavzu asta pasayadi, ko'p mashq qilingani sekinroq. */
export function skillNow(m: Memory, now: number): number {
  const p = m[0] / 100
  if (p <= FLOOR) return p
  const days = Math.max(0, Math.trunc((now - m[2]) / HOUR) / 24)
  return FLOOR + (p - FLOOR) * Math.pow(0.5, days / (30 + 3 * m[3]))
}

/** To'g'ri javob ehtimoli: biladiganlarda (adashish hisobga olingan) va bilmaydiganlarda (taxmin). */
const chances = (guess: number, harder: number) => [tilt(1 - SLIP, harder), tilt(guess, harder)]
export function answerChance(m: Memory | undefined, guess: number, harder: number, now: number): number {
  const p = m ? skillNow(m, now) : START, [knows, lucky] = chances(guess, harder)
  return p * knows + (1 - p) * lucky
}

/** `guess` — bilmasdan topish ehtimoli (variantlar sonining teskarisi; yozma javobda 0,03), `harder` — savol qiyinligi. */
export function answerSkill(old: Memory | undefined, ok: boolean, guess: number, now: number, harder = 0): Memory {
  const p = old ? skillNow(old, now) : START, [knows, lucky] = chances(guess, harder)
  const post = ok ? (p * knows) / (p * knows + (1 - p) * lucky) : (p * (1 - knows)) / (p * (1 - knows) + (1 - p) * (1 - lucky))
  return [Math.min(0.99, Math.max(0.01, post + (1 - post) * LEARN)) * 100, 5, now, (old?.[3] ?? 0) + 1, 0]
}

/** `item` — savol kaliti: qiyinligi hisobga olinadi va birinchi javob uni o'lchashga qo'shiladi. */
export interface Evidence { lesson: string; ok: boolean; guess: number; item?: string }

/** Test yoki mashq javoblari: har biri o'z mavzusini yangilaydi. */
export function learn(answers: Evidence[]) {
  const now = Date.now(), old = historyNow(), rows: Record<string, Memory> = {}
  for (const { lesson, ok, guess, item } of answers) {
    const key = skillKey(lesson), before = rows[key] ?? old[key]
    if (item && (old[item]?.[3] ?? 1) <= 1) noteAnswer(item, ok, answerChance(before, guess, 0, now))
    rows[key] = answerSkill(before, ok, guess, now, harderBy(item))
  }
  if (answers.length) saveMemory(rows)
}

export const guessOf = (e: { type: string; options?: readonly string[] }) => (e.type === 'choice' && e.options ? 1 / e.options.length : 0.03)

/** Daraja testi, imtihon yoki Error DNA savoli qaysi mavzudan. */
const TOPICS: Record<string, string | undefined> = evidence.topics
const EXAM: Record<string, string[] | undefined> = evidence.exam
export function topicOf(questionId: string): string | undefined {
  const [, level, n] = /^(\w+)-grammar-(\d+)$/.exec(questionId) ?? []
  return TOPICS[questionId] ?? (level ? EXAM[level]?.[Number(n) - 1] : undefined)
}

export interface WeakSpot { lesson: string; known: number }
/** Zaif mavzular, eng zaifi birinchi. `prefix` — faqat shu turdagilar (masalan, `dtm-`). */
export function weakSpots(history: History, now = Date.now(), only: (lesson: string) => boolean = l => !l.startsWith('dtm-')): WeakSpot[] {
  return Object.entries(history)
    .filter(([k]) => k.startsWith('#skill:') && only(k.slice(7)))
    .map(([k, m]) => ({ lesson: k.slice(7), known: skillNow(m, now) }))
    .filter(w => w.known < WEAK)
    .sort((a, b) => a.known - b.known || a.lesson.localeCompare(b.lesson))
}
