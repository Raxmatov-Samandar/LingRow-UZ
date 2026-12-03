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
/** Same, without the global flag — safe for .test() (a /g regex keeps lastIndex). */
const RE_PART_LINE = new RegExp(RE_PART.source, 'i')
/** "You should spend about 20 minutes on Questions 1-13" — the part's full range. */
const RE_PART_RANGE = /on\s+Questions?\s+(\d{1,2})\s*(?:[–—\-]|to)\s*(\d{1,2})/i
/** A question block header standing at the start of a line: "Questions 14-21". */
const RE_BLOCK_START = /(?:^|\n)[^\S\n]*Questions?\s+(\d{1,2})\s*(?:[–—\-]|to)\s*(\d{1,2})[^\n]*/gi
/** Any "Questions N-M" (fallback when the part has no "on Questions" instruction). */
const RE_ANY_RANGE = /Questions?\s+(\d{1,2})\s*(?:[–—\-]|to)\s*(\d{1,2})/i
/** A numbered question line: "14 Paragraph A", "7. The…", or a bare "9" on its own line. */
const RE_QNUM = /^[^\w(]{0,2}(\d{1,2})(?:[.)]\s*|\s+|$)(.*)$/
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

function isolateSkillZone(text: string, skill: Skill, testIndex: number): { zone: string; found: boolean } {
  const matches = [...text.matchAll(RE_SKILL_HEADING)]
  const headings = matches.filter(m => m[1].toUpperCase() === skill)
  const target = headings[testIndex - 1]
  if (!target || target.index === undefined) return { zone: text, found: false }

  const start = target.index + target[0].length
  const next = matches.find(m => m[1].toUpperCase() !== skill && (m.index ?? 0) > target.index!)
  const end = next?.index ?? text.length
  return { zone: text.slice(start, end), found: true }
}

/** Shared by Reading and Listening: zone isolation + part splitting.
 *  Listening has no real passage, so `passage` holds the instructions and
 *  `answers` stays empty (no printed answer key to extract). */
function parseCambridgeSkill(extraction: ParserInput, skill: Skill, testIndex = 1): ParsedTest {
  const warnings: string[] = []
  const fullText = extraction.fullText
    .replace(/\r\n/g, '\n')
    .replace(/[ \t]+\n/g, '\n')

  const { zone, found } = isolateSkillZone(fullText, skill, testIndex)
  if (!found) {
    warnings.push(`Could not find a "${skill}" heading for Test ${testIndex} — scanning the whole document instead (other skills' text may leak into the parsed parts).`)
  }

  const parts: ParsedPart[] = []
  const chunks = splitParts(zone)
  if (chunks.length === 0) {
    warnings.push('No SECTION/PART markers found — falling back to single block.')
    parts.push(rawPart(1, zone))
  } else {
    for (const { num, text } of chunks) parts.push(parsePart(num, text, warnings))
  }

  return {
    source: detectSource(fullText),
    module: detectModule(fullText, zone),
    parts,
    warnings,
  }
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
  const matches = [...text.matchAll(RE_PART)]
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

function kindFor(line: string, current: QuestionKind): QuestionKind {
  if (/true\s*\/?\s*false\s*\/?\s*not\s*given|yes\s*\/?\s*no\s*\/?\s*not\s*given|statements\s+agree\s+with|views\s+of\s+the\s+writer|claims\s+of\s+the\s+writer|^TRUE\s+if\b/i.test(line)) return 'tfng'
  if (/choose\s+the\s+correct\s+letter/i.test(line)) return 'mcq'
  if (/list\s+of\s+headings|correct\s+heading/i.test(line)) return 'heading_match'
  if (/which\s+paragraph\s+contains|match\s+each/i.test(line)) return 'paragraph_match'
  if (/complete\s+the\s+table/i.test(line)) return 'table_completion'
  if (/complete\s+the\s+summary/i.test(line)) return 'summary_completion'
  if (/complete\s+the\s+(notes|sentences|flow|diagram)|no\s+more\s+than\s+\w+\s+words?|one\s+word\s+only/i.test(line)) return 'note_completion'
  return current
}

function parsePart(partNum: number, chunk: string, warnings: string[]): ParsedPart {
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
  const lineIsBlockStart = lines.map(l => /^Questions?\s+\d{1,2}\s*(?:[–—\-]|to)\s*\d{1,2}/i.test(l))
  const isNumbered = (i: number) => i < lines.length && RE_QNUM.test(lines[i])
  const isParagraph = (i: number) => i < lines.length && /^[A-I]\s+[A-Z]\S*\s/.test(lines[i]) && lines[i].length > 40
  const isLongProse = (i: number) => i < lines.length && lines[i].length > 60 && !isNumbered(i) && !RE_INSTRUCTION.test(lines[i])
  const startsProse = (i: number) => isParagraph(i) || (isLongProse(i) && isLongProse(i + 1))
  const startsPassage = (i: number) =>
    startsProse(i) || (lines[i].length <= 60 && !isNumbered(i) && !RE_INSTRUCTION.test(lines[i]) && !RE_ROMAN.test(lines[i]) && startsProse(i + 1))

  // Questions: numbered lines inside blocks, within the range, strictly increasing.
  const questions: ParsedQuestion[] = []
  const questionLine = new Set<number>()
  let kind: QuestionKind = 'unknown'
  let current: ParsedQuestion | null = null
  let open = false
  const lastNum = () => current?.num ?? questions[questions.length - 1]?.num ?? (questionRange ? questionRange[0] - 1 : 0)
  const inRange = (n: number) => !questionRange || (n >= questionRange[0] && n <= questionRange[1])
  const accepts = (n: number) => inRange(n) && n > lastNum() && n - lastNum() <= 6
  const start = (num: number, k: QuestionKind, prompt: string, i: number) => {
    if (current) questions.push(current)
    current = { num, kind: k, prompt }
    questionLine.add(i)
  }
  const isCompletion = (k: QuestionKind) => k === 'note_completion' || k === 'table_completion' || k === 'summary_completion'

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i]
    const m = line.match(RE_QNUM)
    const num = m ? Number(m[1]) : NaN
    if (lineIsBlockStart[i]) open = true
    else if (open && startsPassage(i)) {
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
      start(num, kind, m[2].trim(), i)
      continue
    }
    // Gap-fill items numbered inside the line (notes, tables, summaries):
    // "used for 9 ………… and 10 ……", or a bare "12" in a table cell. Only the
    // exact next numbers are taken, so years and quantities are ignored.
    const k = isCompletion(kind) ? kind : 'note_completion'
    const dotted = [...line.matchAll(/(?:^|[\s|(])(\d{1,2})\s*[.…_·]{2,}/g)].map(x => Number(x[1]))
    const bare = isCompletion(kind) ? [...line.matchAll(/(?:^|[\s|])(\d{1,2})(?=[\s|]|$)/g)].map(x => Number(x[1])) : []
    const inline = [...new Set([...dotted, ...bare])].sort((a, b) => a - b)
    let took = false
    for (const n of inline) {
      if (n === lastNum() + 1 && inRange(n)) {
        start(n, k, line, i)
        took = true
      }
    }
    if (took) continue
    // `current` is reassigned inside start(); TS cannot see that and narrows it to null.
    const cur = current as ParsedQuestion | null
    if (cur && !RE_INSTRUCTION.test(line) && !RE_ROMAN.test(line)) {
      // A bare number line takes its prompt from the next line.
      cur.prompt = (cur.prompt ? cur.prompt + ' ' : '') + line
      questionLine.add(i)
    }
  }
  if (current) questions.push(current)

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
  const isProse = (i: number) =>
    !questionLine.has(i) &&
    !lineIsBlockStart[i] &&
    !RE_INSTRUCTION.test(lines[i]) &&
    !RE_ROMAN.test(lines[i]) &&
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
  const titleLine = passageLines[0] && passageLines[0].length <= 70 ? passageLines[0] : undefined
  const title = (titleLine ?? `Part ${partNum}`).replace(/^[^\w"'“]+/, '').trim() || `Part ${partNum}`

  return {
    partNum,
    title,
    intro: partRange?.[0] ?? blockHeaders[0]?.[0]?.trim(),
    passage: passageLines.join('\n').trim(),
    questionRange,
    questions,
  }
}
