import { useMemo } from 'react'
import katex from 'katex'
import 'katex/dist/katex.min.css'

/** ":" — bo'lish amali (KaTeX uni nisbat belgisi deb, keng oraliq bilan chizadi). */
const tex = (src: string, display: boolean) =>
  katex.renderToString(src.replace(/:/g, '\\mathbin{:}'), { displayMode: display, throwOnError: false })

/** Alohida qatordagi formula. "\\qquad" bilan ajratilganlari tor joyda keyingi qatorga tushadi. */
export function MathFormula({ children }: { children: string }) {
  const parts = useMemo(() => children.split('\\qquad').map(p => tex(p.trim().replace(/,$/, ''), true)), [children])
  return (
    <div className="flex flex-wrap items-center justify-center gap-x-8 [&_.katex-display]:my-3">
      {parts.map((html, i) => (
        <div key={i} className="max-w-full overflow-x-auto overflow-y-hidden" dangerouslySetInnerHTML={{ __html: html }} />
      ))}
    </div>
  )
}

/** Oddiy matn ichida $formula$ va **qalin** bo'laklar. Kasrlar o'qiladigan bo'lishi uchun to'liq o'lchamda. */
export function MathText({ children }: { children: string }) {
  const parts = useMemo(() => children.split(/(\$[^$]+\$|\*\*[^*]+\*\*)/).filter(Boolean), [children])
  return (
    <>
      {parts.map((p, i) => {
        if (p.startsWith('$')) {
          return <span key={i} dangerouslySetInnerHTML={{ __html: tex(`\\displaystyle ${p.slice(1, -1)}`, false) }} />
        }
        if (p.startsWith('**')) return <b key={i}>{p.slice(2, -2)}</b>
        return <span key={i}>{p}</span>
      })}
    </>
  )
}
