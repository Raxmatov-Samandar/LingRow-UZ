import type { MathCircleBlock, MathGraphBlock } from '@/data/dtm/math'
import { MathText } from './MathText'

const COLORS = ['#2563eb', '#dc2626', '#059669']
const U = 30 // bir birlik kesma, px
const range = ([a, b]: [number, number]) => Array.from({ length: b - a + 1 }, (_, i) => a + i)

/** x o'qi yozuvi; `pi` da birlik — π/2: 1 → π/2, 2 → π, 3 → 3π/2. */
const tick = (x: number, pi?: boolean) => {
  const a = Math.abs(x)
  const s = !pi ? String(a) : a % 2 ? `${a === 1 ? '' : a}π/2` : `${a === 2 ? '' : a / 2}π`
  return x < 0 ? `−${s}` : s
}

/** Koordinata tekisligida funksiya grafiklari; ostida har chiziqning formulasi. */
export function MathGraph({ g }: { g: MathGraphBlock }) {
  const UX = g.pi ? U * 1.5 : U
  const X = (x: number) => (x - g.xr[0]) * UX + UX / 2
  const Y = (y: number) => (g.yr[1] - y) * U + U / 2
  const w = (g.xr[1] - g.xr[0] + 1) * UX
  const h = (g.yr[1] - g.yr[0] + 1) * U
  return (
    <figure className="my-3 rounded-xl border border-slate-300 bg-white/80 p-3">
      <svg viewBox={`0 0 ${w} ${h}`} className="mx-auto block w-full" style={{ maxWidth: w * 1.15 }} aria-hidden>
        {range(g.xr).map(x => <line key={x} x1={X(x)} x2={X(x)} y1={0} y2={h} stroke="#e2e8f0" />)}
        {range(g.yr).map(y => <line key={y} y1={Y(y)} y2={Y(y)} x1={0} x2={w} stroke="#e2e8f0" />)}
        <path d={`M0 ${Y(0)}H${w}m-7 -4l7 4l-7 4M${X(0)} ${h}V0m-4 7l4 -7l4 7`} fill="none" stroke="#475569" strokeWidth={1.4} />
        {g.asym?.map(x => <line key={x} x1={X(x)} x2={X(x)} y1={0} y2={h} stroke="#64748b" strokeWidth={1.4} strokeDasharray="5 4" />)}
        {g.fill && (() => {
          const cut = (i: number) => (g.lines[i]?.pts ?? []).filter((p): p is [number, number] => !!p && p[0] >= g.fill![0] && p[0] <= g.fill![1])
          const back: [number, number][] = g.lines[1] ? cut(1).reverse() : [[g.fill[1], 0], [g.fill[0], 0]]
          return <path d={'M' + [...cut(0), ...back].map(p => `${X(p[0])} ${Y(p[1])}`).join('L') + 'Z'} fill="#2563eb" fillOpacity={0.18} />
        })()}
        {g.lines.map((l, i) => (
          <path key={l.x} d={l.pts.map((p, k) => (p ? `${l.pts[k - 1] ? 'L' : 'M'}${X(p[0])} ${Y(p[1])}` : '')).join('')} fill="none"
                    stroke={COLORS[i]} strokeWidth={2.2} strokeLinejoin="round" strokeLinecap="round" />
        ))}
        <g fontSize={11} fill="#475569" stroke="#fff" strokeWidth={3} strokeLinejoin="round" paintOrder="stroke">
          {range(g.xr).map(x => x !== 0 && x !== g.xr[1] && <text key={x} x={X(x)} y={Y(0) + 13} textAnchor="middle">{tick(x, g.pi)}</text>)}
          {range(g.yr).map(y => y !== 0 && y !== g.yr[1] && <text key={y} x={X(0) - 5} y={Y(y) + 4} textAnchor="end">{String(y).replace('-', '−')}</text>)}
          <text x={X(0) - 5} y={Y(0) + 13} textAnchor="end">0</text>
          <text x={w - 6} y={Y(0) - 8} textAnchor="middle" fontStyle="italic">x</text>
          <text x={X(0) + 11} y={11} textAnchor="middle" fontStyle="italic">y</text>
        </g>
        {g.dots.map(([x, y]) => <circle key={`${x} ${y}`} cx={X(x)} cy={Y(y)} r={3.6} fill="#0f172a" />)}
      </svg>
      <figcaption className="mt-2 flex flex-wrap justify-center gap-x-6 gap-y-1 text-[15px]">
        {g.lines.map((l, i) => (
          <span key={l.x} className="flex items-center gap-2">
            <span className="h-1 w-5 rounded" style={{ background: COLORS[i] }} />
            <MathText>{l.x}</MathText>
          </span>
        ))}
      </figcaption>
    </figure>
  )
}

/** Birlik aylana: burchak nuqtalari va ularning yozuvlari. */
export function MathCircle({ c }: { c: MathCircleBlock }) {
  const R = 100
  return (
    <figure className="my-3 rounded-xl border border-slate-300 bg-white/80 p-3">
      <svg viewBox="-160 -145 320 290" className="mx-auto block w-full max-w-[360px]" aria-hidden>
        <path d="M-150 0H150m-7 -4l7 4l-7 4M0 140V-140m-4 7l4 -7l4 7" fill="none" stroke="#475569" strokeWidth={1.4} />
        <circle r={R} fill="none" stroke="#2563eb" strokeWidth={2.2} />
        <text x={146} y={-9} textAnchor="middle" fontSize={12} fontStyle="italic" fill="#475569">x</text>
        <text x={12} y={-130} textAnchor="middle" fontSize={12} fontStyle="italic" fill="#475569">y</text>
        {c.pts.map(([deg, label]) => {
          const a = (deg * Math.PI) / 180
          const x = Math.cos(a), y = -Math.sin(a)
          // O'qlardagi yozuvlar o'q chizig'i ustiga tushmasligi uchun yon tomonga suriladi.
          const dx = deg % 180 === 90 ? 20 : 0, dy = deg % 180 === 0 ? -9 : 0
          return (
            <g key={deg}>
              <line x2={x * R} y2={y * R} stroke="#94a3b8" strokeWidth={1} strokeDasharray="3 3" />
              <circle cx={x * R} cy={y * R} r={3.6} fill="#0f172a" />
              <text x={x * (R + 20) + dx} y={y * (R + 17) + 4 + dy} textAnchor="middle" fontSize={12} fill="#0f172a">{label}</text>
            </g>
          )
        })}
      </svg>
    </figure>
  )
}
