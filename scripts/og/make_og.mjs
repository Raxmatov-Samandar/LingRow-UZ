// Havola rasmlari (Telegram, Facebook): public/og/*.jpg, 1200 × 630.
//   1) npm run dev -- --port 5175 --mode mock    2) node scripts/og/make_og.mjs
// Ko'rinish src/components/levelTest/ShareCard.tsx da. O'zgarsa, qayta ishga tushiring.
import { spawn } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const base = process.argv[2] ?? 'http://localhost:5175', out = join(import.meta.dirname, '../../public/og')
const shots = [['lingrow', 'home=1'], ...['uz', 'ru', 'en'].flatMap(lang => [[`daraja-${lang}`, `lang=${lang}`], ...['a1', 'a2', 'b1', 'b2', 'c1'].map(l => [`daraja-${l}-${lang}`, `lang=${lang}&level=${l}`])])]
const profile = mkdtempSync(join(tmpdir(), 'lr-og-')), sleep = ms => new Promise(r => setTimeout(r, ms))
spawn(process.env.EDGE ?? 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--no-first-run', '--force-prefers-reduced-motion', 'about:blank'], { stdio: 'ignore' })
let url
for (let i = 0; i < 150 && !url; i++) try { const [port, path] = readFileSync(join(profile, 'DevToolsActivePort'), 'utf8').split('\n'); url = `ws://127.0.0.1:${port}${path.trim()}` } catch { await sleep(100) }
const ws = new WebSocket(url), wait = new Map(); let id = 0
await new Promise(r => ws.addEventListener('open', r))
ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.id) { wait.get(d.id)(d); wait.delete(d.id) } })
const send = (method, params = {}, sessionId) => new Promise((ok, no) => { wait.set(++id, d => (d.error ? no(new Error(JSON.stringify(d.error))) : ok(d.result))); ws.send(JSON.stringify({ id, method, params, sessionId })) })
const { targetId } = await send('Target.createTarget', { url: 'about:blank' }), { sessionId: s } = await send('Target.attachToTarget', { targetId, flatten: true })
await send('Emulation.setDeviceMetricsOverride', { width: 1200, height: 630, deviceScaleFactor: 1, mobile: false }, s)
for (const [name, query] of shots) {
  await send('Page.navigate', { url: `${base}/scripts/og/card.html?${query}` }, s)
  const ready = `!!document.querySelector('[data-ready]') && document.fonts.status === 'loaded' && [...document.images].every(i => i.complete)`
  for (let i = 0; i < 80 && !(await send('Runtime.evaluate', { expression: ready }, s)).result.value; i++) await sleep(150)
  await sleep(350)
  const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 84 }, s)
  writeFileSync(join(out, `${name}.jpg`), Buffer.from(data, 'base64'))
}
console.log(`${shots.length} ta rasm → public/og`)
await send('Browser.close').catch(() => {})
await sleep(600)
try { rmSync(profile, { recursive: true, force: true }) } catch { /* Edge hali yopilmagan */ }
process.exit()
