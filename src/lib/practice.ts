// Aqlli mashq — ilovadagi smartPractice (lib/data/skill_model.dart) bilan bir xil: 10 ta savol, yarmigacha vaqti kelgan
// eski xatolar, qolgani bilish ehtimoli past mavzulardan; bitta mavzu ketma-ket kelmaydi.
import { exerciseKey, isDue, recall, type History, type Memory } from '@/lib/adaptive'
import { harderBy } from '@/lib/calibration'
import { answerChance, guessOf, skillKey, skillNow } from '@/lib/skills'
import type { Exercise, LessonData } from '@/lib/path/exercise'
import { shuffle } from '@/lib/shuffle'

export interface PracticeItem { lesson: string; title: string; exercise: Exercise; repeat: boolean }
export const PRACTICE_SIZE = 10

/** Hali tuzatilmagan xato: uch haftalik barqarorlikka yetsa, tuzatilgan hisoblanadi. */
export const openSlip = (m: Memory) => m[4] > 0 && m[0] <= 21
export const dueSlips = (history: History, now = Date.now()) =>
  Object.entries(history).filter(([k, m]) => k.startsWith('#ex:') && openSlip(m) && isDue(m, now)).length

/** Mavzu ichidan savol: to'g'ri javob ehtimoli 75% dan past mavzuda osonroq savol, yuqorisida qiyinrog'i tez-tez chiqadi.
 *  Qiyinligi hali o'lchanmagan savollar orasida tanlov teng. */
function pickFitting(pool: Exercise[], lesson: string, history: History, now: number): Exercise {
  const m = history[skillKey(lesson)]
  const weights = pool.map(e => Math.exp(3 * (answerChance(m, guessOf(e), 0, now) - 0.75) * harderBy(exerciseKey(lesson, e.q))))
  let r = Math.random() * weights.reduce((a, b) => a + b, 0)
  return pool.find((_, i) => (r -= weights[i]) < 0) ?? pool[pool.length - 1]
}

export function buildPractice({ lessons, history, starters, focus, now = Date.now(), count = PRACTICE_SIZE }: {
  lessons: Record<string, LessonData>; history: History
  /** Hali hech narsa ishlamagan o'quvchi uchun darslar. */
  starters: string[]
  /** Faqat shu mavzulardan. */
  focus?: string[]
  now?: number; count?: number
}): PracticeItem[] {
  const out: PracticeItem[] = [], used = new Set<string>()
  const allowed = (id: string) => !!lessons[id] && (!focus?.length || focus.includes(id))
  const slip = (key: string) => (history[key] && openSlip(history[key]) ? history[key] : undefined)
  const add = (lesson: string, exercise: Exercise, repeat: boolean) => {
    used.add(exerciseKey(lesson, exercise.q))
    out.push({ lesson, title: lessons[lesson].title, exercise, repeat })
  }

  const due = Object.keys(lessons).filter(allowed).flatMap(id => lessons[id].exercises.flatMap(e => {
    const m = slip(exerciseKey(id, e.q))
    return m && isDue(m, now) ? [{ id, e, left: recall(m, now) }] : []
  })).sort((a, b) => a.left - b.left)
  for (const { id, e } of due.slice(0, Math.floor(count / 2))) add(id, e, true)

  const need = new Map<string, number>()
  for (const id of Object.keys(lessons)) {
    const m = history[skillKey(id)]
    if (m && allowed(id)) need.set(id, 1 - skillNow(m, now))
  }
  for (const id of focus?.length ? focus : starters) {
    if (!focus?.length && need.size >= 3) break
    if (allowed(id) && !need.has(id)) need.set(id, 0.65)
  }
  while (out.length < count && need.size) {
    const id = [...need].reduce((a, b) => (b[1] > a[1] ? b : a))[0]
    const free = lessons[id].exercises.filter(e => { const k = exerciseKey(id, e.q); return !used.has(k) && !slip(k) })
    // Avval ko'rilmagan savollar, keyin — ko'rilganlari.
    const fresh = free.filter(e => !history[exerciseKey(id, e.q)]), pool = fresh.length ? fresh : free
    if (!pool.length) { need.delete(id); continue }
    add(id, pickFitting(pool, id, history, now), false)
    need.set(id, need.get(id)! * 0.62)
  }
  // Tanlangan mavzuda yangi savol qolmagan bo'lsa, vaqti hali kelmagan eski xatolar ham bo'laveradi.
  for (const id of focus ?? []) for (const e of lessons[id]?.exercises ?? []) if (out.length < count && !used.has(exerciseKey(id, e.q))) add(id, e, true)

  const mixed = shuffle(out)
  for (let i = 1; i < mixed.length - 1; i++) {
    if (mixed[i].lesson !== mixed[i - 1].lesson) continue
    const j = mixed.findIndex((x, k) => k > i && x.lesson !== mixed[i].lesson)
    if (j > 0) mixed.splice(i, 0, mixed.splice(j, 1)[0])
  }
  return mixed
}
