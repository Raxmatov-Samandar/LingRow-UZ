// Reading va Listening modeli. Savollar matnga bog'langan — ularni alohida qaytarib bo'lmaydi, shuning uchun savol emas,
// ko'nikma o'lchanadi: umumiy bilim (bitta son, darajalar bilan bir shkalada) va savol turlari bo'yicha og'ish.
// Har javobdan keyin Rasch modeli bo'yicha yangilanadi: qiyin matndagi to'g'ri javob ko'proq, osondagisi kamroq dalil.
// Umumiy jadvalda (word_memory): `#text:reading` → [(bilim + 10) × 100, 1 + 3 × noaniqlik, vaqt, javoblar, IELTS javoblari],
// `#text:reading:gap` → shu turdagi og'ish, o'sha ko'rinishda.
import { historyNow, saveMemory, type History, type Memory } from '@/lib/adaptive'
import { harderBy, noteAnswer } from '@/lib/calibration'
import { scoreDistribution } from '@/lib/forecast'
import { bandOf, type IeltsPart } from '@/lib/ieltsBand'
import { levelIndex } from '@/lib/path/levels'
import type { LessonLevel } from '@/types'

/** tf — True/False/Not Given, choice — variant tanlash, match — moslashtirish, heading — sarlavha, gap — bo'sh joyni to'ldirish. */
export const TEXT_TYPES = ['tf', 'choice', 'match', 'heading', 'gap'] as const
export type TextType = (typeof TEXT_TYPES)[number]

// Shkala: B1 matni = 0, har daraja 1,25. B1–B2 bitta daraja (intermediate) — o'rtasi. O'quvchi o'z darajasining o'rtasida
// shu daraja matnidan 0,5 yuqori turadi. IELTS bo'limlari shunday joylashtirilganki, B2 o'rtasi ≈ 6.0–6.5 band beradi.
const LEVEL = [-2.5, -1.25, 0.6, 2.5]
/** `stage` — B1–B2 darajasida blok qaysi bosqichdan ekani. */
export const levelDifficulty = (level?: LessonLevel, stage?: string) => (stage === 'B1' ? 0 : stage === 'B2' ? 1.25 : LEVEL[levelIndex(level)])
const IELTS: Record<'AC' | 'GT' | 'listening', number[]> = { AC: [1.1, 1.65, 2.2], GT: [0.1, 0.8, 1.5], listening: [0.7, 1.3, 1.8, 2.2] }
export const ieltsDifficulty = (part: IeltsPart, module: 'AC' | 'GT', section: number) => {
  const d = IELTS[part === 'listening' ? 'listening' : module]
  return d[Math.min(d.length - 1, Math.max(0, section))]
}

const PRIOR = 2, TYPE_PRIOR = 0.25, DRIFT = 0.002, SAME_TEXT = 0.8, DAY = 86_400_000
const sigmoid = (x: number) => 1 / (1 + Math.exp(-x))
export const textChance = (x: number, guess: number) => guess + (1 - guess) * sigmoid(x)

export interface Estimate { mu: number; variance: number; n: number; ielts: number }
const read = (m: Memory | undefined, now: number, prior: Estimate): Estimate => (m
  ? { mu: m[0] / 100 - 10, variance: Math.min(PRIOR, ((m[1] - 1) / 3) ** 2 + (DRIFT * Math.max(0, now - m[2])) / DAY), n: m[3], ielts: m[4] }
  : prior)
const write = (e: Estimate, now: number): Memory => [(Math.min(8, Math.max(-8, e.mu)) + 10) * 100, 1 + 3 * Math.sqrt(e.variance), now, e.n, e.ielts]
const key = (part: IeltsPart, type?: SkillType) => `#text:${part}${type ? `:${type}` : ''}`

export const ability = (history: History, part: IeltsPart, level?: LessonLevel, now = Date.now()): Estimate =>
  read(history[key(part)], now, { mu: level ? levelDifficulty(level) + 0.5 : 0, variance: PRIOR, n: 0, ielts: 0 })
export const typeGap = (history: History, part: IeltsPart, type: SkillType, now = Date.now()): Estimate =>
  read(history[key(part, type)], now, { mu: 0, variance: TYPE_PRIOR, n: 0, ielts: 0 })

/** Milliy sertifikat qismlari ham shu modelda: umumiy bilim bitta, har qismning o'z og'ishi bor (`l1` … `r5`). */
export type SkillType = TextType | `${'l' | 'r'}${number}`
/** `steep` — savol bilganni bilmagandan qanchalik keskin ajratishi (odatda 1). */
export interface TextAnswer { item: string; type: SkillType; ok: boolean; guess: number; difficulty: number; steep?: number }

/** Variantli savol (blok matni, imtihon matni) javobi. */
export const textAnswer = (q: { options: string[] }, ok: boolean, item: string, level: LessonLevel, stage?: string): TextAnswer =>
  ({ item, ok, type: q.options.includes('True') ? 'tf' : 'choice', guess: 1 / q.options.length, difficulty: levelDifficulty(level, stage) })

/** Shu javoblarning bitta noma'lum (bilim yoki tur og'ishi) uchun dalili: qiyalik va aniqlik. `x` — o'sha savoldagi ustunlik. */
function proof(answers: TextAnswer[], x: (a: TextAnswer) => number): [grad: number, info: number] {
  let grad = 0, info = 0
  for (const a of answers) {
    const k = a.steep ?? 1, s = sigmoid(k * x(a)), p = textChance(k * x(a), a.guess), slope = k * (1 - a.guess) * s * (1 - s), w = SAME_TEXT / (p * (1 - p))
    grad += w * slope * ((a.ok ? 1 : 0) - p)
    info += w * slope * slope
  }
  return [grad, info]
}

/** Matnning birinchi topshirilishi. Qayta topshirishda javoblar tanish bo'ladi — u hisobga olinmaydi. */
export function learnText(part: IeltsPart, answers: TextAnswer[], { level, ielts = false }: { level?: LessonLevel; ielts?: boolean }) {
  if (!answers.length) return
  const now = Date.now(), history = historyNow(), before = ability(history, part, level, now)
  const groups = [...new Set(answers.map(a => a.type))].map(type => { const was = typeGap(history, part, type, now); return { type, was, mu: was.mu, own: answers.filter(a => a.type === type) } })
  const hard = new Map(answers.map(a => [a, a.difficulty + harderBy(a.item)])), gapOf = (type: SkillType) => groups.find(g => g.type === type)!.mu
  // Eng ehtimolli bilim va og'ishlar birga topiladi (navbat bilan, yaqinlashguncha), shuning uchun savollar tartibi ta'sir qilmaydi.
  let mu = before.mu, info = 0
  for (let i = 0; i < 60; i++) {
    const [g, n] = proof(answers, a => mu + gapOf(a.type) - hard.get(a)!)
    mu += (g - (mu - before.mu) / before.variance) / (n + 1 / before.variance)
    info = n
    for (const e of groups) {
      const [eg, en] = proof(e.own, a => mu + e.mu - hard.get(a)!)
      e.mu += (eg - (e.mu - e.was.mu) / e.was.variance) / (en + 1 / e.was.variance)
    }
  }
  for (const a of answers) noteAnswer(a.item, a.ok, textChance((a.steep ?? 1) * (mu + gapOf(a.type) - a.difficulty), a.guess))
  saveMemory({
    [key(part)]: write({ mu, variance: 1 / (1 / before.variance + info), n: before.n + answers.length, ielts: before.ielts + (ielts ? answers.length : 0) }, now),
    ...Object.fromEntries(groups.map(e => {
      const [, en] = proof(e.own, a => mu + e.mu - hard.get(a)!)
      return [key(part, e.type), write({ mu: e.mu, variance: 1 / (1 / e.was.variance + en), n: e.was.n + e.own.length, ielts: 0 }, now)]
    })),
  })
}

/** Bilim → CEFR: 0 (A1) … 4 (C1). */
export const CEFR = ['A1', 'A2', 'B1', 'B2', 'C1'] as const
export const cefrOf = (mu: number) => CEFR[Math.min(4, Math.max(0, Math.floor((mu + 2.625) / 1.25)))]

export interface TypeRow { type: TextType; chance: number; gap: number; n: number; weak: boolean }
const GUESS: Record<TextType, number> = { tf: 1 / 3, choice: 1 / 4, match: 1 / 7, heading: 1 / 7, gap: 0.02 }

/** O'quvchi ishlagan savol turlari, eng zaifi birinchi. `chance` — o'rtacha IELTS testida to'g'ri javob ehtimoli. */
export function typeRows(history: History, part: IeltsPart, module: 'AC' | 'GT' = 'AC', now = Date.now()): TypeRow[] {
  const all = ability(history, part, undefined, now), d = IELTS[part === 'listening' ? 'listening' : module], mid = d.reduce((a, b) => a + b, 0) / d.length
  return TEXT_TYPES.flatMap((type): TypeRow[] => {
    const e = typeGap(history, part, type, now)
    return e.n ? [{ type, gap: e.mu, n: e.n, chance: textChance(all.mu + e.mu - mid, GUESS[type]), weak: e.n >= 8 && e.mu <= -0.2 }] : []
  }).sort((a, b) => a.gap - b.gap)
}

export interface BandForecast { low: number; high: number; band: number; reliable: boolean; answers: number }
/** Hozir topshirilsa qaysi band: 40 savolning taqsimoti, bilim bahosining noaniqligi bilan. */
export function bandForecast(history: History, part: IeltsPart, module: 'AC' | 'GT' = 'AC', level?: LessonLevel, now = Date.now()): BandForecast {
  const e = ability(history, part, level, now), sections = IELTS[part === 'listening' ? 'listening' : module], sd = Math.sqrt(e.variance)
  const d = Array<number>(41).fill(0)
  for (const [z, w] of [[-1.6, 0.1], [-0.8, 0.24], [0, 0.32], [0.8, 0.24], [1.6, 0.1]]) {
    const ps = Array.from({ length: 40 }, (_, i) => textChance(e.mu + z * sd - sections[Math.floor((i * sections.length) / 40)], i % 2 ? 0.27 : 0.02))
    scoreDistribution(ps).forEach((v, k) => { d[k] += w * v })
  }
  const at = (q: number) => { let sum = 0; return bandOf(part, module, Math.max(0, d.findIndex(v => (sum += v) >= q))) }
  // Bitta to'liq testning yarmidan kam IELTS javobi bo'lsa, band aytilmaydi.
  return { low: at(0.15), high: at(0.85), band: at(0.5), reliable: e.ielts >= 20, answers: e.ielts }
}
