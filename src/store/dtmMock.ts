import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { DtmSubject } from '@/data/dtm/bank'
import { MOCK_MINUTES, buildMock, mockParts, sumParts, type MockItem, type MockMode, type MockPart } from '@/data/dtm/mock'
import { itemKey, remember } from '@/lib/adaptive'

export interface MockExam {
  mode: MockMode
  items: MockItem[]
  answers: (number | null)[]
  at: number
  startedAt: number
  endsAt: number
  finishedAt?: number
}

export interface MockResult {
  mode: MockMode
  finishedAt: number
  minutes: number
  parts: MockPart[]
  correct: number
  total: number
  score: number
  max: number
}

/** Imtihon saqlanadi: sahifa yopilsa ham javoblar turadi, vaqt esa ketaveradi. */
interface DtmMockState {
  exam: MockExam | null
  results: MockResult[]
  seen: string[]
  start: (mode: MockMode, subjects: DtmSubject[]) => void
  answer: (option: number) => void
  goTo: (at: number) => void
  /** Faqat birinchi chaqiruvda natija qaytaradi; tugagan imtihonda — null. */
  finish: () => MockResult | null
  cancel: () => void
}

export const useDtmMock = create<DtmMockState>()(
  persist(
    (set, get) => ({
      exam: null,
      results: [],
      seen: [],
      start: (mode, subjects) => {
        const items = buildMock(mode, subjects, get().seen)
        const now = Date.now()
        set({
          exam: { mode, items, answers: items.map(() => null), at: 0, startedAt: now, endsAt: now + MOCK_MINUTES[mode] * 60_000 },
          seen: [...items.map(i => i.id), ...get().seen].slice(0, 300),
        })
      },
      answer: option => {
        const { exam } = get()
        if (!exam || exam.finishedAt || Date.now() >= exam.endsAt) return
        set({ exam: { ...exam, answers: exam.answers.map((a, i) => (i === exam.at ? option : a)) } })
      },
      goTo: at => {
        const { exam } = get()
        if (exam && at >= 0 && at < exam.items.length) set({ exam: { ...exam, at } })
      },
      finish: () => {
        const { exam, results } = get()
        if (!exam || exam.finishedAt) return null
        const finishedAt = Math.min(Date.now(), exam.endsAt)
        const parts = mockParts(exam.items, exam.answers)
        // Bo'sh qoldirilganlari yozilmaydi: vaqt yetmagan bo'lishi mumkin.
        remember(Object.fromEntries(exam.items.flatMap((q, i) => (exam.answers[i] === null ? [] : [[itemKey('dtm', q.id), exam.answers[i] === q.correct]]))))
        const result: MockResult = {
          mode: exam.mode, finishedAt, parts, ...sumParts(parts),
          minutes: Math.max(1, Math.round((finishedAt - exam.startedAt) / 60_000)),
        }
        set({ exam: { ...exam, finishedAt }, results: [result, ...results].slice(0, 30) })
        return result
      },
      cancel: () => set({ exam: null }),
    }),
    { name: 'lr-dtm-mock' },
  ),
)
