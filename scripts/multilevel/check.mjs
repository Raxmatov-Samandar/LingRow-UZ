// Milliy sertifikat variantlarini tekshiradi: node scripts/multilevel/check.mjs
// Raqamlar rasmiy formatga mosmi, javob matn yoki audioda bormi, variantlar takrorlanmasmi. Yangi variant qo'shsangiz, ro'yxatga yozing.
import { build } from 'esbuild'
const VARIANTS = ['variant1', 'variant2']
const RANGE = { l1: [1, 8], l2: [9, 14], l3: [15, 18], l4: [19, 23], l5: [24, 29], l6: [30, 35], r1: [1, 6], r2: [7, 14], r3: [15, 20], r4: [21, 29], r5: [30, 35] }
const words = s => s.trim().split(/\s+/).length, bad = []
for (const name of VARIANTS) {
  const { outputFiles } = await build({ entryPoints: [`src/data/multilevel/${name}.ts`], bundle: true, format: 'esm', write: false, logLevel: 'error' })
  const v = Object.values(await import('data:text/javascript;base64,' + Buffer.from(outputFiles[0].text).toString('base64')))[0]
  for (const [id, [from, to]] of Object.entries(RANGE)) {
    const p = v[id], say = m => bad.push(`${v.id} ${id}: ${m}`), ns = p.items.map(i => i.n)
    if (ns.join() !== Array.from({ length: to - from + 1 }, (_, i) => from + i).join()) say('savol raqamlari ' + ns)
    if (p.audio && p.audio.flatMap(a => a.items).join() !== ns.join()) say('audio savollari')
    for (const m of (p.notes ?? '').matchAll(/\{(\d+)\}/g)) if (!ns.includes(+m[1])) say('konspektda ortiqcha ' + m[1])
    const keys = p.bank?.map(b => b.k), text = [...(p.audio?.flatMap(a => a.lines.map(l => l.t)) ?? []), ...(p.text?.map(x => x.t) ?? []), id === 'r1' ? p.notes : ''].join(' ').toLowerCase()
    if (keys && new Set(p.items.map(i => i.a[0])).size !== p.items.length) say('bitta harf ikki marta javob')
    for (const i of p.items) {
      if (!!i.o === !!i.a) say(`${i.n}: o yoki a dan bittasi bo'lsin`)
      if (i.o && new Set(i.o).size !== (id[0] === 'l' ? 3 : 4)) say(`${i.n}: variantlar soni`)
      if (keys && !keys.includes(i.a[0])) say(`${i.n}: ro'yxatda yo'q ${i.a[0]}`)
      if (i.a && !keys && !/^[TFN]$/.test(i.a[0]) && !i.a.some(x => new RegExp(`\\b${x}\\b`, 'i').test(text))) say(`${i.n}: "${i.a[0]}" matnda yo'q`)
      if (!i.why) say(`${i.n}: izoh yo'q`)
    }
  }
  const w = [v.writing.w1, v.writing.w2, v.writing.w3].map(t => words(t.model))
  if (w[0] < 40 || w[0] > 70 || w[1] < 120 || w[1] > 160 || w[2] < 175 || w[2] > 210) bad.push(`${v.id} namuna hajmi ${w}`)
  if (v.speaking.s1.length !== 3 || v.speaking.s2.questions.length !== 3 || v.speaking.s3.length !== 3 || v.speaking.s4.for.length !== 3 || v.speaking.s4.against.length !== 3) bad.push(`${v.id} speaking soni`)
}
console.log(bad.length ? bad.join('\n') : `Toza: ${VARIANTS.length} variant, ${VARIANTS.length * 70} savol`)
process.exit(bad.length ? 1 : 0)
