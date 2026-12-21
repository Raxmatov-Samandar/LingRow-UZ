// =============================================================================
// DTM Tarix — maktab darsliklari asosidagi darslar (5–11-sinf, 12 kitob).
// Ma'lumot: src/data/dtm/school/<kitob>.json — generator scripts/history/make_school.py.
// Matn va savollar LingRow uchun o'z so'zlarimiz bilan yozilgan; faktlar darslikdan.
// =============================================================================
import book5 from './school/5.json'
import book6 from './school/6.json'
import book7uzb from './school/7-uzb.json'
import book7jahon from './school/7-jahon.json'
import book8uzb from './school/8-uzb.json'
import book8uzb2019 from './school/8-uzb-2019.json'
import book8jahon from './school/8-jahon.json'
import book9uzb from './school/9-uzb.json'
import book9uzb2024 from './school/9-uzb-2024.json'
import book9jahon from './school/9-jahon.json'
import book9jahon19 from './school/9-jahon-2019.json'
import book10uzb from './school/10-uzb.json'
import book10jahon from './school/10-jahon.json'
import book10uzb2017 from './school/10-uzb-2017.json'
import book10jahon2017 from './school/10-jahon-2017.json'
import book11uzb from './school/11-uzb.json'
import book11jahon from './school/11-jahon.json'
import book11uzb2018 from './school/11-uzb-2018.json'
import book11jahon2018 from './school/11-jahon-2018.json'
import book6b2017 from './school/6-2017.json'
import book7uzb2017 from './school/7-uzb-2017.json'
import book7jahon2017 from './school/7-jahon-2017.json'
import book8jahon2019 from './school/8-jahon-2019.json'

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
  /** Ikki paragrafni qamragan dars uchun raqam o'rniga, masalan "19–20". */
  label?: string
  /** Darslikdagi betlar, masalan "87–89". */
  pages?: string
  /** Abzaslar; "## " bilan boshlangani — kichik sarlavha. */
  text: string[]
  terms: [string, string][]
  dates: [string, string][]
  people: [string, string][]
  questions: SchoolQuestion[]
}

export interface SchoolChapter { title: string; topics: SchoolTopic[] }
export interface SchoolBookData { book: string; grade: number; subject: string; source: string; chapters: SchoolChapter[] }

/** Katalogdagi kitob: kontenti bo'lmasa ham ro'yxatda "tez orada" bilan ko'rinadi. */
export interface SchoolBook {
  id: string
  grade: number
  subject: string
  /** Darslikdagi mavzular soni (reja). */
  planned: number
  data?: SchoolBookData
}

export const TF_OPTIONS = ["To'g'ri", "Noto'g'ri", 'Berilmagan'] as const
export const PASS_SHARE = 0.75
export const passedOf = (r?: { correct: number; total: number }) => !!r && r.correct >= Math.ceil(PASS_SHARE * r.total)

const DATA: Record<string, SchoolBookData> = {
  '5': book5 as unknown as SchoolBookData,
  '6': book6 as unknown as SchoolBookData,
  '7-uzb': book7uzb as unknown as SchoolBookData,
  '7-jahon': book7jahon as unknown as SchoolBookData,
  '8-uzb': book8uzb as unknown as SchoolBookData,
  '8-uzb-2019': book8uzb2019 as unknown as SchoolBookData,
  '8-jahon': book8jahon as unknown as SchoolBookData,
  '9-uzb': book9uzb as unknown as SchoolBookData,
  '9-uzb-2024': book9uzb2024 as unknown as SchoolBookData,
  '9-jahon': book9jahon as unknown as SchoolBookData,
  '9-jahon-2019': book9jahon19 as unknown as SchoolBookData,
  '10-uzb': book10uzb as unknown as SchoolBookData,
  '10-jahon': book10jahon as unknown as SchoolBookData,
  '10-uzb-2017': book10uzb2017 as unknown as SchoolBookData,
  '10-jahon-2017': book10jahon2017 as unknown as SchoolBookData,
  '11-uzb': book11uzb as unknown as SchoolBookData,
  '11-jahon': book11jahon as unknown as SchoolBookData,
  '11-uzb-2018': book11uzb2018 as unknown as SchoolBookData,
  '11-jahon-2018': book11jahon2018 as unknown as SchoolBookData,
  '6-2017': book6b2017 as unknown as SchoolBookData,
  '7-uzb-2017': book7uzb2017 as unknown as SchoolBookData,
  '7-jahon-2017': book7jahon2017 as unknown as SchoolBookData,
  '8-jahon-2019': book8jahon2019 as unknown as SchoolBookData,
}

const CATALOG: Omit<SchoolBook, 'data'>[] = [
  { id: '5', grade: 5, subject: 'Tarixdan hikoyalar', planned: 52 },
  { id: '6', grade: 6, subject: 'Qadimgi dunyo tarixi', planned: 43 },
  { id: '6-2017', grade: 6, subject: 'Qadimgi dunyo tarixi (2017 nashri)', planned: 44 },
  { id: '7-uzb', grade: 7, subject: "O'zbekiston tarixi", planned: 30 },
  { id: '7-jahon', grade: 7, subject: 'Jahon tarixi', planned: 22 },
  { id: '7-uzb-2017', grade: 7, subject: "O'zbekiston tarixi (2017 nashri)", planned: 42 },
  { id: '7-jahon-2017', grade: 7, subject: 'Jahon tarixi (2017 nashri)', planned: 44 },
  { id: '8-uzb', grade: 8, subject: "O'zbekiston tarixi", planned: 26 },
  { id: '8-jahon', grade: 8, subject: 'Jahon tarixi', planned: 25 },
  { id: '8-uzb-2019', grade: 8, subject: "O'zbekiston tarixi (2019 nashri)", planned: 40 },
  { id: '8-jahon-2019', grade: 8, subject: 'Jahon tarixi (2019 nashri)', planned: 32 },
  { id: '9-uzb-2024', grade: 9, subject: "O'zbekiston tarixi", planned: 35 },
  { id: '9-jahon', grade: 9, subject: 'Jahon tarixi', planned: 31 },
  { id: '9-uzb', grade: 9, subject: "O'zbekiston tarixi (2019 nashri)", planned: 39 },
  { id: '9-jahon-2019', grade: 9, subject: 'Jahon tarixi (2019 nashri)', planned: 41 },
  { id: '10-uzb', grade: 10, subject: "O'zbekiston tarixi", planned: 32 },
  { id: '10-jahon', grade: 10, subject: 'Jahon tarixi', planned: 31 },
  { id: '10-uzb-2017', grade: 10, subject: "O'zbekiston tarixi (2017 nashri)", planned: 28 },
  { id: '10-jahon-2017', grade: 10, subject: 'Jahon tarixi (2017 nashri)', planned: 29 },
  { id: '11-uzb', grade: 11, subject: "O'zbekiston tarixi", planned: 22 },
  { id: '11-jahon', grade: 11, subject: 'Jahon tarixi', planned: 29 },
  { id: '11-uzb-2018', grade: 11, subject: "O'zbekiston tarixi (2018 nashri)", planned: 22 },
  { id: '11-jahon-2018', grade: 11, subject: 'Jahon tarixi (2018 nashri)', planned: 29 },
]

export const SCHOOL_BOOKS: SchoolBook[] = CATALOG.map(b => ({ ...b, data: DATA[b.id] }))
export const READY_BOOKS = SCHOOL_BOOKS.filter(b => b.data)

export const bookById = (id: string | undefined) => SCHOOL_BOOKS.find(b => b.id === id)
export const bookTopics = (d: SchoolBookData) => d.chapters.flatMap(c => c.topics)

export function findTopic(bookId: string | undefined, n: number) {
  const book = bookById(bookId)
  const d = book?.data
  if (!book || !d) return null
  const all = bookTopics(d)
  const i = all.findIndex(t => t.n === n)
  if (i < 0) return null
  const chapter = d.chapters.find(c => c.topics.some(t => t.n === n))!
  return { book, data: d, chapter, topic: all[i], prev: all[i - 1] ?? null, next: all[i + 1] ?? null }
}

/** Mavzu raqami ko'rinishi: qo'sh paragraf bo'lsa "19–20". */
export const topicNo = (t: Pick<SchoolTopic, 'n' | 'label'>) => t.label ?? String(t.n)

export const isCorrect = (q: SchoolQuestion, value: string | number | undefined) =>
  value !== undefined && value === q.answer
