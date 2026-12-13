// =============================================================================
// DTM Tarix — maktab darsliklari asosidagi darslar (5–11-sinf).
// Ma'lumot: src/data/dtm/school/grade<N>.json — generator scripts/history/make_school.py.
// Matn va savollar LingRow uchun o'z so'zlarimiz bilan yozilgan; faktlar darslikdan.
// =============================================================================
import grade5 from './school/grade5.json'

export interface SchoolQuestion {
  kind: 'tf' | 'mcq'
  prompt: string
  /** tf: "To'g'ri" | "Noto'g'ri" | "Berilmagan"; mcq: to'g'ri variant indeksi. */
  answer: string | number
  options?: string[]
  explain: string
}

export interface SchoolTopic {
  id: string
  n: number
  title: string
  /** Abzaslar; "## " bilan boshlangani — kichik sarlavha. */
  text: string[]
  terms: [string, string][]
  dates: [string, string][]
  people: [string, string][]
  questions: SchoolQuestion[]
}

export interface SchoolChapter { title: string; topics: SchoolTopic[] }
export interface SchoolGrade { grade: number; subject: string; source: string; chapters: SchoolChapter[] }

export const TF_OPTIONS = ["To'g'ri", "Noto'g'ri", 'Berilmagan'] as const
export const PASS_SHARE = 0.75

export const SCHOOL_GRADES: Record<number, SchoolGrade> = {
  5: grade5 as unknown as SchoolGrade,
}

/** Sahifadagi sinf kartalari: 5–11, kontent bori ochiq. */
export const ALL_GRADES = [5, 6, 7, 8, 9, 10, 11] as const

export const gradeTopics = (g: SchoolGrade) => g.chapters.flatMap(c => c.topics)

export function findTopic(grade: number, n: number) {
  const g = SCHOOL_GRADES[grade]
  if (!g) return null
  const all = gradeTopics(g)
  const i = all.findIndex(t => t.n === n)
  if (i < 0) return null
  const chapter = g.chapters.find(c => c.topics.some(t => t.n === n))!
  return { grade: g, chapter, topic: all[i], prev: all[i - 1] ?? null, next: all[i + 1] ?? null }
}

export const isCorrect = (q: SchoolQuestion, value: string | number | undefined) =>
  value !== undefined && value === q.answer
