// =============================================================================
// Heuristic Cambridge IELTS parser (pure text in -> structured test out).
// Kept free of pdfjs so it can be unit-tested with plain strings
// (see scripts/test-cambridge-parser.mjs). pdfParser.ts re-exports it.
//
// Built to survive OCR'd scans, which are the common case:
//   - "READING PASSAGE 1" is a heading only when it stands on its own line;
//     the same words inside a sentence ("…based on Reading Passage 1 below")
//     must not start a new part, and repeated headings of the same number are
//     merged into one part.
//   - Each part's full question range comes from the "…on Questions 1-13"
//     instruction, so stray page numbers and passage numbers are ignored and
//     missing questions can be reported.
//   - Question blocks can come BEFORE the passage (list-of-headings tasks),
//     so the passage is chosen as the most prose-like stretch of text rather
//     than "everything before the first Questions line".
// =============================================================================

import { parseAnswerKeys, normalizeForKind, type TestAnswerKey } from './answerKeyParser'

export { parseAnswerKeys, expandAlternatives } from './answerKeyParser'

export interface ParserInput {
  fullText: string
}

export type QuestionKind =
  | 'tfng' | 'paragraph_match' | 'note_completion' | 'table_completion'
  | 'heading_match' | 'summary_completion' | 'mcq' | 'unknown'

export interface ParsedQuestion {
  num:      number
  kind:     QuestionKind
  prompt:   string
  options?: string[]
  answers?: string[]
}

export interface ParsedPart {
  partNum:    number
  title:      string
  intro?:     string
  passage:    string
  questionRange?: [number, number]
  questions:  ParsedQuestion[]
}

export interface ParsedTest {
  source:    string
  module:    'GT' | 'AC' | 'unknown'
  parts:     ParsedPart[]
  /** Anything we couldn't classify — handy for the dev to inspect. */
  warnings:  string[]
}

export type Skill = 'READING' | 'LISTENING'

/** A part heading on a line of its own; OCR may add stray punctuation around it. */
const RE_PART = /(?:^|\n)[^\S\n]*[^\w\n]{0,3}[^\S\n]*(?:SECTION|PART|READING\s+PASSAGE)\s+(\d+)[^\S\n]*[^\w\n]{0,3}[^\S\n]*(?=\n|$)/gi
/** The printed capital "READING PASSAGE 3" heading, where OCR may append stray
 *  marks from a logo or stamp on the same line ("READING PASSAGE 3 Oa 8 - ry"). */
const RE_PASSAGE_HEAD_LOOSE = /(?:^|\n)[^\S\n]*[^\w\n]{0,3}[^\S\n]*READING\s+PASSAGE\s+(\d+)\b[^\n]{0,20}(?=\n|$)/g
/** Same, without the global flag — safe for .test() (a /g regex keeps lastIndex). */
const RE_PART_LINE = new RegExp(RE_PART.source, 'i')
/** "You should spend about 20 minutes on Questions 1-13" — the part's full range. */
const RE_PART_RANGE = /\bon[^\S\n]*\n?[^\S\n]*Questions?\s+(\d{1,2})\s*(?:[–—\-]|to)\s*(\d{1,2})/i
/** A question block header standing at the start of a line: "Questions 14-21". */
const RE_BLOCK_START = /(?:^|\n)[^\S\n]*Questions?\s+(\d{1,2})\s*(?:[–—\-]|to|and)\s*(\d{1,2})[^\n]*/gi
/** A question block header line: "Questions 14-21", "Questions 10 and 11", "Question 26". */
const RE_LINE_BLOCK = /^Questions?\s+(\d{1,2})(?:\s*(?:[–—\-]|to|and)\s*(\d{1,2})|\s*$)/i
/** Any "Questions N-M" (fallback when the part has no "on Questions" instruction). */
const RE_ANY_RANGE = /Questions?\s+(\d{1,2})\s*(?:[–—\-]|to|and)\s*(\d{1,2})/i
/** A numbered question line: "14 Paragraph A", "7. The…", or a bare "9" on its own line. */
const RE_QNUM = /^[^\w(]{0,2}(\d{1,2})(?:[.)]\s*|\s+|$)(.*)$/
/** A numbered answer blank inside a line: "for 9 ………", "| 12 ____", or glued to
 *  the word before it by OCR: "Has12…………". */
const RE_GAP = /(?:^|[^\d.,])(\d{1,2})\s*[.…_·]{2,}/g
/** Lines that are task instructions, not passage prose. */
const RE_INSTRUCTION = /^(?:questions?\s+\d|you should spend|choose|write|complete|do the following|in boxes|on your answer sheet|list of headings|(?:reading\s+)?passage\s+\d+\s+(?:below|has)|reading passage \d|true\b|false\b|not given\b|yes\b|no\b|NB\b)/i
/** Roman-numeral heading list items: "iv The cost of…" — short lines only, since
 *  OCR also prefixes ordinary passage lines with a stray "i". */
const RE_ROMAN = /^[ivx]{1,5}[.)]?\s+\S.{0,55}$/i

// A real Cambridge book PDF bundles all four skills. Listening also uses
// "Section 1-4" headings and Speaking also uses "Part 1-3" — so the text
// between one standalone skill heading and the next is isolated first.
// testIndex (1-based, the Dev Panel's Test 1-4 picker) selects which
// occurrence of that heading.
const RE_SKILL_HEADING = /(?:^|\n)\s*(LISTENING|READING|WRITING|SPEAKING)\s*(?:\n|$)/gi

// A real book also prints "Reading" in its contents page and as a running
// header on every other page, so the first "Reading" line is rarely the test.
// An Academic reading test always opens with a standalone "READING PASSAGE 1"
// and ends where Writing starts (or the next test's passage 1).
const RE_PASSAGE_ONE = /(?:^|\n)[^\S\n]*[^\w\n]{0,3}[^\S\n]*READING\s+PASSAGE\s+1\b[^\n]{0,20}(?=\n|$)/g
const RE_READING_END = /\n[^\S\n]*(?:WRITING\s+TASK\s+1\b|WRITING|SPEAKING|LISTENING|Audioscripts|Listening\s+and\s+Reading\s+answer\s+keys?)[^\S\n]*(?=\n|$)/g

function isolateReadingByPassage(text: string, testIndex: number): string | null {
  const starts = [...text.matchAll(RE_PASSAGE_ONE)]
  const target = starts[testIndex - 1]
  if (!target || target.index === undefined) return null
  const from = target.index
  const nextStart = starts[testIndex]?.index ?? text.length
  RE_READING_END.lastIndex = from + target[0].length
  const end = RE_READING_END.exec(text)
  const to = Math.min(nextStart, end?.index ?? text.length)
  return text.slice(from, to)
}

// A listening test opens with "SECTION 1 Questions 1-10" (older books) or
// "PART 1 Questions 1-10" on one line, and ends where Reading starts. Speaking
// also has "PART 1" headings and the audioscripts repeat "SECTION 1", but
// neither carries "Questions 1-10".
const RE_LISTENING_ONE = /(?:^|\n)[^\S\n]*[^\w\n]{0,3}[^\S\n]*(?:SECTION|PART)\s+1\s+Questions?\s+1\s*(?:[–—\-]|to)\s*10\b[^\n]*/g
const RE_LISTENING_END = /\n[^\S\n]*(?:READING|WRITING|SPEAKING)\b[^\n]{0,20}(?=\n|$)/g

function isolateListeningByPart1(text: string, testIndex: number): string | null {
  const starts = [...text.matchAll(RE_LISTENING_ONE)]
  const target = starts[testIndex - 1]
  if (!target || target.index === undefined) return null
  const from = target.index
  const nextStart = starts[testIndex]?.index ?? text.length
  RE_LISTENING_END.lastIndex = from + target[0].length
  const end = RE_LISTENING_END.exec(text)
  return text.slice(from, Math.min(nextStart, end?.index ?? text.length))
}

/** "SECTION 2 Questions 11-20" → a standalone part heading plus a block header,
 *  the same shape as a reading test. Stray marks after the range are dropped. */
function splitInlineSectionHeadings(zone: string): string {
  return zone.replace(
    /^([^\S\n]*[^\w\n]{0,3}[^\S\n]*(?:SECTION|PART)\s+\d)\s+(Questions?\s+\d{1,2}\s*(?:[–—\-]|to)\s*\d{1,2})[^\n]*$/gm,
    '$1\n$2',
  )
}

function isolateSkillZone(text: string, skill: Skill, testIndex: number): { zone: string; found: boolean } {
  if (skill === 'READING') {
    const zone = isolateReadingByPassage(text, testIndex)
    if (zone) return { zone, found: true }
  } else {
    const zone = isolateListeningByPart1(text, testIndex)
    if (zone) return { zone, found: true }
  }
  const matches = [...text.matchAll(RE_SKILL_HEADING)]
  // Section badges are printed in capitals ("LISTENING"); the contents page
  // and running headers use "Listening". Prefer the badges when OCR kept them.
  const all = matches.filter(m => m[1].toUpperCase() === skill)
  const caps = all.filter(m => m[1] === skill)
  const headings = caps.length >= testIndex ? caps : all
  const target = headings[testIndex - 1]
  if (!target || target.index === undefined) return { zone: text, found: false }

  const start = target.index + target[0].length
  const next = matches.find(m => m[1].toUpperCase() !== skill && (m.index ?? 0) > target.index!)
  const end = next?.index ?? text.length
  return { zone: text.slice(start, end), found: true }
}

// Running headers ("Test 1", "Reading"), page numbers and navigation marks
// ("->Qp. 120] 19") sit at the top and bottom of every page. A page number
// inside the question range would otherwise be read as a question and block
// the real ones that follow it. Pages are separated by form feeds.
const RE_RUNNING_HEADER = /^(?:Test\s+\d+|Reading|Listening|Writing|Speaking)[^A-Za-z]*$/
const isFurniture = (line: string) =>
  line === '' ||
  // a page number, maybe with a navigation mark: "15", "->Qp. 120] 19"
  // (not a gap-fill row like "8 ........ | 9 ........")
  (line.length <= 32 && /\d{1,3}\W{0,2}$/.test(line) && !/[A-Za-z]{3,}/.test(line) && !/[.…_]{3,}/.test(line)) ||
  /^\W*@?[\w]*_[\w]*\W*$/.test(line) || // a distributor watermark like "@some_library"
  (line.length <= 40 && /@\w+_\w/.test(line)) ||
  (line.length <= 90 && /\bwww\.|https?:\/\//i.test(line)) // a distributor's footer with its site

function stripPageFurniture(text: string): string {
  if (!text.includes('\f')) return text
  return text.split('\f').map(page => {
    const lines = page.split('\n').map(l => l.trim())
    let a = 0
    let b = lines.length
    while (a < b && (isFurniture(lines[a]) || RE_RUNNING_HEADER.test(lines[a]))) a++
    while (b > a && isFurniture(lines[b - 1])) b--
    return lines.slice(a, b).join('\n')
  }).join('\n\f\n')
}

/** Shared by Reading and Listening: zone isolation + part splitting.
 *  Listening has no real passage, so `passage` holds the instructions.
 *  Answers come from the book's answer-key appendix (answerKeyParser.ts). */
function parseCambridgeSkill(extraction: ParserInput, skill: Skill, testIndex = 1): ParsedTest {
  const warnings: string[] = []
  const fullText = stripPageFurniture(extraction.fullText
    .replace(/\r\n/g, '\n')
    .replace(/[ \t]+\n/g, '\n'))

  const { zone, found } = isolateSkillZone(fullText, skill, testIndex)
  if (!found) {
    warnings.push(`Could not find a "${skill}" heading for Test ${testIndex} — scanning the whole document instead (other skills' text may leak into the parsed parts).`)
  }

  const parts: ParsedPart[] = []
  const chunks = splitParts(splitInlineSectionHeadings(zone))
  if (chunks.length === 0) {
    warnings.push('No SECTION/PART markers found — falling back to single block.')
    parts.push(rawPart(1, zone))
  } else {
    for (const { num, text } of chunks) parts.push(parsePart(num, text, warnings, skill === 'LISTENING'))
  }

  const module = detectModule(fullText, zone)
  attachAnswers(parts, parseAnswerKeys(fullText).get(testIndex), skill, module, warnings)

  return {
    source: detectSource(fullText),
    module,
    parts,
    warnings,
  }
}

/** Fills `answers` from the book's answer-key appendix. Answers that don't
 *  fit the question type (OCR noise) are dropped, so the question stays
 *  ungraded instead of being graded against a wrong key. */
function attachAnswers(parts: ParsedPart[], key: TestAnswerKey | undefined, skill: Skill, module: ParsedTest['module'], warnings: string[]) {
  const total = parts.reduce((n, p) => n + p.questions.length, 0)
  if (total === 0) return
  const map = !key ? undefined
    : skill === 'LISTENING' ? key.listening
    : module === 'GT' && Object.keys(key.readingGT).length > 0 ? key.readingGT
    : key.reading
  if (!map || Object.keys(map).length === 0) {
    warnings.push('Answer key not found in the extracted pages -- questions stay ungraded. Include the "Listening and Reading answer keys" pages in the OCR page range.')
    return
  }
  const missing: number[] = []
  const rejected: string[] = []
  for (const part of parts) {
    part.questions = part.questions.map(q => {
      const raw = map[q.num]
      if (!raw) { missing.push(q.num); return q }
      const answers = normalizeForKind(q.kind, raw)
      if (!answers) { rejected.push(`${q.num} "${raw.join(' / ')}"`); return q }
      return { ...q, answers }
    })
  }
  if (missing.length) warnings.push(`Answer key: no answer for question ${missing.join(', ')} -- ungraded, add it by hand.`)
  if (rejected.length) warnings.push(`Answer key: unreadable answer for question ${rejected.join(', ')} -- ungraded, check it by hand.`)
}

export function parseCambridgeReading(extraction: ParserInput, testIndex = 1): ParsedTest {
  return parseCambridgeSkill(extraction, 'READING', testIndex)
}

export function parseCambridgeListening(extraction: ParserInput, testIndex = 1): ParsedTest {
  return parseCambridgeSkill(extraction, 'LISTENING', testIndex)
}

/** Splits at standalone part headings and merges consecutive chunks that
 *  carry the same part number (a heading repeated on the next page). */
function splitParts(text: string): { num: number; text: string }[] {
  const byIndex = new Map<number, RegExpMatchArray>()
  for (const m of [...text.matchAll(RE_PART), ...text.matchAll(RE_PASSAGE_HEAD_LOOSE)]) {
    if (m.index !== undefined && !byIndex.has(m.index)) byIndex.set(m.index, m)
  }
  const matches = [...byIndex.values()].sort((a, b) => (a.index ?? 0) - (b.index ?? 0))
  const out: { num: number; text: string }[] = []
  matches.forEach((m, i) => {
    const start = m.index ?? 0
    const end = i + 1 < matches.length ? (matches[i + 1].index ?? text.length) : text.length
    const num = Number(m[1]) || i + 1
    const chunk = text.slice(start, end)
    const last = out[out.length - 1]
    if (last && last.num === num) last.text += chunk
    else out.push({ num, text: chunk })
  })
  return out
}

/** The test's own module. A book can hold Academic tests plus a General
 *  Training section at the back, so the parsed zone decides first. */
function detectModule(fullText: string, zone: string): ParsedTest['module'] {
  if (/general\s*training/i.test(zone)) return 'GT'
  if (/academic/i.test(zone)) return 'AC'
  const ac = /academic/i.test(fullText)
  const gt = /general\s*training/i.test(fullText)
  if (ac && gt) return 'AC' // Academic book with a GT appendix: tests 1-4 are Academic
  return gt ? 'GT' : ac ? 'AC' : 'unknown'
}

function detectSource(text: string): string {
  const m = text.match(/Cambridge\s+IELTS\s+(\d+)/i)
  if (m) return `Cambridge IELTS ${m[1]}`
  return 'Unknown source'
}

function rawPart(partNum: number, chunk: string): ParsedPart {
  return {
    partNum,
    title: `Part ${partNum}`,
    passage: chunk.trim(),
    questions: [],
  }
}

const isCompletion = (k: QuestionKind) => k === 'note_completion' || k === 'table_completion' || k === 'summary_completion'

function kindFor(line: string, current: QuestionKind): QuestionKind {
  if (/true\s*\/?\s*false\s*\/?\s*not\s*given|yes\s*\/?\s*no\s*\/?\s*not\s*given|statements\s+agree\s+with|views\s+of\s+the\s+writer|claims\s+of\s+the\s+writer|^TRUE\s+if\b/i.test(line)) return 'tfng'
  if (/choose\s+the\s+correct\s+letter|choose\s+(?:TWO|THREE)\s+letters/i.test(line)) return 'mcq'
  if (/list\s+of\s+headings|correct\s+heading/i.test(line)) return 'heading_match'
  if (/which\s+(?:paragraph|section)\s+contains|match\s+each|label\s+the\s+(?:map|plan|diagram)|choose\s+\w+\s+answers\s+from\s+the\s+box/i.test(line)) return 'paragraph_match'
  if (/complete\s+the\s+table/i.test(line)) return 'table_completion'
  if (/complete\s+the\s+summary/i.test(line)) return 'summary_completion'
  if (/complete\s+the\s+(notes|sentences|flow|diagram|form)/i.test(line)) return 'note_completion'
  // "Choose ONE WORD ONLY…" follows "Complete the summary/table" — keep that kind.
  if (/no\s+more\s+than\s+\w+\s+words?|one\s+word\s+only/i.test(line) && !isCompletion(current)) return 'note_completion'
  return current
}

function parsePart(partNum: number, chunk: string, warnings: string[], listening = false): ParsedPart {
  const lines = chunk.split('\n').map(l => l.trim()).filter(Boolean)

  // Full range from "…on Questions 1-13"; otherwise from the first/last block headers.
  const blockHeaders = [...chunk.matchAll(RE_BLOCK_START)]
  const partRange = chunk.match(RE_PART_RANGE)
  let questionRange: [number, number] | undefined
  if (partRange) {
    questionRange = [Number(partRange[1]), Number(partRange[2])]
  } else if (blockHeaders.length > 0) {
    questionRange = [Number(blockHeaders[0][1]), Number(blockHeaders[blockHeaders.length - 1][2])]
  } else {
    const any = chunk.match(RE_ANY_RANGE)
    if (any) questionRange = [Number(any[1]), Number(any[2])]
  }
  if (!questionRange) warnings.push(`Part ${partNum}: no "Questions N–M" header found.`)

  // A question block runs from its "Questions N-M" header until the next header
  // or until passage prose starts (a heading-list task sits before the passage).
  // The "…on Questions" instruction line itself is not a block.
  const lineIsBlockStart = lines.map(l => RE_LINE_BLOCK.test(l))
  const isNumbered = (i: number) => i < lines.length && RE_QNUM.test(lines[i])
  const isParagraph = (i: number) => i < lines.length && /^[A-I]\s+[A-Z]\S*\s/.test(lines[i]) && lines[i].length > 40
  const isLongProse = (i: number) => i < lines.length && lines[i].length > 60 && !isNumbered(i) && !RE_INSTRUCTION.test(lines[i])
  const startsProse = (i: number) => isParagraph(i) || (isLongProse(i) && isLongProse(i + 1))
  const startsPassage = (i: number) =>
    startsProse(i) || (lines[i].length <= 60 && !isNumbered(i) && !RE_INSTRUCTION.test(lines[i]) && !RE_ROMAN.test(lines[i]) && startsProse(i + 1))

  // Questions: numbered lines inside blocks, within the range, strictly increasing.
  const questions: ParsedQuestion[] = []
  const deferred: ParsedQuestion[] = []
  const questionLine = new Set<number>()
  let kind: QuestionKind = 'unknown'
  let current: ParsedQuestion | null = null
  let open = false
  let blockEnd = 0
  // A block header also moves the floor: "Questions 25 and 26" has no numbered
  // lines (its two answers are added after the scan), so 27 is still "next".
  let blockFloor = 0
  const lastNum = () => Math.max(current?.num ?? questions[questions.length - 1]?.num ?? (questionRange ? questionRange[0] - 1 : 0), blockFloor)
  const inRange = (n: number) => !questionRange || (n >= questionRange[0] && n <= questionRange[1])
  const accepts = (n: number) => inRange(n) && n > lastNum() && n - lastNum() <= 6
  const start = (num: number, k: QuestionKind, prompt: string, i: number) => {
    if (current) questions.push(current)
    current = { num, kind: k, prompt }
    questionLine.add(i)
  }

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i]
    const m = line.match(RE_QNUM)
    const num = m ? Number(m[1]) : NaN
    if (lineIsBlockStart[i]) {
      open = true
      const r = line.match(RE_LINE_BLOCK)
      blockEnd = r ? Number(r[2] ?? r[1]) : 0
      if (r) blockFloor = Math.max(blockFloor, Number(r[1]) - 1)
    }
    // A summary or notes task is itself prose, so a completion block stays
    // open until its last number has been found.
    else if (open && startsPassage(i) && !(isCompletion(kind) && lastNum() < blockEnd)) {
      open = false
      if (current) questions.push(current)
      current = null
    }
    if (!open) {
      // Long heading-list items can look like prose and close a block early;
      // the exact next question number on a short line reopens it.
      if (m && num === lastNum() + 1 && inRange(num) && line.length <= 120) open = true
      else continue
    }
    kind = kindFor(line, kind)
    if (lineIsBlockStart[i]) {
      if (current) questions.push(current)
      current = null
      continue
    }
    if (m && accepts(num)) {
      // Two-column item lists are read across by OCR: "14 Paragraph A 19 Paragraph G".
      const col = m[2].match(/^(.*?\S)\s+(\d{1,2})\s+((?:Paragraph|Section)\s+\S+)\s*$/)
      if (col && Number(col[2]) > num && inRange(Number(col[2]))) {
        deferred.push({ num: Number(col[2]), kind, prompt: col[3] })
        start(num, kind, col[1].trim(), i)
        continue
      }
      start(num, kind, m[2].trim(), i)
      // A summary line can carry the next gap too: "33 … his 34 …… of 52 hours".
      for (const x of m[2].matchAll(RE_GAP)) {
        const n = Number(x[1])
        if (n === lastNum() + 1 && inRange(n)) start(n, isCompletion(kind) ? kind : 'note_completion', line, i)
      }
      continue
    }
    // Gap-fill items numbered inside the line (notes, tables, summaries):
    // "used for 9 ………… and 10 ……", or a bare "12" in a table cell. Only the
    // exact next numbers are taken, so years and quantities are ignored. A
    // number followed by an answer blank is a strong signal, so it may skip
    // up to two numbers OCR lost in a table cell or notes (listening Part 1
    // often loses its first gaps), as long as it stays inside the block.
    const k = isCompletion(kind) ? kind : 'note_completion'
    const dotted = new Set([...line.matchAll(RE_GAP)].map(x => Number(x[1])))
    const bare = isCompletion(kind) ? [...line.matchAll(/(?:^|[\s|])(\d{1,2})(?=[\s|]|$)/g)].map(x => Number(x[1])) : []
    const inline = [...new Set([...dotted, ...bare])].sort((a, b) => a - b)
    let took = false
    for (const n of inline) {
      const step = n - lastNum()
      const gapSkip = dotted.has(n) && step <= 3 && (!blockEnd || n <= blockEnd)
      if ((step === 1 || (step >= 2 && gapSkip)) && inRange(n)) {
        start(n, k, line, i)
        took = true
      }
    }
    if (took) continue
    // The worked example of a matching task is not part of the last question.
    if (/^Example\b/i.test(line)) {
      if (current) questions.push(current)
      current = null
      // "Example Answer" / "Paragraph F vii" is task text, not passage prose.
      questionLine.add(i)
      if (i + 1 < lines.length && lines[i + 1].length <= 40) questionLine.add(i + 1)
      continue
    }
    // `current` is reassigned inside start(); TS cannot see that and narrows it to null.
    const cur = current as ParsedQuestion | null
    if (cur && !RE_INSTRUCTION.test(line) && !RE_ROMAN.test(line)) {
      // A bare number line takes its prompt from the next line.
      cur.prompt = (cur.prompt ? cur.prompt + ' ' : '') + line
      questionLine.add(i)
    }
  }
  if (current) questions.push(current)
  for (const d of deferred) {
    if (!questions.some(q => q.num === d.num)) questions.push(d)
  }
  questions.sort((x, y) => x.num - y.num)
  // OCR reads a capital I in "Paragraph I" as a bar.
  for (const q of questions) q.prompt = q.prompt.replace(/\b(Paragraph|Section)\s+[|l1]\s*$/, '$1 I')

  // In tables and notes OCR often drops the small number printed in a cell, or
  // reads the cells out of order. When a completion block ("Questions 4-7",
  // "Complete the table below") is missing numbers, they are added as blank
  // items so the numbering and the answer key still line up.
  const filled: number[] = []
  lines.forEach((l, i) => {
    if (!lineIsBlockStart[i]) return
    const r = l.match(RE_LINE_BLOCK)
    if (!r) return
    const [a, b] = [Number(r[1]), Number(r[2] ?? r[1])]
    let blockKind: QuestionKind = 'unknown'
    for (let j = i + 1; j < Math.min(lines.length, i + 6) && !lineIsBlockStart[j]; j++) blockKind = kindFor(lines[j], blockKind)
    // "Questions 10 and 11 — Choose TWO letters": one question sentence, two answers;
    // "Question 26 — Choose the correct letter": one unnumbered question.
    const chooseMany = lines.slice(i + 1, i + 4).some(x => /choose\s+(?:TWO|THREE)\s+letters/i.test(x))
    if (chooseMany && b - a <= 2) {
      // OCR noise such as "12 i" must not stand in for a choose-TWO answer.
      for (let qi = questions.length - 1; qi >= 0; qi--) {
        if (questions[qi].num >= a && questions[qi].num <= b) questions.splice(qi, 1)
      }
    }
    if (/\band\b/i.test(r[0]) || a === b || chooseMany || (blockKind === 'mcq' && b - a <= 2 && !questions.some(q => q.num >= a && q.num <= b))) {
      let ask = ''
      for (let j = i + 1; j < lines.length && !lineIsBlockStart[j] && !ask; j++) {
        if (!/\?\s*$/.test(lines[j])) continue
        // The question may wrap: walk back to where the instructions end.
        let k = j
        while (k - 1 > i && !lineIsBlockStart[k - 1] && !RE_INSTRUCTION.test(lines[k - 1]) && !/[.:]\s*$/.test(lines[k - 1])) k--
        // …followed by its options "A …", "B …", like numbered MCQs carry them.
        let e = j + 1
        while (e < lines.length && !lineIsBlockStart[e] && /^[A-G]\s+\S/.test(lines[e])) e++
        ask = lines.slice(k, e).join(' ')
      }
      for (let n = a; n <= b; n++) {
        if (inRange(n) && !questions.some(q => q.num === n)) questions.push({ num: n, kind: 'mcq', prompt: ask })
      }
      questions.sort((x, y) => x.num - y.num)
      return
    }
    if (!isCompletion(blockKind) || b < a || b - a > 12) return
    for (let n = a; n <= b; n++) {
      if (inRange(n) && !questions.some(q => q.num === n)) {
        questions.push({ num: n, kind: blockKind, prompt: '' })
        filled.push(n)
      }
    }
  })
  if (filled.length) {
    questions.sort((x, y) => x.num - y.num)
    warnings.push(`Part ${partNum}: OCR could not read question ${filled.join(', ')} in a table or notes — added as blank items, check them against the PDF.`)
  }

  if (questionRange) {
    const expected = questionRange[1] - questionRange[0] + 1
    if (questions.length !== expected) {
      const got = new Set(questions.map(q => q.num))
      const missing: number[] = []
      for (let n = questionRange[0]; n <= questionRange[1]; n++) if (!got.has(n)) missing.push(n)
      warnings.push(`Part ${partNum}: found ${questions.length} of ${expected} questions${missing.length ? ` (missing ${missing.join(', ')})` : ''}.`)
    }
  }

  // Passage: the longest run of prose lines (not headers, instructions,
  // question lines or heading-list items). Handles heading lists that sit
  // before the passage.
  // Heading-list items are the roman-numbered lines right after "List of
  // Headings". Elsewhere a leading "i" is OCR noise from a page border
  // ("i parts of India…") and the line is still prose.
  const headingItem = new Set<number>()
  lines.forEach((l, i) => {
    if (!/^list\s+of\s+headings/i.test(l)) return
    for (let j = i + 1; j < lines.length && (RE_ROMAN.test(lines[j]) || RE_QNUM.test(lines[j]) || /^(?:Example|Paragraph|Section)\b/i.test(lines[j])); j++) {
      headingItem.add(j)
    }
  })
  const isProse = (i: number) =>
    !questionLine.has(i) &&
    !lineIsBlockStart[i] &&
    !RE_INSTRUCTION.test(lines[i]) &&
    !headingItem.has(i) &&
    !RE_PART_LINE.test('\n' + lines[i])
  let best: [number, number] = [0, 0]
  let runStart = -1
  let runChars = 0
  let bestChars = 0
  for (let i = 0; i <= lines.length; i++) {
    if (i < lines.length && isProse(i)) {
      if (runStart < 0) { runStart = i; runChars = 0 }
      runChars += lines[i].length
    } else if (runStart >= 0) {
      if (runChars > bestChars) { bestChars = runChars; best = [runStart, i] }
      runStart = -1
    }
  }
  const passageLines = lines.slice(best[0], best[1])
  // The first short line of the passage is usually its title.
  // Cambridge prints the title right after "…based on Reading Passage 1 below.";
  // in two-column pages OCR mixes the columns, so that line is the safer source.
  // Lines of border dots and stamps ("i . . . i", "= .") are skipped.
  const below = lines.findIndex(l => /passage\s+\d+\s+below\.?\s*$/i.test(l))
  let afterBelow: string | undefined
  for (let j = below + 1; below >= 0 && j < Math.min(lines.length, below + 4); j++) {
    if ((lines[j].match(/[A-Za-z]/g) ?? []).length >= 3) { afterBelow = lines[j]; break }
  }
  // Listening has no passage: its title is the heading of the first form,
  // notes or table ("Transport survey"). OCR noise falls back to "Part N".
  const looksLikeTitle = (l: string) => {
    const letters = (l.match(/[A-Za-z]/g) ?? []).length
    return l.length >= 4 && l.length <= 50 && letters >= 4 && letters / l.replace(/\s/g, '').length >= 0.8 &&
      !/[\d:?|…]|\.{2,}/.test(l) && !RE_INSTRUCTION.test(l) && !/^(?:[A-H]\s|Example\b|(?:Which|What|Why|How|When|Where|Who)\b)/.test(l)
  }
  const titleLine = listening
    ? lines.slice(0, 12).find(looksLikeTitle)
    : afterBelow && afterBelow.length <= 80 && !RE_INSTRUCTION.test(afterBelow) && !RE_QNUM.test(afterBelow)
      ? afterBelow
      : passageLines[0] && passageLines[0].length <= 70 ? passageLines[0] : undefined
  const title = (titleLine ?? `Part ${partNum}`)
    .replace(/^[^\w"'“]+/, '')
    .replace(/[\s:;|~=¢]+$/, '')
    .trim() || `Part ${partNum}`

  return {
    partNum,
    title,
    intro: partRange?.[0] ?? blockHeaders[0]?.[0]?.trim(),
    passage: passageLines.join('\n').trim(),
    questionRange,
    questions,
  }
}
