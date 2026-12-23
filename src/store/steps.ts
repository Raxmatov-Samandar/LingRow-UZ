// Yo'l qadamlari natijasi (dars, video mini-test, imtihon, IELTS testlari) — eng yaxshisi saqlanadi.
// Blok Reading/Listening serverda (block_progress), DTM mavzulari o'z store'larida; hammasini
// akkauntga lib/learningSync.ts yozadi.
import { create } from 'zustand'
import { persist } from 'zustand/middleware'

export interface StepResult { correct: number; total: number; at: string }

export const isBetter = (a: { correct: number; total: number }, b?: { correct: number; total: number }) =>
  !b || a.correct / a.total > b.correct / b.total

interface StepsState {
  results: Record<string, StepResult>
  save: (id: string, correct: number, total: number) => void
}

export const useSteps = create<StepsState>()(
  persist(
    (set, get) => ({
      results: {},
      save: (id, correct, total) => {
        if (total <= 0 || !isBetter({ correct, total }, get().results[id])) return
        set({ results: { ...get().results, [id]: { correct, total, at: new Date().toISOString() } } })
      },
    }),
    { name: 'lr-steps' },
  ),
)
