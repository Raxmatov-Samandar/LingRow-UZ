// Blok darslari va mashqlarining tuzilishi (src/data/path/lessons/*.json) hamda javobni tekshirish.
import type { LessonLevel } from '@/types'

export type Exercise =
  | { type: 'choice'; q: string; options: string[]; answer: number; explain: string }
  | { type: 'input'; q: string; answers: string[]; explain: string }

export interface LessonData {
  title: string
  intro: string
  sections: { heading: string; text: string; table: string[][]; examples: [string, string][] }[]
  mistakes: [wrong: string, right: string, why: string][]
  exercises: Exercise[]
  words: [en: string, ipa: string, uz: string, ru: string][]
}

const FILES = import.meta.glob<{ default: Record<string, LessonData> }>('/src/data/path/lessons/*.json')
/** `extra` — alohida sahifasi yo'q mavzular (artikllar, predloglar …): faqat Aqlli mashqda. */
export const loadLessons = async (file: LessonLevel | 'extra') => (await FILES[`/src/data/path/lessons/${file}.json`]()).default

/** Ilovadagi tekshiruv bilan bir xil: katta-kichik harf, bo'shliq, apostrof turi va oxirgi nuqta farq qilmaydi. */
const norm = (s: string) => s.trim().toLowerCase().replace(/[‘’`]/g, "'").replace(/\s+/g, ' ').replace(/[.!?]$/, '')
export const isRight = (e: Exercise, given = '') =>
  e.type === 'choice' ? given === e.options[e.answer] : e.answers.some(a => norm(a) === norm(given))
export const answerOf = (e: Exercise) => (e.type === 'choice' ? e.options[e.answer] : e.answers[0])
