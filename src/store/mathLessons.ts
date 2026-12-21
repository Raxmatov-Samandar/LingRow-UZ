import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** Fan darslari testlarining eng yaxshi natijalari. */
interface Result { correct: number; total: number; at: string }

interface LessonsState {
  results: Record<string, Result>
  save: (id: string, correct: number, total: number) => void
}

const lessonStore = (name: string) => create<LessonsState>()(
  persist(
    (set, get) => ({
      results: {},
      save: (id, correct, total) => {
        const prev = get().results[id]
        if (prev && prev.correct >= correct) return
        set({ results: { ...get().results, [id]: { correct, total, at: new Date().toISOString() } } })
      },
    }),
    { name },
  ),
)

export type LessonStore = ReturnType<typeof lessonStore>

export const useMathLessons = lessonStore('lr-math-lessons')
export const useEnglishLessons = lessonStore('lr-english-lessons')
export const useNativeLessons = lessonStore('lr-native-lessons')
