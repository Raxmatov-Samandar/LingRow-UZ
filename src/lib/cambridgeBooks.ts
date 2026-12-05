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

/** Options printed inline after the question ("... A camping B climbing C
 *  collecting"). Letters must appear in order, so a stray capital "A"
 *  inside the stem doesn't start the list. */
export function splitOptions(prompt: string): { stem: string; options: string[] } | null {
  const starts: number[] = [];
  let from = 0;
  for (const letter of 'ABCDEFGHI') {
    const m = new RegExp(`(?:^|\\s)${letter}[\\s.)]+(?=\\S)`).exec(prompt.slice(from));
    if (!m) break;
    const at = from + m.index + (m[0].startsWith(letter) ? 0 : 1);
    starts.push(at);
    from = at + 1;
  }
  if (starts.length < 2) return null;
  const options = starts.map((at, i) => prompt.slice(at, starts[i + 1] ?? prompt.length).trim());
  return { stem: prompt.slice(0, starts[0]).trim(), options };
}

/** Letters listed in a matching box ("A ancient forts", "B waterways", ...). */
export function boxLetters(paper: string): string[] {
  const seen = new Set<string>();
  // OCR reads a box's "I" as "|"
  for (const m of paper.matchAll(/^\s*([A-I|])\s+\S/gm)) seen.add(m[1] === '|' ? 'I' : m[1]);
  const letters: string[] = [];
  for (const l of 'ABCDEFGHI') { if (seen.has(l)) letters.push(l); else break; }
  return letters;
}
