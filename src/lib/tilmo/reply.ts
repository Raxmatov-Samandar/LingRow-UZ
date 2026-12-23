// Tilmo'ning og'zaki javobi: o'quvchi gapirgandan keyin nima deyish kerakligini AI'siz tanlaydi (inglizcha, qisqa gaplar).
import type { Fix, Rule } from './grammar'

export interface Heard { /** Nutq matni; aniqlab bo'lmasa null. */ text: string | null; seconds: number; /** Ovoz chiqqan soniyalar. */ voiced: number; /** 0,8 soniyadan uzun to'xtashlar. */ pauses: number }
export interface Next { q: string; intro?: string }
export interface Reply { kind: 'silent' | 'short' | 'full'; /** Ovoz chiqarib aytiladigan gaplar. */ say: string[]; /** Shu gapdan boshlab keyingi savol. */ nextAt: number; fixes: Fix[]; words: number }
export interface ReplyAsk {
  question: string; next?: Next; part: 1 | 2 | 3; turn: number
  /** Shu savolga ikkinchi urinish: qisqa bo'lsa ham keyingisiga o'tiladi. */ again?: boolean
  touch?: boolean
  check?: (sentence: string) => { fixed: string; fixes: Fix[] }
  /** Artiklsiz aytsa bo'ladigan ot: ko'plik (books) yoki sanalmaydigan (music). */
  isTopic?: (word: string) => boolean
}

/** Nutqni matnga aylantirishda tinish belgi va imlo yo'q — bu qoidalar og'zaki javobga qo'llanmaydi. */
const WRITTEN: Rule[] = ['spelling', 'apostrophe', 'country', 'order']
const FACT = /full name|your name|where are you from|where do you (?:live|come from)|how old|house or|(?:student|study) or (?:do you )?work|work or (?:are you|do you|study)/i
const PLAIN = new Set('thing things people time times way ways lot lots kind kinds place places day days year years bit something anything everything nothing someone person example reason question answer part number point moment life man woman yeah okay sure name home house school work year week month city country years weeks months hours minutes'.split(' '))
const BETTER: Record<string, string> = { good: 'excellent', nice: 'pleasant', bad: 'terrible', big: 'huge', small: 'tiny', happy: 'delighted', important: 'essential', beautiful: 'stunning', interesting: 'fascinating', difficult: 'challenging', easy: 'simple' }
const pick = <T,>(list: T[], n: number) => list[((n % list.length) + list.length) % list.length]
export const plainQuestion = (q: string) => q.replace(/\[?\s*why\s*\/\s*why not\s*\??\s*\]?/gi, 'Why, or why not?').replace(/[[\]]/g, '').replace(/\s*\/\s*/g, ' or ').replace(/\s+/g, ' ').trim()

/** Tuzatilgan so'zni atrofidagi so'zlar bilan aytish: "doesn't" emas, "she doesn't like coffee". */
function around(fixed: string, to: string): string {
  const all = fixed.replace(/[.!?]+$/, '').split(/\s+/), want = to.toLowerCase().split(/\s+/)
  const at = all.findIndex((_, i) => want.every((w, k) => all[i + k]?.toLowerCase().replace(/[^\w']/g, '') === w.replace(/[^\w']/g, '')))
  const cut = at < 0 ? all.slice(0, 8) : all.slice(at < 5 ? 0 : at - 2, at + want.length + 4)
  const stop = cut.findIndex((w, i) => i > Math.max(1, at < 5 ? at : 2) && /^(?:because|and|but|so)$/i.test(w))
  if (stop > 0) cut.length = stop
  while (cut.length > 2 && LOOSE.test(cut.at(-1)!) && !want.includes(cut.at(-1)!.toLowerCase())) cut.pop()
  while (cut.length > 2 && /^(?:and|but|because|so|then)$/i.test(cut[0])) cut.shift()
  return cut.join(' ')
}
/** Aytilgan ibora shu so'zlar bilan tugamasin. */
const LOOSE = /^(?:in|on|at|to|of|with|for|from|by|about|my|your|his|her|our|their|the|a|an|and|but|or|so|because|if|when|that|it|i|we|they|he|she|is|are|very|more)$/i

/** Nutq matnida tinish belgi yo'q: gap bog'lovchi va egadan oldin bo'linadi, aks holda bir gapdagi zamon boshqasiga o'tib ketadi. */
const WHO = "(?:i|i'm|he|she|it|it's|we|they|you|there|people|my|the|this|these|everyone)"
const CLAUSE = new RegExp(`\\s+(?=(?:and|but|because|so|then)\\s+${WHO}\\b)|\\s+(?=(?:yesterday|today|now|then|last \\w+)\\s+${WHO}\\b)|\\s+(?=there (?:is|are|was|were)\\b)`, 'i')
const clauses = (text: string) => text.split(/[.!?\n]+/).flatMap(s => s.trim().split(CLAUSE)).map(s => s.trim()).filter(s => s.split(/\s+/).length > 2)

/** O'tgan zamon tuzatmasi faqat vaqt so'zi fe'lga yaqin bo'lsa ishonchli: uzun nutqda u boshqa gapniki bo'lishi mumkin. */
function trusted(fix: Fix, clause: string, text: string): boolean {
  if (fix.rule === 'agrS' && /\b(?:yesterday|ago|last (?:year|week|month|night|summer|winter))\b/i.test(text)) return false   // aslida o'tgan zamon kerak
  if (fix.rule !== 'pastTime' && fix.rule !== 'perfectTime') return true
  const w = clause.toLowerCase().split(/\s+/), at = w.indexOf(fix.from.toLowerCase().split(' ').at(-1)!), when = w.findIndex((x, i) => /^(?:yesterday|ago)$/.test(x) || (x === 'last' && /^(?:year|week|month|night|summer|winter|monday|friday|sunday|saturday)$/.test(w[i + 1] ?? '')) || /^(?:19|20)\d\d$/.test(x))
  return at >= 0 && when >= 0 && (when < at ? at - when <= 3 : when - at <= 7) && !w.slice(at + 1, Math.max(at + 1, when)).some(x => /^(?:he|she|we|they|i|was|were|did|went|had|\w{3,}ed)$/.test(x))
}

export function composeReply(heard: Heard, ask: ReplyAsk): Reply {
  const text = heard.text?.trim() || null, words = text ? text.split(/\s+/).length : 0, seconds = Math.round(heard.voiced), low = ` ${text?.toLowerCase() ?? ''} `
  const hold = ask.touch ? 'Hold the button while you speak.' : 'Hold the space bar while you speak.'
  if (!text && heard.voiced < .6) return { kind: 'silent', say: ["Sorry, I can't hear you.", hold], nextAt: -1, fixes: [], words: 0 }

  const seen = new Set<string>()
  const found = ask.check ? clauses(text ?? '').flatMap(s => { const c = ask.check!(s), sure = c.fixes.filter(f => !WRITTEN.includes(f.rule) && trusted(f, s, text ?? '')); return sure.map(fix => ({ fix, fixed: c.fixed, clean: sure.length === c.fixes.length })) }).filter(({ fix }) => { const k = `${fix.from}>${fix.to}`; return !seen.has(k) && !!seen.add(k) }) : []
  const fixes = found.map(f => f.fix), told = found.find(f => f.clean), say: string[] = []
  const least = FACT.test(ask.question) ? 1 : ask.part === 1 ? 9 : ask.part === 2 ? 60 : 16
  const short = text ? words < least : heard.voiced < least / 2.4

  if (short && !ask.again && ask.part !== 2) {
    say.push(pick(['Okay.', 'I see.', 'Good start.'], ask.turn))
    if (told) say.push(`Say: ${around(told.fixed, told.fix.to)}.`)
    say.push(pick(['Can you tell me more?', 'Can you say a little more?', 'Please give me a longer answer.'], ask.turn), pick(['Why do you think so?', 'Give me one reason, or an example.', 'Start with: because.'], ask.turn))
    return { kind: 'short', say, nextAt: -1, fixes, words }
  }

  const asked = new Set(ask.question.toLowerCase().match(/[a-z']+/g))
  const topic = ask.isTopic && [...new Set(low.match(/[a-z]{4,}/g) ?? [])].find(w => !asked.has(w) && !asked.has(w.replace(/s$/, '')) && !PLAIN.has(w) && !fixes.some(f => f.from.toLowerCase().includes(w)) && ask.isTopic!(w))
  say.push(pick(['Thank you.', 'Great, thank you.', 'Good.', 'Interesting.'], ask.turn))
  if (topic && ask.part !== 2) say.push(pick([`You told me about ${topic}.`, `I heard about ${topic}.`, `You mentioned ${topic}.`], ask.turn))
  if (told) say.push(`${pick(['One small correction.', 'Just one thing.', "Let's fix one thing."], ask.turn)} Say: ${around(told.fixed, told.fix.to)}.`)

  // bittadan ortiq maslahat berilmaydi: eng foydalisi
  const because = /\b(?:because|so that|that's why|the reason|as a result|due to)\b/.test(low), example = /\b(?:for example|for instance|such as|like when)\b/.test(low)
  const dull = Object.keys(BETTER).find(w => (low.match(new RegExp(`\\b${w}\\b`, 'g'))?.length ?? 0) >= 2)
  const pace = text && heard.voiced > 4 ? words / heard.voiced * 60 : null
  if (ask.part === 2 && heard.seconds < 75) say.push(`You spoke for ${Math.round(heard.seconds)} seconds. Try to reach two minutes: cover every point on the card.`)
  else if (heard.pauses >= 3) say.push(`You stopped ${heard.pauses} times. Use a phrase like: let me think.`)
  else if (dull) say.push(`You used the word ${dull} more than once. Try ${BETTER[dull]}.`)
  else if (text && !because && words > 3 && !FACT.test(ask.question)) say.push('Next time, give a reason with because.')
  else if (text && !example && ask.part === 3) say.push('Support your idea with an example.')
  else if (pace && pace < 85) say.push('Try to speak a little faster.')
  else if (because && example) say.push('You gave a reason and an example. Very good.')
  else if (because) say.push('Good, you gave a reason.')
  else if (!text) say.push(`You spoke for ${seconds} seconds.`)

  const nextAt = say.length
  if (ask.next) { if (ask.next.intro) say.push(ask.next.intro); say.push(plainQuestion(ask.next.q)) }
  else if (ask.part !== 2) say.push('That was the last question. Well done!')
  else say.push('Well done!')
  return { kind: 'full', say, nextAt: ask.next ? nextAt : -1, fixes, words }
}
