// Milliy sertifikat (Multilevel) hisobi. Rasmiy qoida (BMBA, 2023-yil 16-mart va 2025–2026 mezonlari): har bo'lim 75 ballik,
// daraja to'rttasining o'rtachasidan — B1 38, B2 51, C1 65 balldan. Shuning uchun asosiy savol "nima zaif" emas, "qayerda eng
// kam vaqtda eng ko'p ball bor": har qism uchun shu hisoblanadi va kunlik reja shundan tuziladi.
import { isDue, type History, type Memory } from '@/lib/adaptive'
import { ability, textChance, typeGap, type Estimate, type SkillType, type TextType } from '@/lib/textSkill'
import type { Item, ObjectivePart, Variant } from '@/data/multilevel/types'
import type { LessonLevel } from '@/types'

export const SKILLS = ['listening', 'reading', 'writing', 'speaking'] as const
export type Skill = (typeof SKILLS)[number]
export type ObjectiveId = 'l1' | 'l2' | 'l3' | 'l4' | 'l5' | 'l6' | 'r1' | 'r2' | 'r3' | 'r4' | 'r5'
export type WritingId = 'w1' | 'w2' | 'w3'
export type SpeakingId = 's1' | 's2' | 's3' | 's4'
export type PartId = ObjectiveId | WritingId | SpeakingId
export type Target = 'B1' | 'B2' | 'C1'
export const TARGETS: Target[] = ['B1', 'B2', 'C1']
export const NEEDED: Record<Target, number> = { B1: 38, B2: 51, C1: 65 }

export interface PartDef {
  id: PartId; skill: Skill
  /** Savollar soni yoki eng yuqori ball. */
  max: number
  guess: number
  /** O'rtacha qiyinlik, lib/textSkill.ts shkalasida (B1 matni = 0, B2 = 1,25, C1 = 2,5). */
  b: number
  minutes: number
  /** Saytdagi Cambridge testlaridan shunga eng o'xshash savol turi. */
  like?: TextType
}
const obj = (id: ObjectiveId, max: number, guess: number, b: number, minutes: number, like?: TextType): PartDef => ({ id, skill: id[0] === 'l' ? 'listening' : 'reading', max, guess, b, minutes, like })
export const PARTS: PartDef[] = [
  obj('l1', 8, 1 / 3, 1.0, 6), obj('l2', 6, 0.02, 0.9, 8, 'gap'), obj('l3', 4, 1 / 6, 1.35, 7, 'match'), obj('l4', 5, 1 / 8, 1.35, 7, 'match'), obj('l5', 6, 1 / 3, 1.8, 9, 'choice'), obj('l6', 6, 0.02, 1.8, 8, 'gap'),
  obj('r1', 6, 0.04, 0.85, 7), obj('r2', 8, 0.1, 1.0, 10, 'match'), obj('r3', 6, 1 / 8, 1.45, 12, 'heading'), obj('r4', 9, 0.29, 1.7, 15, 'tf'), obj('r5', 6, 0.1, 1.85, 14, 'gap'),
  { id: 'w1', skill: 'writing', max: 5, guess: 0, b: 0, minutes: 10 }, { id: 'w2', skill: 'writing', max: 5, guess: 0, b: 1.25, minutes: 20 }, { id: 'w3', skill: 'writing', max: 6, guess: 0, b: 2.5, minutes: 35 },
  { id: 's1', skill: 'speaking', max: 5, guess: 0, b: -1.25, minutes: 4 }, { id: 's2', skill: 'speaking', max: 5, guess: 0, b: 0, minutes: 4 }, { id: 's3', skill: 'speaking', max: 5, guess: 0, b: 1.25, minutes: 6 }, { id: 's4', skill: 'speaking', max: 6, guess: 0, b: 2.5, minutes: 6 },
]
export const partDef = (id: PartId) => PARTS.find(p => p.id === id)!
export const isPart = (id: string | undefined): id is PartId => PARTS.some(p => p.id === id)
export const isObjective = (id: PartId): id is ObjectiveId => id[0] === 'l' || id[0] === 'r'
/** Savollar keskinligi: rasmiy "taxminiy to'g'ri javoblar" jadvaliga (10 / 18 / 28 dan 35) moslangan. */
export const STEEP = 1.35

const clamp = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x))
function along(points: [number, number][], x: number): number {
  const i = clamp(points.findIndex(([a]) => a >= x), 1, points.length - 1) || points.length - 1
  const [[x0, y0], [x1, y1]] = x > points[points.length - 1][0] ? points.slice(-2) : [points[i - 1], points[i]]
  return y0 + ((x - x0) / (x1 - x0)) * (y1 - y0)
}

// ── Xom natija → 75 ball ─────────────────────────────────────────────────────

/** Listening va Reading: rasmiy hisob Rasch modeli bilan, bu — agentlik bergan taxminiy moslik (10 → 38, 18 → 51, 28 → 65). */
export const objectiveScore = (right: number) => clamp(along([[0, 0], [10, 38], [17.5, 50.5], [27.5, 64.5], [35, 75]], right), 0, 75)
/** Writing: ekspert balli (16 dan) → 75. Rasmiy jadval, har 0,5 ball. */
const WRITING = [0, 10, 14, 17, 21, 25, 28, 31, 33, 35, 37, 38, 40, 41, 43, 45, 47, 48, 50, 51, 53, 55, 57, 59, 61, 62, 63, 64, 65, 67, 69, 72, 75]
export const writingScore = (raw: number) => along(WRITING.map((y, i): [number, number] => [i / 2, y]), clamp(raw, 0, 16))
/** Speaking: rasmiy jadval ochiq topilmadi — daraja chegaralariga tayanib taxminan. */
export const speakingScore = (raw: number) => clamp(along([[0, 0], [9.6, 38], [15, 51], [18.8, 65], [21, 75]], raw), 0, 75)
export const levelOf = (score: number): Target | null => (score >= 65 ? 'C1' : score >= 51 ? 'B2' : score >= 38 ? 'B1' : null)

// ── Yozma va og'zaki: baho ↔ bilim ───────────────────────────────────────────

/** Mezondagi har ball qaysi bilimga to'g'ri keladi (masalan, 2-xatda 3 ball — quyi B2, 5 ball — C1). */
const MARKS: Record<WritingId | SpeakingId, number[]> = {
  w1: [-3, -2, -0.75, 0, 0.75, 1.75], w2: [-2, -0.75, 0.5, 1.25, 2, 3], w3: [-2, -0.75, 0.5, 1.25, 2, 3, 4.25],
  s1: [-3, -2.2, -1.5, -0.75, 0, 0.75], s2: [-3, -2, -0.75, 0, 0.75, 1.75], s3: [-2, -0.75, 0.5, 1.25, 2, 3], s4: [-2, -0.75, 0.5, 1.25, 2, 3, 4.25],
}
const expectedMark = (id: WritingId | SpeakingId, theta: number) => clamp(along(MARKS[id].map((t, i): [number, number] => [t, i]), theta), 0, MARKS[id].length - 1)
const abilityOfMark = (id: WritingId | SpeakingId, mark: number) => along(MARKS[id].map((t, i): [number, number] => [i, t]), clamp(mark, 0, MARKS[id].length - 1))

const NOISE = 0.35, GAP_PRIOR = 0.15, DAY = 86_400_000
const state = (id: string) => `#ml:${id}`
const unpack = (m: Memory | undefined, now: number, prior: Estimate): Estimate => (m ? { mu: m[0] / 100 - 10, variance: Math.min(prior.variance, ((m[1] - 1) / 3) ** 2 + (0.002 * Math.max(0, now - m[2])) / DAY), n: m[3], ielts: 0 } : prior)
const pack = (e: Estimate, now: number): Memory => [(clamp(e.mu, -8, 8) + 10) * 100, 1 + 3 * Math.sqrt(e.variance), now, e.n, 0]

/** Hali baholangan ish bo'lmasa — tinglash va o'qishdagi bilimdan biroz past (yozish va gapirish odatda ortda qoladi). */
function productive(history: History, skill: 'writing' | 'speaking', level: LessonLevel | undefined, now: number): Estimate {
  const l = ability(history, 'listening', level, now), r = ability(history, 'reading', level, now)
  return unpack(history[state(skill)], now, { mu: (l.mu + r.mu) / 2 - 0.35, variance: 0.9 + (l.variance + r.variance) / 4, n: 0, ielts: 0 })
}
const partGap = (history: History, id: PartId, now: number) => unpack(history[state(id)], now, { mu: 0, variance: GAP_PRIOR, n: 0, ielts: 0 })

/** AI yoki o'qituvchi bahosi: umumiy ko'nikma ham, shu topshiriqdagi og'ish ham yangilanadi. */
export function markRows(history: History, id: WritingId | SpeakingId, mark: number, level?: LessonLevel, now = Date.now()): Record<string, Memory> {
  const skill = partDef(id).skill as 'writing' | 'speaking', all = productive(history, skill, level, now), own = partGap(history, id, now)
  // Eng past va eng yuqori ball — "shundan past / yuqori" degani, aniqligi kamroq.
  const edge = mark <= 0 || mark >= partDef(id).max, noise = NOISE * (edge ? 2 : 1), total = all.variance + own.variance + noise
  const miss = abilityOfMark(id, mark) - (all.mu + own.mu)
  return {
    [state(skill)]: pack({ ...all, mu: all.mu + (all.variance / total) * miss, variance: all.variance * (1 - all.variance / total), n: all.n + 1 }, now),
    [state(id)]: pack({ ...own, mu: own.mu + (own.variance / total) * miss, variance: own.variance * (1 - own.variance / total), n: own.n + 1 }, now),
  }
}

// ── Prognoz ──────────────────────────────────────────────────────────────────

export interface PartState extends PartDef {
  /** Hozirgi bilim (umumiy + shu qismdagi og'ish) va shu qismda nechta javob bor. */
  theta: number; n: number
  /** Kutilgan natija (`max` dan). */
  expected: number
  /** Maqsad darajasiga yetkazilsa, umumiy (o'rtacha) ballga qo'shiladigani. */
  gain: number
  /** Bir soatlik mashqning taxminiy foydasi: ballga nisbatan vaqt. */
  value: number
}
export interface SkillState { skill: Skill; score: number; sd: number; n: number }
export interface Certificate {
  skills: SkillState[]; parts: PartState[]
  total: number; sd: number
  /** Kamida shu darajani olish ehtimoli. */
  chance: Record<Target, number>
  /** Yetarli dalil bormi: har bo'limda hech bo'lmasa bir nechta javob. */
  known: number
}

/** Bo'limlar bo'yicha bilim noaniqligining bog'liqligi. */
const LINK = 0.3
const NODES: [number, number][] = [[-1.6, 0.1], [-0.8, 0.24], [0, 0.32], [0.8, 0.24], [1.6, 0.1]]
const cdf = (z: number) => { const t = 1 / (1 + 0.2316419 * Math.abs(z)), p = 0.3989423 * Math.exp((-z * z) / 2) * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))); return z > 0 ? 1 - p : p }
const partChance = (p: PartDef, theta: number) => textChance(STEEP * (theta - p.b), p.guess)
/** Daraja chegarasidan yarim pog'ona ichkarida: tasodifga zaxira. */
export const TARGET_THETA: Record<Target, number> = { B1: 0.4, B2: 1.65, C1: 2.9 }

function skillScore(skill: Skill, parts: PartDef[], theta: (id: PartId) => number): [score: number, noise: number] {
  if (skill === 'writing' || skill === 'speaking') {
    const raw = parts.reduce((n, p) => n + expectedMark(p.id as WritingId | SpeakingId, theta(p.id)), 0)
    return skill === 'writing' ? [writingScore(raw), 3] : [speakingScore(raw), 3.5]
  }
  let right = 0, spread = 0
  for (const p of parts) { const c = partChance(p, theta(p.id)); right += p.max * c; spread += p.max * c * (1 - c) }
  return [objectiveScore(right), 1.45 * Math.sqrt(spread)]
}

export function certificate(history: History, target: Target, level?: LessonLevel, now = Date.now()): Certificate {
  const theta = {} as Record<PartId, number>, count = {} as Record<PartId, number>, skills: SkillState[] = [], doubts: number[] = []
  for (const skill of SKILLS) {
    const own = PARTS.filter(p => p.skill === skill)
    const all = skill === 'listening' || skill === 'reading' ? ability(history, skill, level, now) : productive(history, skill, level, now)
    for (const p of own) {
      const g = skill === 'listening' || skill === 'reading' ? typeGap(history, skill, p.id as SkillType, now) : partGap(history, p.id, now)
      theta[p.id] = all.mu + g.mu
      count[p.id] = g.n
    }
    // Bilim bahosining noaniqligi va savollar tasodifi birga.
    let mean = 0, square = 0, chance = 0
    for (const [z, w] of NODES) {
      const [s, noise] = skillScore(skill, own, id => theta[id] + z * Math.sqrt(all.variance))
      mean += w * s
      square += w * s * s
      chance += w * noise * noise
    }
    const doubt = Math.max(0, square - mean * mean)
    doubts.push(Math.sqrt(doubt))
    skills.push({ skill, score: mean, sd: Math.sqrt(Math.max(1, doubt + chance)), n: all.n })
  }
  const total = skills.reduce((n, s) => n + s.score, 0) / 4
  // Bo'limlar bir-biriga bog'liq: bittasida kuchli bo'lgan odatda hammasida kuchli, shuning uchun noaniqliklar qisman qo'shiladi.
  const together = doubts.reduce((a, b) => a + b, 0) ** 2 - doubts.reduce((a, b) => a + b * b, 0)
  const sd = Math.sqrt((skills.reduce((n, s) => n + s.sd ** 2, 0) + LINK * together) / 16)
  const parts = PARTS.map((p): PartState => {
    const own = PARTS.filter(x => x.skill === p.skill), goal = Math.max(theta[p.id], TARGET_THETA[target])
    const [before] = skillScore(p.skill, own, id => theta[id]), [after] = skillScore(p.skill, own, id => (id === p.id ? goal : theta[id]))
    const gain = Math.max(0, (after - before) / 4), distance = goal - theta[p.id]
    // Bir daqiqaning foydasi: maqsadgacha bo'lgan masofaning har bo'lagi qancha ball berishi va yuqori darajada o'sish sekinlashi.
    // Uzun ish (insho) ko'proq o'rgatadi, lekin vaqtiga to'liq mutanosib emas. Hali sinalmagan qism biroz oldinga chiqadi.
    const [step] = skillScore(p.skill, own, id => (id === p.id ? theta[id] + Math.min(0.5, distance) : theta[id]))
    const slope = distance > 0.02 ? (0.7 * (step - before)) / 4 / Math.min(0.5, distance) + (0.3 * gain) / distance : 0
    const value = slope * Math.max(0.15, 1 - Math.max(0, theta[p.id]) / 3) * Math.pow(p.minutes, -0.25) * (count[p.id] ? 1 : 1.3)
    return { ...p, theta: theta[p.id], n: count[p.id], expected: isObjective(p.id) ? p.max * partChance(p, theta[p.id]) : expectedMark(p.id as WritingId | SpeakingId, theta[p.id]), gain, value }
  })
  const chance = Object.fromEntries(TARGETS.map(t => [t, clamp(1 - cdf((NEEDED[t] - total) / sd), 0.01, 0.99)])) as Record<Target, number>
  return { skills, parts, total, sd, chance, known: skills.filter(s => s.n >= 5 || (s.n > 0 && (s.skill === 'writing' || s.skill === 'speaking'))).length }
}

// ── Kunlik reja ──────────────────────────────────────────────────────────────

export type Task =
  | { kind: 'part'; id: PartId; variant: string; minutes: number; gain: number }
  | { kind: 'more'; id: ObjectiveId; like: TextType; minutes: number; gain: number }
  | { kind: 'mistakes'; count: number; group: MistakeGroup; minutes: number }
  | { kind: 'words'; count: number; minutes: number }

/** Vaqt ichida eng ko'p ball: qiymati eng yuqori ishlar olinadi, bir ko'nikma ketma-ket chiqmasligi uchun navbati pasayadi. */
export function dailyPlan({ cert, done, mistakes, words, minutes, variant = 'v1' }: {
  cert: Certificate; done: (step: string) => boolean; mistakes: MistakeGroup[]; words: number; minutes: number; variant?: string
}): Task[] {
  const tasks: Task[] = []
  let left = minutes
  // Eski xatolar birinchi: bitta qism (matni yoki audiosi bir) bo'yicha.
  if (mistakes.length) { const m = Math.min(8, 2 + mistakes[0].ns.length); tasks.push({ kind: 'mistakes', count: mistakes[0].ns.length, group: mistakes[0], minutes: m }); left -= m }
  if (words >= 10 && left > 10) { tasks.push({ kind: 'words', count: words, minutes: 5 }); left -= 5 }
  const pool = cert.parts.flatMap((p): { task: Task; value: number; skill: Skill }[] => {
    if (p.gain < 0.05) return []
    if (!done(`ml:${variant}-${p.id}`)) return [{ task: { kind: 'part', id: p.id, variant, minutes: p.minutes, gain: p.gain }, value: p.value, skill: p.skill }]
    // Yozish va gapirishda topshiriqni qayta bajarish ham foydali; test qismida esa javob tanish — o'xshash savollar beriladi.
    if (!isObjective(p.id)) return [{ task: { kind: 'part', id: p.id, variant, minutes: p.minutes, gain: p.gain }, value: p.value * 0.6, skill: p.skill }]
    return p.like ? [{ task: { kind: 'more', id: p.id, like: p.like, minutes: 15, gain: p.gain }, value: p.value * 0.8, skill: p.skill }] : []
  })
  while (pool.length && tasks.length < (minutes >= 45 ? 7 : 5)) {
    pool.sort((a, b) => b.value - a.value)
    const i = pool.findIndex(x => x.task.minutes <= left || !tasks.some(t => t.kind === 'part' || t.kind === 'more'))
    if (i < 0) break
    const [best] = pool.splice(i, 1)
    tasks.push(best.task)
    left -= best.task.minutes
    for (const x of pool) if (x.skill === best.skill) x.value *= 0.7
  }
  return tasks
}

// ── Variant, tekshirish ──────────────────────────────────────────────────────

const seeded = (seed: string) => { let h = 2166136261; for (const c of seed) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296 } }
function mix<T>(xs: readonly T[], seed: string): T[] {
  const a = [...xs], r = seeded(seed)
  r()
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1));[a[i], a[j]] = [a[j], a[i]] }
  return a
}
export type ReadyItem = Item & { a: string[] }
export type ReadyPart = Omit<ObjectivePart, 'items'> & { items: ReadyItem[] }
/** Manbada to'g'ri javob birinchi turadi; ekranga har variantda bir xil, lekin aralashgan tartibda chiqadi. */
export function readyPart(v: Variant, id: ObjectiveId): ReadyPart {
  const part = v[id], seed = `${v.id}-${id}`
  const bank = part.bank && !part.map ? mix(part.bank, seed) : part.bank, letter = (k: string) => part.bank![bank!.findIndex(b => b.k === k)].k
  return {
    ...part,
    bank: bank?.map((b, i) => ({ k: part.bank![i].k, t: b.t })),
    items: part.items.map(i => (i.o ? { ...i, o: mix(i.o, `${seed}-${i.n}`), a: [i.o[0]] } : { ...i, a: part.bank && !part.map ? i.a!.map(letter) : i.a! })),
  }
}

const tidy = (s: string) => s.trim().toLowerCase().replace(/[’`]/g, "'").replace(/[.,!?;:]+$/, '').replace(/^(a|an|the)\s+/, '').replace(/\s+/g, ' ')
/** Bitta harf farqi. Rasmiy testda bu ham xato, lekin sababi imlo ekanini bilish foydali. */
export function nearMiss(given: string, answers: string[]): boolean {
  const g = tidy(given)
  return g.length >= 3 && answers.some(x => {
    const a = tidy(x)
    if (a.length < 4 || Math.abs(a.length - g.length) > 1) return false
    let i = 0
    while (i < Math.min(a.length, g.length) && a[i] === g[i]) i++
    return a.slice(i + 1) === g.slice(i + 1) || a.slice(i + 1) === g.slice(i) || a.slice(i) === g.slice(i + 1) || (a[i] === g[i + 1] && a[i + 1] === g[i] && a.slice(i + 2) === g.slice(i + 2))
  })
}
export const isRight = (item: ReadyItem, given: string | undefined) => !!given && item.a.some(a => tidy(a) === tidy(given))

export const itemGuess = (part: ReadyPart, item: ReadyItem) => (item.o ? 1 / item.o.length : part.bank ? 1 / part.bank.length : /^[TFN]$/.test(item.a[0]) ? 1 / 3 : 0.03)
export const mlItem = (variant: string, id: ObjectiveId, n: number) => `#rl:ml-${variant}-${id}-${n}`
/** Xato qilingan savollar tarixi (takrorlash uchun). */
export const mistakeKey = (variant: string, id: ObjectiveId, n: number) => `#mlx:${variant}:${id}:${n}`
export interface MistakeGroup { variant: string; id: ObjectiveId; ns: number[] }
/** Takrorlash vaqti kelgan xatolar, qism bo'yicha (matn yoki audio bir marta ochiladi). */
export function dueMistakes(history: History, now = Date.now()): MistakeGroup[] {
  const groups = new Map<string, MistakeGroup>()
  for (const [k, m] of Object.entries(history)) {
    if (!k.startsWith('#mlx:') || m[4] === 0 || m[0] > 21 || !isDue(m, now)) continue
    const [, variant, id, n] = k.split(':'), g = groups.get(variant + id) ?? { variant, id: id as ObjectiveId, ns: [] }
    g.ns.push(Number(n))
    groups.set(variant + id, g)
  }
  return [...groups.values()].map(g => ({ ...g, ns: g.ns.sort((a, b) => a - b) })).sort((a, b) => b.ns.length - a.ns.length)
}

/** Daraja chegarasida shu qismdan kutiladigan natija: "B2 uchun shuncha kerak". */
const BORDER: Record<Target, number> = { B1: -0.125, B2: 1.125, C1: 2.375 }
export function partGoal(id: PartId, target: Target): number {
  const p = partDef(id)
  return isObjective(id) ? Math.min(p.max, Math.ceil(p.max * partChance(p, BORDER[target]) - 0.15)) : Math.round(expectedMark(id as WritingId | SpeakingId, BORDER[target] + 0.1) * 2) / 2
}
