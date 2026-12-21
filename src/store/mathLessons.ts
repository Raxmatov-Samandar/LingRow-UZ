import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** Matematika darslari testlarining eng yaxshi natijalari. */
interface Result { correct: number; total: number; at: string }

interface MathLessonsState {
  results: Record<string, Result>
  save: (id: string, correct: number, total: number) => void
}

export const useMathLessons = create<MathLessonsState>()(
  persist(
    (set, get) => ({
      results: {},
      save: (id, correct, total) => {
        const prev = get().results[id]
        if (prev && prev.correct >= correct) return
        set({ results: { ...get().results, [id]: { correct, total, at: new Date().toISOString() } } })
      },
    }),
    { name: 'lr-math-lessons' },
  ),
)
