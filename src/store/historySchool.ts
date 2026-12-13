import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** Tarix darsliklari bo'yicha darslar: mavzu id → eng yaxshi natija. */
interface Result { correct: number; total: number; at: string }

interface HistorySchoolState {
  results: Record<string, Result>
  save: (id: string, correct: number, total: number) => void
}

export const useHistorySchool = create<HistorySchoolState>()(
  persist(
    (set, get) => ({
      results: {},
      save: (id, correct, total) => {
        const prev = get().results[id]
        if (prev && prev.correct >= correct) return
        set({ results: { ...get().results, [id]: { correct, total, at: new Date().toISOString() } } })
      },
    }),
    { name: 'lr-history-school' },
  ),
)
