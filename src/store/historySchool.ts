import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** Tarix darsliklari bo'yicha darslar: natijalar va matndagi belgilar (izohlar). */
interface Result { correct: number; total: number; at: string }

export const NOTE_COLORS = ['yellow', 'green', 'blue', 'pink', 'orange'] as const
export type NoteColor = (typeof NOTE_COLORS)[number]

export interface TextNote {
  id: string
  /** Abzas indeksi (topic.text ichida). */
  para: number
  start: number
  end: number
  /** Belgilangan matn — abzas o'zgarsa ham izoh nimaga tegishli ekani ko'rinib tursin. */
  quote: string
  color: NoteColor
  comment: string
  at: string
}

interface HistorySchoolState {
  results: Record<string, Result>
  notes: Record<string, TextNote[]>
  lastColor: NoteColor
  save: (id: string, correct: number, total: number) => void
  addNote: (topicId: string, note: Omit<TextNote, 'id' | 'at'>) => string
  updateNote: (topicId: string, id: string, patch: Partial<Pick<TextNote, 'color' | 'comment'>>) => void
  removeNote: (topicId: string, id: string) => void
}

export const useHistorySchool = create<HistorySchoolState>()(
  persist(
    (set, get) => ({
      results: {},
      notes: {},
      lastColor: 'yellow',
      save: (id, correct, total) => {
        const prev = get().results[id]
        if (prev && prev.correct >= correct) return
        set({ results: { ...get().results, [id]: { correct, total, at: new Date().toISOString() } } })
      },
      addNote: (topicId, note) => {
        const id = `${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`
        const list = get().notes[topicId] ?? []
        set({
          notes: { ...get().notes, [topicId]: [...list, { ...note, id, at: new Date().toISOString() }] },
          lastColor: note.color,
        })
        return id
      },
      updateNote: (topicId, id, patch) => {
        const list = get().notes[topicId] ?? []
        set({
          notes: { ...get().notes, [topicId]: list.map(n => (n.id === id ? { ...n, ...patch } : n)) },
          ...(patch.color ? { lastColor: patch.color } : {}),
        })
      },
      removeNote: (topicId, id) => {
        const list = get().notes[topicId] ?? []
        set({ notes: { ...get().notes, [topicId]: list.filter(n => n.id !== id) } })
      },
    }),
    { name: 'lr-history-school' },
  ),
)
