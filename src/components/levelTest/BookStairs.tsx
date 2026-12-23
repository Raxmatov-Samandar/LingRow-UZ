// Darajalar zinasi: har daraja — bir kitobga balandroq taxlam. Bilimdon kitob hozirgi taxminiy darajada turadi.
import { LEVEL_NAMES } from '@/lib/levelTest'

const COLORS = ['#ffd166', '#ff8f6b', '#4fd6b4', '#6c9bff', '#c08bff']
const W = 112, H = 38, GAP = 121, BASE = 408
const topOf = (i: number) => BASE - (i + 1) * (H + 2)
const nudge = (i: number, b: number) => ((i * 7 + b * 5) % 5) * 2.4 - 4.8

function Book({ x, y, color, pages, label }: { x: number; y: number; color: string; pages: boolean; label?: string }) {
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect width={W} height={H} rx="7" fill={color} />
      {pages ? (
        <>
          <rect x="0" y="6" width={W - 9} height={H - 12} fill="#fdf3da" />
          {[12, 18, 24].map(v => <path key={v} d={`M0 ${v}H${W - 12}`} stroke="#d9c79c" strokeWidth="1.2" />)}
        </>
      ) : (
        <>
          <path d={`M13 0V${H}M${W - 13} 0V${H}`} stroke="#0b103026" strokeWidth="5" />
          <rect x="3" y="3" width={W - 6} height="5" rx="2.5" fill="#ffffff52" />
        </>
      )}
      {label && <text x={W / 2} y={H / 2 + 8} textAnchor="middle" fontSize="23" fontWeight="1000" fill="#10143d">{label}</text>}
    </g>
  )
}

/** `at` — kitob turgan zina (0 = A1; −1 = yerda), `lit` — har zina qanchalik yoritilgani (0–1). */
export function BookStairs({ at, lit, cheer = false, title }: { at: number; lit: number[]; cheer?: boolean; title: string }) {
  const x = at < 0 ? -66 : at * GAP + 12, y = at < 0 ? BASE : topOf(at)
  return (
    <svg className="lt-stairs" viewBox="-74 0 700 430" role="img" aria-label={title}>
      <ellipse cx="280" cy="414" rx="350" ry="15" fill="#04061c" opacity=".55" />
      {LEVEL_NAMES.map((name, i) => (
        <g key={name} className="lt-stack" style={{ opacity: 0.22 + 0.78 * Math.min(1, Math.max(0, lit[i] ?? 0)) }}>
          {Array.from({ length: i + 1 }, (_, b) => (
            <Book key={b} x={i * GAP + 8 + (b === i ? 0 : nudge(i, b))} y={BASE - (b + 1) * (H + 2)} color={COLORS[(i + b) % 5]} pages={b !== i && (i + b) % 2 === 0} label={b === i ? name : undefined} />
          ))}
        </g>
      ))}
      <g className="lt-reader" style={{ transform: `translate(${x}px, ${y}px)` }}>
        {cheer
          ? <image className="lt-hop" href="/mascot-cheer.png" x="-28" y="-148" width="164" height="161" style={{ clipPath: 'inset(2% 0 7% 3%)' }} />
          : <image href="/mascot-card.png" x="2" y="-146" width="107" height="148" />}
      </g>
    </svg>
  )
}
