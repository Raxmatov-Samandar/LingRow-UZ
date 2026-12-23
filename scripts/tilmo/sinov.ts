// Tilmo'ni savollar.txt da o'lchaydi. node scripts/tilmo/sinov.mjs dev|test|hammasi [eski] [xato]
import fs from 'node:fs'
import dict from '@/data/vocabulary/dictionary.json'
import bilim from '@/data/tutor/bilim.json'
import model from '@/data/tutor/model.json'
import { Tilmo, type Bilim, type Model, type Turn } from '@/lib/tilmo/brain'
import type { Entry } from '@/lib/tilmo/words'
import { tilmoReply } from './eski'

const [, , part = 'dev', ...flags] = process.argv, old = flags.includes('eski'), show = flags.includes('xato'), all = flags.includes('javob')
const D = new Map((dict as Entry[]).map(e => [e.en.toLowerCase(), e]))
const t0 = Date.now(), T = new Tilmo(dict as Entry[], bilim as unknown as Bilim, model as unknown as Model), load = Date.now() - t0
const learner = { level: 'elementary' as const, weak: [{ lesson: 'ele-04', title: 'much / many, a few / a little, a lot of', known: 0.35 }], words: ['journey', 'travel'], learned: 3, slips: 2 }
const loose = (s: string) => s.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'").replace(/\*/g, '')
const esc = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
let half = '', time = 0
const score: Record<string, Record<string, [number, number]>> = {}
for (const line of fs.readFileSync('scripts/tilmo/savollar.txt', 'utf8').split('\n')) {
  if (line.startsWith('==')) { half = line.slice(3).trim(); continue }
  if (!line.trim() || line.startsWith('#') || (part !== 'hammasi' && part !== half)) continue
  const [kind, q, must, not] = line.split(' | ').map(x => x.trim()), turns = q.split(' >> '), history: Turn[] = []
  let text = '', k = ''
  for (const turn of turns) {
    const s = performance.now(), a = old ? { text: tilmoReply(turn), kind: 'eski' } : T.answer({ text: turn, history, learner, ui: /[а-я]/i.test(turn) ? 'ru' : 'uz', now: Date.parse('2026-12-24') })
    time += performance.now() - s
    history.push({ role: 'user', content: turn }, { role: 'assistant', content: a.text, meta: a }); text = a.text; k = a.kind
  }
  const need = must.replace(/@(\w+)\(([^)]+)\)/g, (_, f: string, w: string) => { const e = D.get(w)!, v = f === 'uz' ? e.uz : f === 'ru' ? e.ru! : f === 'def' ? e.defEn! : e.ipaUk!; return esc((f === 'def' || f === 'ipa' ? v : v.split(/[;,]/)[0]).replace(/\*/g, '')) })
  const body = loose(text), ok = need.split(' && ').every(r => new RegExp(r.replace(/[‘’ʻʼ`´]/g, "'"), 'i').test(body)) && !(not && new RegExp(not, 'i').test(body))
  const s = ((score[half] ??= {})[kind] ??= [0, 0]); s[1]++; if (ok) s[0]++
  if ((show && !ok && (half === 'dev' || flags.includes(half))) || all) console.log(`${ok ? '+' : '✗'} [${kind}/${k}] ${q}\n     → ${text.replace(/\s+/g, ' ').slice(0, 230)}\n     kerak: ${must}`)
}
for (const [h, kinds] of Object.entries(score)) {
  const main = Object.entries(kinds).filter(([k]) => k !== 'bilmaydi'), a = main.reduce((n, [, s]) => n + s[0], 0), b = main.reduce((n, [, s]) => n + s[1], 0)
  console.log(`${old ? 'ESKI' : 'YANGI'} ${h}: ${a}/${b}  |  ${Object.entries(kinds).map(([k, [x, y]]) => `${k} ${x}/${y}`).join('  ')}`)
}
if (!old) console.log(`yuklash ${load} ms, savolga ${(time / Object.values(score).flatMap(k => Object.values(k)).reduce((n, s) => n + s[1], 0)).toFixed(1)} ms`)
