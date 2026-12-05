// =============================================================================
// Cambridge IELTS answer-key parser (pure text in -> answers per test out).
//
// The "Listening and Reading answer keys" appendix prints, per test, one page
// for Listening and one for Reading, each in two columns:
//
//   Part 1, Questions 1-10          Part 3, Questions 21-30
//   1  DW307YZ                      21 A
//   ...                             27&28 IN EITHER ORDER
//                                   B
//                                   E
//
// ocrPdfPages() OCRs such pages column by column, so normally each line holds
// one "number answer" pair. Text OCR'd as whole pages (older uploads) has both
// columns merged on one line ("1 Ardleigh 21 C"); that is handled too, less
// reliably. Kept free of pdfjs so it can be tested with plain strings.
// =============================================================================

export interface TestAnswerKey {
  listening: Record<number, string[]>
  /** Academic Reading. */
  reading: Record<number, string[]>
  /** General Training Reading (GT books, or the GT appendix of an AC book). */
  readingGT: Record<number, string[]>
}

type KeySkill = 'listening' | 'reading' | 'readingGT'

/** A section heading inside a key page: "Part 3, Questions 21-30",
 *  "Reading Passage 2, Questions 14-26", "Section 1, Questions 1-14". */
const RE_KEY_SECTION = /(?:Reading\s+)?(?:Part|Section|Passage)\s*\d+\s*[,.]?\s*(?:\n\s*)?Questions?\s+(\d{1,2})\s*[-–—]\s*(\d{1,2})/gi

/** "14&15 IN EITHER ORDER" (OCR often reads & as 8). */
const RE_EITHER = /IN\s+EITHER\s+ORDER/i

/** Score-band table, page furniture and other non-answer lines. */
const RE_JUNK_LINE = /If you score|you are (?:unlikely|likely)|acceptable|examination|recommend|IELTS\b|answer keys?|Resource Bank|explanations|www\.|@\w/i

/** The headings of a key page: "Listening and Reading answer keys",
 *  "TEST 2", "READING", "Reading Passage 1, Questions 1-13", one per line.
 *  Column-by-column OCR cuts headings that span the gutter, so ocrPdfPages
 *  appends these from the whole-page OCR. */
export function keyPageHeadings(page: string): string[] {
  const out: string[] = []
  for (const raw of page.split('\n')) {
    const line = raw.trim()
    if (/answer\s+keys?/i.test(line)) out.push('Listening and Reading answer keys')
    const test = line.match(/\bTEST\s+(\d|[A-D]\b)/)
    if (test) out.push(`TEST ${test[1]}`)
    if (/GENERAL\s+TRAINING/i.test(line)) out.push('GENERAL TRAINING')
    else if (/^(?:ACADEMIC\s+)?READING$/i.test(line)) out.push('READING')
    else if (/^LISTENING$/i.test(line)) out.push('LISTENING')
  }
  for (const m of page.matchAll(RE_KEY_SECTION)) out.push(m[0].replace(/\s+/g, ' ').trim())
  return out
}

/** Where to cut a two-column key page: just left of the right column's
 *  question numbers. Numbers (1-40) found in the middle half of the page are
 *  grouped by their left edge; the biggest group (4+ numbers) is the right
 *  column. Null when there aren't enough numbers to tell. */
export function columnSplitX(words: { text: string; x0: number }[], pageWidth: number): number | null {
  const step = pageWidth * 0.02
  const groups = new Map<number, number[]>()
  for (const w of words) {
    const m = w.text.match(/^(\d{1,2})(?:[&8]\d{1,2})?[.,:\])]?$/)
    if (!m || Number(m[1]) < 1 || Number(m[1]) > 40) continue
    if (w.x0 < pageWidth * 0.25 || w.x0 > pageWidth * 0.75) continue
    const k = Math.round(w.x0 / step)
    groups.set(k, [...(groups.get(k) ?? []), w.x0])
  }
  const best = [...groups.values()].sort((a, b) => b.length - a.length)[0]
  if (!best || best.length < 4) return null
  return Math.max(1, Math.round(Math.min(...best) - pageWidth * 0.01))
}

export function isAnswerKeyPage(page: string): boolean {
  return /answer\s+keys?/i.test(page) && /(?:Part|Section|Passage)\s*\d+\s*[,.]?\s*(?:\n\s*)?Questions?\s+\d/i.test(page) &&
    !/answer\s+sheet/i.test(page)
}

function pageSkill(page: string, prev: KeySkill | null): KeySkill {
  if (/GENERAL\s+TRAINING/i.test(page)) return 'readingGT'
  if (/^\s*(?:ACADEMIC\s+)?READING?\s*$/im.test(page) || /Reading\s+Passage\s*\d/i.test(page)) return 'reading'
  if (/^\s*LISTENING\s*$/im.test(page)) return 'listening'
  return prev === 'listening' ? 'reading' : 'listening'
}

/** Splits the book into answer-key pages and groups them by test number.
 *  Pages that carry no "TEST n" (it can fall in the other column) inherit it:
 *  a Listening page after a Reading page starts the next test. */
export function parseAnswerKeys(fullText: string): Map<number, TestAnswerKey> {
  const out = new Map<number, TestAnswerKey>()
  let test = 0
  let prevSkill: KeySkill | null = null

  for (const page of fullText.replace(/\r\n/g, '\n').split('\f')) {
    if (!isAnswerKeyPage(page)) continue
    // "GENERAL TRAINING TEST A" -- an extra GT test of an Academic book.
    if (/TEST\s+[A-D]\b/.test(page) && !/TEST\s+\d\b/.test(page)) { prevSkill = null; continue }
    const skill = pageSkill(page, prevSkill)
    const m = page.match(/\bTEST\s+(\d)\b/)
    if (m) test = Number(m[1])
    else if (skill === 'listening' && prevSkill !== 'listening') test += 1
    else if (test === 0) test = 1
    prevSkill = skill

    let key = out.get(test)
    if (!key) { key = { listening: {}, reading: {}, readingGT: {} }; out.set(test, key) }
    parseKeyPage(page, key[skill])
  }
  return out
}

/** Reads "number answer" pairs off one key page into `into`. */
export function parseKeyPage(page: string, into: Record<number, string[]>): void {
  const ranges: [number, number][] = []
  for (const m of page.matchAll(RE_KEY_SECTION)) ranges.push([Number(m[1]), Number(m[2])])
  const inRange = (n: number) => ranges.length === 0 ? n >= 1 && n <= 40 : ranges.some(([a, b]) => n >= a && n <= b)

  /** OCR drops or misreads the tens digit ("1 C" for 11, "52. TRUE" for 22):
   *  map it to the next free question whose last digit matches. */
  function fix(n: number): number | null {
    if (inRange(n) && !into[n]) return n
    for (const [a, b] of ranges) {
      for (let q = a; q <= b; q++) {
        if (into[q]) continue
        return q % 10 === n % 10 ? q : null // only the first free slot of a range
      }
    }
    return null
  }

  let pending: number[] = []   // questions of an "IN EITHER ORDER" group
  let pendingAnswers: string[] = []
  const flushPending = () => {
    if (pending.length && pendingAnswers.length >= pending.length) {
      for (const q of pending) into[q] = [...pendingAnswers]
    }
    pending = []
    pendingAnswers = []
  }

  for (const raw of page.split('\n')) {
    // "|" at the end of a line is a heading answer "i"; elsewhere it's a rule.
    // Leading OCR specks (": 13 health problems") are dropped.
    const line = raw.replace(/[“”‘’]|\|(?=.*[^\s|])/g, ' ').replace(/\s+/g, ' ').trim().replace(/^[^\w(]+(?=\d)/, '')
    if (!line) continue
    if (RE_KEY_SECTION.test(line)) { RE_KEY_SECTION.lastIndex = 0; flushPending(); continue }
    RE_KEY_SECTION.lastIndex = 0
    if (/answer\s+keys?|explanations|Resource\s+Bank/i.test(line)) continue
    if (RE_JUNK_LINE.test(line) && !/^\d/.test(line)) continue

    const entries = splitEntries(line)
    if (entries.length === 0) {
      // An unnumbered line: the next answer of an "IN EITHER ORDER" group.
      if (pending.length && pendingAnswers.length < pending.length) {
        const a = cleanAnswer(line)
        if (a && /^[A-Za-z][A-Za-z' -]{0,29}$/.test(a)) pendingAnswers.push(a)
        if (pendingAnswers.length === pending.length) flushPending()
      }
      continue
    }

    for (const e of entries) {
      if (RE_EITHER.test(e.text)) {
        flushPending()
        const qs: number[] = []
        for (let q = e.from; q <= e.to; q++) if (inRange(q) && !into[q]) qs.push(q)
        if (/BOTH\s+REQUIRED/i.test(e.text)) continue // two words for one mark -- left ungraded
        pending = qs
        // "IN EITHER ORDER B E" on the same line (merged columns)
        const tail = e.text.replace(/.*IN\s+EITHER\s+ORDER[;,.]?/i, '').trim()
        if (tail) pendingAnswers.push(...tail.split(/\s+/).filter(t => /^[A-Z]{1,4}$/.test(t)))
        if (pending.length && pendingAnswers.length >= pending.length) flushPending()
        continue
      }
      if (RE_JUNK_LINE.test(e.text)) continue // "1 acceptable you are likely ..." (score table)
      const q = fix(e.from)
      if (q == null) continue
      const answer = cleanAnswer(e.text)
      if (!answer) continue
      if (pending.length && pendingAnswers.length < pending.length) flushPending() // group lost its answers
      into[q] = expandAlternatives(answer)
    }
  }
  flushPending()
}

interface Entry { from: number; to: number; text: string }

/** "1 Ardleigh 21 C" -> [{1, Ardleigh}, {21, C}]. A number counts as a new
 *  question only at the start of the line or after an answer word, so numeric
 *  answers ("7 2020", "2 1,000 kg") stay intact. */
function splitEntries(line: string): Entry[] {
  const re = /(?:^|\s)(\d{1,2})(?:\s*[&8]\s*(\d{1,2}))?[.,:\])]?(?=\s+\S|$)/g
  const marks: { at: number; end: number; from: number; to: number }[] = []
  for (const m of line.matchAll(re)) {
    const at = m.index! + (m[0].startsWith(' ') ? 1 : 0)
    const from = Number(m[1])
    const pair = m[2] ? Number(m[2]) : from
    const to = pair > from && pair - from <= 2 ? pair : from
    if (marks.length === 0) {
      if (at !== 0) return []
    } else {
      const prev = marks[marks.length - 1]
      const between = line.slice(prev.end, at).trim()
      // the previous number still has no answer -> this number IS its answer
      if (!between) continue
      // a later column restarts higher; a smaller number is part of an answer
      if (from <= prev.from && !/[A-Za-z]/.test(between)) continue
    }
    marks.push({ at, end: m.index! + m[0].length, from, to })
  }
  return marks.map((mk, i) => ({
    from: mk.from,
    to: mk.to,
    text: line.slice(mk.end, i + 1 < marks.length ? marks[i + 1].at : undefined).trim(),
  }))
}

function cleanAnswer(raw: string): string {
  let a = raw.replace(/^[\s.,:;•·*-]+/, '').replace(/[\s.,:;•·*_]+$/, '').trim()
  if (a === '©') a = 'C'
  a = a.replace(/\bNOT\s*GIVEN\b/i, 'NOT GIVEN')
  // "Cc", "c" -> "C" (a lone letter answer)
  const letter = a.match(/^([A-Za-z])\1?$/i)
  if (letter && !/^[ai]$/.test(a)) a = letter[1].toUpperCase()
  return a
}

/** "flavour / flavor" -> both; "(food) consumption" -> with and without the
 *  optional word; "24(th) April" -> "24th April", "24 April". */
export function expandAlternatives(answer: string): string[] {
  const out = new Set<string>()
  for (const alt of answer.split(/\s*\/\s*/)) {
    const t = alt.trim()
    if (!t) continue
    if (!t.includes('(')) { out.add(t); continue }
    const parts = t.split(/(\([^)]*\))/)
    let variants = ['']
    for (const p of parts) {
      if (/^\(.*\)$/.test(p)) {
        const inner = p.slice(1, -1)
        variants = variants.flatMap(v => [v + inner, v])
      } else {
        variants = variants.map(v => v + p)
      }
    }
    for (const v of variants) {
      const s = v.replace(/\s+/g, ' ').trim()
      if (s) out.add(s)
    }
  }
  return [...out]
}

const TFNG = new Set(['TRUE', 'FALSE', 'NOT GIVEN', 'YES', 'NO'])

/** Makes an answer fit the question type (OCR noise), or returns null when it
 *  clearly can't be an answer of that type. */
export function normalizeForKind(kind: string, answers: string[]): string[] | null {
  const fit = (() => {
    if (kind === 'tfng') {
      const a = answers.map(x => x.toUpperCase().replace(/\s+/g, ' '))
      return a.every(x => TFNG.has(x)) ? a : null
    }
    if (kind === 'heading_match') {
      const a = answers.map(x => x.toLowerCase().replace(/[l1|!]/g, 'i').replace(/\s+/g, ''))
      return a.every(x => /^[ivx]{1,5}$/.test(x)) ? a : null
    }
    if (kind === 'mcq' || kind === 'paragraph_match') {
      // "¢C", "G6" -> "C", "G"
      // OCR reads G as 6 and B as 8
      const a = answers.map(x => x.trim().replace(/^6$/, 'G').replace(/^8$/, 'B').replace(/^[1l|]$/, 'I').replace(/[^A-Za-z]/g, '').toUpperCase())
      return a.every(x => /^[A-L]$/.test(x)) ? a : null
    }
    return null
  })()
  if (fit) return fit
  // a lone digit or speck on a letter question is OCR noise, not the key
  if ((kind === 'mcq' || kind === 'paragraph_match') && answers.every(x => !/[A-Za-z]{3,}/.test(x))) return null
  // The detected question type can be wrong; the printed key wins when the
  // answer is plausible on its own (a TFNG value, a letter, or real words).
  return answers.every(x => TFNG.has(x.toUpperCase()) || /^[A-L]$/.test(x) ||
    /^[A-Za-z0-9][A-Za-z0-9 ,.'’()-]*$/.test(x) && /[A-Za-z]{3,}|\d/.test(x))
    ? answers : null
}
