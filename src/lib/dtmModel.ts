// DTM: mavzular modeli va ball prognozi. Hamma DTM testi (dars, kunlik, mock, maktab tarixi, o'tgan yillar) javobni shu
// yerga yozadi: savolning o'z tarixi `#dtm:…`, mavzusi `#skill:dtm-…`. Ingliz tili modeli bilan bitta hisob (lib/skills.ts).
import data from '@/data/path/dtm.json'
import type { DtmSubject } from '@/data/dtm/bank'
import { HISTORY_TOPICS } from '@/data/dtm/history'
import { itemKey, remember, type History } from '@/lib/adaptive'
import { rightChance, sure } from '@/lib/forecast'
import { learn, skillKey, skillNow, weakSpots } from '@/lib/skills'

export interface DtmAnswer { id: string; topic?: string; ok: boolean; options?: number }
/** `topic` — masalan `math-12`, `english-grammar`, `school-5-1`. */
export function learnDtm(answers: DtmAnswer[]) {
  remember(Object.fromEntries(answers.map(a => [itemKey('dtm', a.id), a.ok])))
  learn(answers.flatMap(a => (a.topic ? [{ lesson: `dtm-${a.topic}`, ok: a.ok, guess: 1 / (a.options ?? 4), item: itemKey('dtm', a.id) }] : [])))
}

type Topic = [n: number, id: string, title: string]
const INDEX = data as unknown as { math: { topics: Topic[] }[]; english: string[]; native: string[]; history: { id: string; topics: Topic[] }[] }

export interface TopicInfo { subject: DtmSubject; to: string; title?: string; titleKey?: string }
const INFO = new Map<string, TopicInfo>([
  ...INDEX.math.flatMap(s => s.topics.map(([n, id, title]): [string, TopicInfo] => [id, { subject: 'math', to: `/dtm/math/${n}`, title }])),
  ...INDEX.english.map((id): [string, TopicInfo] => [`english-${id}`, { subject: 'english', to: `/dtm/english/${id}`, titleKey: `dtm.english.t.${id}` }]),
  ...INDEX.native.map((id): [string, TopicInfo] => [`native-${id}`, { subject: 'native', to: `/dtm/native/${id}`, titleKey: `dtm.native.t.${id}` }]),
  ...HISTORY_TOPICS.map((id): [string, TopicInfo] => [`history-${id}`, { subject: 'history', to: `/dtm/history/test?topic=${id}`, titleKey: `dtm.history.t.${id}` }]),
  ...INDEX.history.flatMap(b => b.topics.map(([n, id, title]): [string, TopicInfo] => [`school-${id}`, { subject: 'history', to: `/dtm/history/school/${b.id}/${n}`, title }])),
])
export const topicInfo = (topic: string) => INFO.get(topic)
/** Imtihon dasturidagi mavzular: ishlanmaganlari ham hisobga kiradi. Darslik mavzulari qo'shimcha ma'lumot beradi. */
const SYLLABUS: Record<DtmSubject, string[]> = {
  math: INDEX.math.flatMap(s => s.topics.map(tp => tp[1])),
  english: INDEX.english.map(id => `english-${id}`),
  native: INDEX.native.map(id => `native-${id}`),
  history: HISTORY_TOPICS.map(id => `history-${id}`),
}

export const weakDtm = (history: History, now = Date.now()) =>
  weakSpots(history, now, l => l.startsWith('dtm-')).flatMap(w => {
    const topic = w.lesson.slice(4), info = INFO.get(topic)
    return info ? [{ ...info, topic, known: w.known }] : []
  })

/** Kunlik mashqda zaif mavzu savoli ko'proq chiqishi uchun ko'paytuvchi. */
export function topicBoost(history: History, topic: string | undefined, now = Date.now()): number {
  const m = topic ? history[skillKey(`dtm-${topic}`)] : undefined
  return m ? 1.6 - skillNow(m, now) : 1
}

/** Hali ishlanmagan mavzuni bilish ehtimoli: hech narsa o'rganmagan abituriyent ~66 ball (tasodifiy javob 47 ball beradi). */
const UNSEEN = 0.15
const subjectOf = (topic: string): DtmSubject | undefined =>
  INFO.get(topic)?.subject ?? (['math', 'english', 'native', 'history'] as const).find(s => topic === `${s}-past` || topic === `${s}-mixed`)

export interface DtmPart { subject: DtmSubject; block: 'core' | 'first' | 'second'; questions: number; points: number; known: number; expected: number }
export interface DtmForecast { low: number; high: number; expected: number; max: number; parts: DtmPart[]; seen: number; reliable: boolean }

/** To'liq imtihon (90 savol, 189 ball) prognozi: majburiy blok 3 × 10 × 1,1; 1-fan 30 × 3,1; 2-fan 30 × 2,1. */
export function dtmForecast(history: History, first: DtmSubject, second: DtmSubject, now = Date.now()): DtmForecast {
  const seen: Record<DtmSubject, number[]> = { math: [], english: [], native: [], history: [] }
  let topics = 0
  for (const [k, m] of Object.entries(history)) {
    if (!k.startsWith('#skill:dtm-')) continue
    const subject = subjectOf(k.slice(11))
    if (!subject) continue
    seen[subject].push(sure(skillNow(m, now)))
    topics++
  }
  const covered = (s: DtmSubject) => SYLLABUS[s].filter(tp => history[skillKey(`dtm-${tp}`)]).length / SYLLABUS[s].length
  const known = (s: DtmSubject) => {
    const general = seen[s].length ? seen[s].reduce((a, b) => a + b, 0) / seen[s].length : UNSEEN, fresh = (general + UNSEEN) / 2
    const all = SYLLABUS[s].map(tp => { const m = history[skillKey(`dtm-${tp}`)]; return m ? sure(skillNow(m, now)) : fresh })
    return all.reduce((a, b) => a + b, 0) / all.length
  }
  const parts = ([['native', 'core', 10, 1.1], ['math', 'core', 10, 1.1], ['history', 'core', 10, 1.1], [first, 'first', 30, 3.1], [second, 'second', 30, 2.1]] as const)
    .map(([subject, block, questions, points]): DtmPart => {
      const k = known(subject)
      return { subject, block, questions, points, known: k, expected: questions * points * rightChance(k) }
    })
  const max = 189, expected = parts.reduce((n, p) => n + p.expected, 0)
  // Savollarning tasodifi va bilim bahosining noaniqligi: dastur to'liq ishlanganda jami ballning 5%i, hali boshlanmaganda 12%i.
  const share = parts.reduce((n, p) => n + p.questions * p.points * covered(p.subject), 0) / max
  const variance = parts.reduce((n, p) => { const r = rightChance(p.known); return n + p.questions * p.points ** 2 * r * (1 - r) }, ((0.12 - 0.07 * share) * max) ** 2)
  const spread = 1.28 * Math.sqrt(variance), clamp = (x: number) => Math.round(Math.min(max, Math.max(0, x)))
  const needed = new Set<DtmSubject>(['native', 'math', 'history', first, second])
  return { low: clamp(expected - spread), high: clamp(expected + spread), expected: clamp(expected), max, parts, seen: topics,
    reliable: topics >= 8 && [...needed].every(s => seen[s].length > 0) }
}
