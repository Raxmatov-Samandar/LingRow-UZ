// Ilovadagi Tilmo saytdagi bilan bir xil javob beryaptimi — solishtirish uchun namuna.
//   node scripts/tilmo/sinov.mjs namuna <chiqish.json> [toliq]
// Savollar savollar.txt dan (uch tilda), gaplar lug'at misollari va darslardagi xatolardan; javob o'rnida qisqa belgi (hash).
import fs from 'node:fs'
import dict from '@/data/vocabulary/dictionary.json'
import bilim from '@/data/tutor/bilim.json'
import model from '@/data/tutor/model.json'
import { Tilmo, type Bilim, type Model, type Turn } from '@/lib/tilmo/brain'
import type { Entry } from '@/lib/tilmo/words'

const [, , , out, mode] = process.argv, full = mode === 'toliq'
const make = () => new Tilmo(dict as Entry[], bilim as unknown as Bilim, model as unknown as Model)
const weak = [{ lesson: 'ele-04', title: 'much / many, a few / a little, a lot of', known: 0.35 }]
export const LEARNER = { level: 'elementary' as const, weak, words: ['journey', 'travel'], learned: 3, slips: 2, band: { reading: '6.0–6.5' } }
export const NOW = Date.parse('2026-12-24')

/** Kalitlar tartibi va bo'sh maydonlar ta'sir qilmaydigan bir xil yozuv. */
const canon = (x: unknown): string => Array.isArray(x) ? `[${x.map(canon).join(',')}]`
  : x && typeof x === 'object' ? `{${Object.entries(x).filter(([, v]) => v !== undefined && v !== null).sort(([a], [b]) => (a < b ? -1 : 1)).map(([k, v]) => `${k}:${canon(v)}`).join(',')}}`
  : String(x)
const hash = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; return h.toString(36) }

const lines = fs.readFileSync('scripts/tilmo/savollar.txt', 'utf8').split('\n').filter(l => l.trim() && !/^(?:==|#)/.test(l)).map(l => l.split(' | ')[1].trim().split(' >> '))
const essay = `${'Nowadays many people thinks that technology is very important. She don\'t like it because it is boring for he. '.repeat(14)}\n\nI am agree with this opinion. In conclusion, it is very good.`
const talks: [string[], string][] = [
  ...lines.map(t => [t, 'uz'] as [string[], string]), ...lines.filter((_, i) => i % 3 === 0).map(t => [t, 'ru'] as [string[], string]), ...lines.filter((_, i) => i % 3 === 1).map(t => [t, 'en'] as [string[], string]),
  // Suhbat davomi: misol, mashq, javob, tushunmadim — har beshinchi savoldan keyin.
  ...lines.filter((_, i) => i % 5 === 0).map((t, i) => [[...t, 'yana misol', 'mashq ber', 'ABCD'[i % 4], 'mashq ber', 'tushunmadim'], ['uz', 'ru', 'en'][i % 3]] as [string[], string]),
  [[essay], 'uz'], [[essay], 'ru'], [[essay], 'en'],
]
const T = make()
const rows = talks.map(([turns, ui]) => {
  const history: Turn[] = []
  const got = turns.map(text => { const a = T.answer({ text, history, learner: LEARNER, ui: ui as 'uz', now: NOW }); history.push({ role: 'user', content: text }, { role: 'assistant', content: a.text, meta: a }); return canon(a) })
  return [turns, ui, full ? got : got.map(hash)]
})
// Gap tekshirish: lug'atdagi hamma misol va darslardagi xato gaplar.
const sentences = [...(dict as Entry[]).flatMap(e => (e.exampleEn ? [e.exampleEn] : [])), ...(bilim as unknown as Bilim).lessons.flatMap(l => l.m.map(m => m[0])), ...Object.keys((bilim as unknown as Bilim).wrong)]
const checks = sentences.map(s => canon(T.check(s))), CHUNK = 50
const marks = full ? checks : Array.from({ length: Math.ceil(checks.length / CHUNK) }, (_, i) => hash(checks.slice(i * CHUNK, (i + 1) * CHUNK).join('\n')))
fs.writeFileSync(out, JSON.stringify({ learner: LEARNER, now: NOW, talks: rows, sentences: sentences.length, checks: marks }))
console.log(`${rows.length} suhbat (${rows.reduce((n, r) => n + r[0].length, 0)} savol), ${sentences.length} gap → ${out}`)
