import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** DTM kunlik isish: navbatdagi mashq raqami va oxirgi natija. */
interface DtmDailyState {
  round: number
  last: { day: string; correct: number; total: number } | null
  finish: (round: number, correct: number, total: number) => void
}

export const useDtmDaily = create<DtmDailyState>()(
  persist(
    set => ({
      round: 0,
      last: null,
      finish: (round, correct, total) => set({ round: round + 1, last: { day: new Date().toDateString(), correct, total } }),
    }),
    { name: 'lr-dtm-daily' },
  ),
)

/** Bugungi natija; bugun mashq qilinmagan bo'lsa — null. */
export const todayResult = (s: DtmDailyState) => (s.last?.day === new Date().toDateString() ? s.last : null)
