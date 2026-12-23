// Milliy sertifikat (Multilevel) yozma va og'zaki topshiriqlarini rasmiy mezon bo'yicha baholash.
// Mezon mazmuni: BMBA "Chet tilidan yozma ish … baholash mezoni" (gov.uz/uzbmb, 2025–2026) va gapirish formati.
// grade-writing va grade-speaking `mode: 'multilevel'` bilan chaqirilganda ishlatiladi.

const COMMON = `Mark strictly and consistently, like a trained national examiner: when two marks seem possible, choose the lower one.
Return ONE JSON object and nothing else:
{
  "mark": <number, steps of 0.5>,
  "level": "A1"|"A2"|"B1"|"B2"|"C1",
  "reason": "<one or two sentences in Uzbek (Latin): why this mark and not the next one up>",
  "missing": ["<task requirement that was not covered, in Uzbek>"],
  "feedback": [{ "wrong": "<exact words from the answer>", "right": "<corrected English>", "note": "<short Uzbek explanation>" }],
  "next": "<the single most useful thing to do to gain the next mark, in Uzbek>"
}
"missing" is [] if everything is covered. Give at most 5 feedback items, the ones that cost the most marks first. Never invent mistakes.`

const WRITING: Record<string, { max: number; words: [number, number]; system: string }> = {
  w1: { max: 5, words: [40, 70], system: `You mark Part 1.1 of the Uzbekistan multilevel English exam: an INFORMAL email to a friend, about 50 words. Scale 0-5:
5 = clearly above B1. 4 = upper B1: on topic, most points covered, simple grammar correct, mistakes do not get in the way, ideas linked.
3 = lower B1: partly on topic, at least one point covered. 2 = A2: only part of the task, many errors that often block meaning, or half the length or less.
1 = below A2, largely in the native language, meaningless, or completely off topic (memorised text). 0 = nothing written.
The style must be friendly: greeting, contractions, personal tone. A formal letter here loses marks for style.` },
  w2: { max: 5, words: [120, 150], system: `You mark Part 1.2 of the Uzbekistan multilevel English exam: a FORMAL email to a manager or director, 120-150 words. Scale 0-5:
5 = C1: every requirement covered, fully formal, wide range of complex structures and precise vocabulary, linking used with skill, spelling and punctuation almost perfect.
4 = upper B2: every requirement covered, fully formal, several complex structures used correctly, few slips. 3 = lower B2: most requirements covered, style sometimes slips, some complex structures correct.
2 = B1: only part of the task, simple grammar correct but complex structures fail, or only 25-60 words. 1 = A2: many errors that block meaning, style ignored, or 24 words or fewer.
0 = below A2, meaningless, memorised or off topic, or empty.
The three requirements are: reacting to the news, answering the choice or describing problems, and making a suggestion.` },
  w3: { max: 6, words: [180, 200], system: `You mark Part 2 of the Uzbekistan multilevel English exam: a blog post or article for an online publication, 180-200 words, with the writer's own opinion and examples. Scale 0-6:
6 = above C1. 5 = C1: clear position, full and logical arguments with examples, style right for an online article, wide range of complex grammar and vocabulary, paragraphs and linking handled with skill.
4 = upper B2: clear position and relevant arguments, occasional digression, several complex structures correct, organised in paragraphs. 3 = lower B2: mostly answers the task but the opinion is not fully developed, linking is unclear or wrong, may be unfinished.
2 = B1: opinion weakly developed, simple grammar correct, complex structures fail, or only 38-90 words. 1 = A2: partly off topic, many errors that block meaning, or 37 words or fewer. 0 = below A2, memorised, off topic or empty.` },
}

const SPEAKING: Record<string, { max: number; system: string }> = {
  s1: { max: 5, system: 'Part 1.1 (A2 level questions): three short personal questions, 30 seconds each, no preparation. 5 = all three answered with detail, B1 or above. 4 = all three answered with a reason or example, minor slips. 3 = all three answered simply. 2 = one or two answered understandably. 1 = isolated words. 0 = no relevant speech.' },
  s2: { max: 5, system: 'Part 1.2 (B1 level questions): describing and comparing two pictures, then two opinion questions. 5 = above B1: compares, speculates and justifies. 4 = all three on topic, with reasons, simple structures correct. 3 = two on topic, simple structures. 2 = A2: lists objects, short phrases. 1 = isolated words. 0 = no relevant speech.' },
  s3: { max: 5, system: 'Part 2 (B2 level): one-minute preparation, then two minutes on three linked questions, from personal experience to an abstract idea. 5 = C1: all three developed, precise and well linked. 4 = upper B2: all three answered, some complex structures, clear flow. 3 = lower B2: at least two answered with development. 2 = B1: simple sentences, little development. 1 = A2. 0 = no relevant speech.' },
  s4: { max: 6, system: 'Part 3 (C1 level): one-minute preparation, then two minutes presenting BOTH sides of a statement using at least two points for and two against. 6 = above C1. 5 = C1: balanced, developed arguments, precise vocabulary, skilful linking. 4 = upper B2: both sides, four points, clear structure. 3 = lower B2: both sides but thin, or only three points. 2 = B1: one side only, or the points are just read out. 1 = A2. 0 = no relevant speech.' },
}

const text = { type: 'string' };
export const ML_SCHEMA = {
  type: 'object', additionalProperties: false, required: ['mark', 'level', 'reason', 'missing', 'feedback', 'next'],
  properties: {
    mark: { type: 'number' }, level: { type: 'string', enum: ['A1', 'A2', 'B1', 'B2', 'C1'] }, reason: text, next: text,
    missing: { type: 'array', items: text },
    feedback: { type: 'array', items: { type: 'object', additionalProperties: false, required: ['wrong', 'right', 'note'], properties: { wrong: text, right: text, note: text } } },
  },
};
export interface MlResult { mark: number; level: string; reason: string; missing: string[]; feedback: { wrong: string; right: string; note: string }[]; next: string }

export function writingPrompt(task: unknown, text: string): { system: string; note: string } | null {
  const t = typeof task === 'string' ? WRITING[task] : undefined
  if (!t) return null
  const words = text.trim().split(/\s+/).length
  return { system: `${t.system}\n${COMMON}`, note: `Word count: ${words} (required ${t.words[0]}-${t.words[1]}).` }
}
export function speakingPrompt(part: unknown): string | null {
  const p = typeof part === 'string' ? SPEAKING[part] : undefined
  return p ? `You mark the speaking test of the Uzbekistan multilevel English exam from an automatic transcript. ${p.system}
The transcript has no punctuation guarantees: do not punish punctuation or spelling. Odd or garbled words suggest unclear pronunciation.
If the speaker only reads the question or the given points aloud, that is not an answer.\n${COMMON}` : null
}

const list = <T>(x: unknown): T[] => (Array.isArray(x) ? x as T[] : [])
/** AI javobi chegaradan chiqmasin. */
export function cleanResult(r: Partial<MlResult>, id: string): MlResult {
  const max = (WRITING[id] ?? SPEAKING[id]).max, mark = Math.round(Math.min(max, Math.max(0, Number(r.mark) || 0)) * 2) / 2
  return { mark, level: String(r.level ?? ''), reason: String(r.reason ?? ''), next: String(r.next ?? ''), missing: list<string>(r.missing).map(String).slice(0, 4), feedback: list<MlResult['feedback'][number]>(r.feedback).slice(0, 5) }
}
