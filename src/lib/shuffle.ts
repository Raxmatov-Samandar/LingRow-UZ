export function shuffle<T>(xs: readonly T[]): T[] {
  const a = [...xs]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

export interface ChoiceQuestion { id: string; prompt: string; options: string[]; correctIndex: number; explanation: string }

/** Manbada to'g'ri javob birinchi turadi — ekranga aralashtirib chiqariladi. */
export function shuffleOptions<T extends ChoiceQuestion>(q: T): T {
  const right = q.options[q.correctIndex]
  const options = shuffle(q.options)
  return { ...q, options, correctIndex: options.indexOf(right) }
}
