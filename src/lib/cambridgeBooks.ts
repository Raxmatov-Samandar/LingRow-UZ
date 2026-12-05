// Helpers shared by the Reading and Listening pages for dev-uploaded
// Cambridge books (cambridge_books table).
import type { CambridgeBook } from '@/types'

/** The book a test belongs to, e.g. "Cambridge IELTS 18 — Academic". The
 *  parser writes 'Unknown source' when the book name isn't in the text
 *  (OCR'd scans) -- the uploaded title is the better label then. */
export function bookLabel(book: CambridgeBook): string {
  return book.source && book.source !== 'Unknown source' ? book.source : book.title
}

/** Book by book (numeric-aware title), then test number. */
export function sortBooks(books: CambridgeBook[]): CambridgeBook[] {
  return [...books].sort((a, b) =>
    a.title.localeCompare(b.title, undefined, { numeric: true }) || (a.testNumber ?? 0) - (b.testNumber ?? 0))
}

/** Listening audio slot for part `partNum` of an uploaded book. */
export function bookAudioSlot(bookId: string, partNum: number): string {
  return `${bookId}-p${partNum}`
}
