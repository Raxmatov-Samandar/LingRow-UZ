import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { DtmSubject } from '@/data/dtm/bank'

/** Abituriyent tanlagan 1- va 2-fan hamda maqsad balli (189 dan) — prognoz shularga qarab hisoblanadi. */
interface DtmGoalState {
  first: DtmSubject
  second: DtmSubject
  target: number
  set: (goal: Partial<Pick<DtmGoalState, 'first' | 'second' | 'target'>>) => void
}

export const useDtmGoal = create<DtmGoalState>()(
  persist(
    set => ({
      first: 'math', second: 'english', target: 70,
      set: goal => set(s => {
        const next = { ...s, ...goal }
        // Bitta fan ikki joyda turmaydi: tanlansa, o'rni almashadi.
        if (next.first === next.second) goal.first ? (next.second = s.first) : (next.first = s.second)
        return { ...next, target: Math.round(Math.min(189, Math.max(1, next.target || 1))) }
      }),
    }),
    { name: 'lr-dtm-goal' },
  ),
)
