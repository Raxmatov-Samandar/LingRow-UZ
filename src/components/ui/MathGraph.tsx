import type { MathGraphBlock } from '@/data/dtm/math'
import { MathText } from './MathText'

const COLORS = ['#2563eb', '#dc2626', '#059669']
const U = 30 // bir birlik kesma, px
const range = ([a, b]: [number, number]) => Array.from({ length: b - a + 1 }, (_, i) => a + i)

/** Koordinata tekisligida funksiya grafiklari; ostida har chiziqning formulasi. */
export function MathGraph({ g }: { g: MathGraphBlock }) {
  const X = (x: number) => (x - g.xr[0]) * U + U / 2
  const Y = (y: number) => (g.yr[1] - y) * U + U / 2
  const w = (g.xr[1] - g.xr[0] + 1) * U
  const h = (g.yr[1] - g.yr[0] + 1) * U
  return (
    <figure className="my-3 rounded-xl border border-slate-300 bg-white/80 p-3">
      <svg viewBox={`0 0 ${w} ${h}`} className="mx-auto block w-full" style={{ maxWidth: w * 1.15 }} aria-hidden>
        {range(g.xr).map(x => <line key={x} x1={X(x)} x2={X(x)} y1={0} y2={h} stroke="#e2e8f0" />)}
        {range(g.yr).map(y => <line key={y} y1={Y(y)} y2={Y(y)} x1={0} x2={w} stroke="#e2e8f0" />)}
        <path d={`M0 ${Y(0)}H${w}m-7 -4l7 4l-7 4M${X(0)} ${h}V0m-4 7l4 -7l4 7`} fill="none" stroke="#475569" strokeWidth={1.4} />
        <g fontSize={11} fill="#475569">
          {range(g.xr).map(x => x !== 0 && x !== g.xr[1] && <text key={x} x={X(x)} y={Y(0) + 13} textAnchor="middle">{String(x).replace('-', '−')}</text>)}
          {range(g.yr).map(y => y !== 0 && y !== g.yr[1] && <text key={y} x={X(0) - 5} y={Y(y) + 4} textAnchor="end">{String(y).replace('-', '−')}</text>)}
          <text x={X(0) - 5} y={Y(0) + 13} textAnchor="end">0</text>
          <text x={w - 6} y={Y(0) - 8} textAnchor="middle" fontStyle="italic">x</text>
          <text x={X(0) + 11} y={11} textAnchor="middle" fontStyle="italic">y</text>
        </g>
        {g.asym?.map(x => <line key={x} x1={X(x)} x2={X(x)} y1={0} y2={h} stroke="#64748b" strokeWidth={1.4} strokeDasharray="5 4" />)}
        {g.lines.map((l, i) => (
          <path key={l.x} d={l.pts.map((p, k) => (p ? `${l.pts[k - 1] ? 'L' : 'M'}${X(p[0])} ${Y(p[1])}` : '')).join('')} fill="none"
                    stroke={COLORS[i]} strokeWidth={2.2} strokeLinejoin="round" strokeLinecap="round" />
        ))}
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
