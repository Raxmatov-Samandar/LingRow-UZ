// Yakuniy ball ehtimoli: 0–75 shkalada egri chiziq, daraja chegaralari va maqsaddan yuqori qismi bo'yalgan.
import { useEffect, useRef, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { NEEDED, TARGETS, type Target } from '@/lib/multilevel'

const H = 176, TOP = 40, BASE = 142, PAD = 14
const density = (x: number, mean: number, sd: number) => Math.exp(-((x - mean) ** 2) / (2 * sd * sd))
/** Shu balldan kam bo'lmaslik ehtimoli (logistik yaqinlashuv, xatosi 1% dan kam). */
const atLeast = (x: number, mean: number, sd: number) => { const z = (x - mean) / sd; return 1 / (1 + Math.exp(0.07056 * z ** 3 + 1.5976 * z)) }

export function ScoreCurve({ mean, sd, target }: { mean: number; sd: number; target: Target }) {
  const { t } = useTranslation()
  const box = useRef<HTMLDivElement>(null)
  const [width, setWidth] = useState(560), [at, setAt] = useState<number | null>(null)
  useEffect(() => {
    const el = box.current
    if (!el) return
    const watch = new ResizeObserver(([e]) => setWidth(Math.max(260, Math.round(e.contentRect.width))))
    watch.observe(el)
    return () => watch.disconnect()
  }, [])

  const x = (score: number) => PAD + (score / 75) * (width - 2 * PAD), y = (score: number) => BASE - density(score, mean, sd) * (BASE - TOP - 14)
  const line = (from: number, to: number) => Array.from({ length: 61 }, (_, i) => { const s = from + ((to - from) * i) / 60; return `${x(s).toFixed(1)},${y(s).toFixed(1)}` }).join('L')
  const area = (from: number, to: number) => `M${x(from)},${BASE}L${line(from, to)}L${x(to)},${BASE}Z`
  const goal = NEEDED[target], move = (clientX: number) => { const r = box.current!.getBoundingClientRect(); setAt(Math.round(Math.min(75, Math.max(0, ((clientX - r.left - PAD) / (width - 2 * PAD)) * 75)))) }
  // O'rtacha ball yozuvi chegara chizig'iga tegmasin.
  const line0 = TARGETS.map(l => x(NEEDED[l]) - x(mean)).find(d => Math.abs(d) < 18), side = line0 === undefined ? 'middle' : line0 >= 0 ? 'end' : 'start'
  return (
    <div ref={box} className="relative w-full" onPointerMove={e => move(e.clientX)} onPointerDown={e => move(e.clientX)} onPointerLeave={() => setAt(null)}>
      <svg width={width} height={H} viewBox={`0 0 ${width} ${H}`} role="img" aria-label={t('cert.curveLabel', { n: Math.round(mean), a: Math.round(Math.max(0, mean - 1.28 * sd)), b: Math.round(Math.min(75, mean + 1.28 * sd)) })} className="block touch-pan-y select-none">
        <path d={area(0, 75)} fill="rgba(148,163,220,0.16)" />
        <path d={area(goal, 75)} fill="rgba(126,247,211,0.34)" />
        <path d={`M${line(0, 75)}`} fill="none" stroke="#7ef7d3" strokeWidth={2} strokeLinejoin="round" />
        <line x1={PAD} x2={width - PAD} y1={BASE} y2={BASE} stroke="rgba(255,255,255,0.28)" />
        {TARGETS.map((l, i) => {
          const next = TARGETS[i + 1], from = x(NEEDED[l]), to = next ? x(NEEDED[next]) : width - PAD, on = l === target
          return (
            <g key={l}>
              <line x1={from} x2={from} y1={24} y2={BASE + 5} stroke={on ? '#fff' : 'rgba(255,255,255,0.3)'} strokeDasharray={on ? undefined : '3 4'} />
              <text x={(from + to) / 2} y={17} textAnchor="middle" fontSize={14} fontWeight={on ? 800 : 600} fill={on ? '#fff' : '#b6c0e4'}>{l}</text>
              <text x={from} y={BASE + 20} textAnchor="middle" fontSize={12} fill="#b6c0e4">{NEEDED[l]}</text>
            </g>
          )
        })}
        <text x={x(0)} y={BASE + 20} fontSize={12} fill="#b6c0e4">0</text>
        <text x={x(75)} y={BASE + 20} textAnchor="end" fontSize={12} fill="#b6c0e4">75</text>
        <circle cx={x(mean)} cy={y(mean)} r={5} fill="#7ef7d3" stroke="#12163f" strokeWidth={2} />
        <text x={x(mean) + (side === 'end' ? 3 : side === 'start' ? -3 : 0)} y={y(mean) - 11} textAnchor={side} fontSize={15} fontWeight={800} fill="#fff" stroke="#151a48" strokeWidth={4} paintOrder="stroke">{Math.round(mean)}</text>
        {at !== null && <><line x1={x(at)} x2={x(at)} y1={24} y2={BASE} stroke="#ffd166" /><circle cx={x(at)} cy={y(at)} r={4} fill="#ffd166" stroke="#12163f" strokeWidth={2} /></>}
      </svg>
      {at !== null && (
        <p aria-hidden className="pointer-events-none absolute top-7 whitespace-nowrap rounded-lg border border-white/20 bg-[#10143c] px-2.5 py-1 text-xs font-semibold text-white"
           style={{ left: Math.min(width - 150, Math.max(4, x(at) + 8)) }}>
          {t('cert.atLeast', { n: at, p: Math.min(99, Math.max(1, Math.round(atLeast(at, mean, sd) * 100))) })}
        </p>
      )}
    </div>
  )
}
