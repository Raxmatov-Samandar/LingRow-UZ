import { create } from 'zustand'
import { persist } from 'zustand/middleware'

type Answers = (number | null)[]
interface Result { correct: number; total: number }

/** Javoblar saqlanadi: telefonda PDF alohida oynada ochilganda varaqa yo'qolmasin. */
interface DtmPastState {
  sheets: Record<string, { answers: Answers; checked: boolean }>
  best: Record<string, Result>
  answer: (id: string, total: number, at: number, option: number) => void
  check: (id: string, result: Result) => void
  reset: (id: string) => void
}

export const useDtmPast = create<DtmPastState>()(
  persist(
    (set, get) => ({
      sheets: {},
      best: {},
      answer: (id, total, at, option) => {
        const { sheets } = get()
        const sheet = sheets[id] ?? { answers: Array<number | null>(total).fill(null), checked: false }
        if (sheet.checked) return
        set({ sheets: { ...sheets, [id]: { ...sheet, answers: sheet.answers.map((a, i) => (i === at ? option : a)) } } })
      },
      check: (id, result) => {
        const { sheets, best } = get()
        if (!sheets[id] || sheets[id].checked) return
        set({
          sheets: { ...sheets, [id]: { ...sheets[id], checked: true } },
          best: best[id]?.correct >= result.correct ? best : { ...best, [id]: result },
        })
      },
      reset: id => {
        const { [id]: _old, ...sheets } = get().sheets
        set({ sheets })
      },
    }),
    { name: 'lr-dtm-past' },
  ),
)
