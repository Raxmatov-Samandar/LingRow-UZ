// IELTS Reading va Listening: to'g'ri javoblar soni → band. Academic va General Training Reading jadvali har xil.
export type IeltsPart = 'reading' | 'listening'

/** [eng kam to'g'ri javob (40 tadan), band] */
const AC: [number, number][] = [[39, 9], [37, 8.5], [35, 8], [33, 7.5], [30, 7], [27, 6.5], [23, 6], [19, 5.5], [15, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5]]
const GT: [number, number][] = [[40, 9], [39, 8.5], [37, 8], [36, 7.5], [34, 7], [32, 6.5], [30, 6], [27, 5.5], [23, 5], [19, 4.5], [15, 4], [12, 3.5], [9, 3], [6, 2.5]]
const LISTENING: [number, number][] = [[39, 9], [37, 8.5], [35, 8], [32, 7.5], [30, 7], [26, 6.5], [23, 6], [18, 5.5], [16, 5], [13, 4.5], [11, 4], [8, 3.5], [6, 3], [4, 2.5]]

/** Kaliti yo'q savollar hisobga kirmaydi, shuning uchun natija avval 40 talik shkalaga keltiriladi. */
export function bandOf(part: IeltsPart, module: 'AC' | 'GT', correct: number, total = 40): number {
  const raw = total ? Math.round((correct / total) * 40) : 0
  return (part === 'listening' ? LISTENING : module === 'GT' ? GT : AC).find(([n]) => raw >= n)?.[1] ?? 2
}
