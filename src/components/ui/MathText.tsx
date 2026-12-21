import { useMemo } from 'react'
import katex from 'katex'
import 'katex/dist/katex.min.css'

/**
 * ":" — bo'lish amali (KaTeX uni nisbat belgisi deb, keng oraliq bilan chizadi).
 * Qisqa qavslar {...} ga olinadi — formula qatorga bo'linganda "(x − 7)" o'rtasidan uzilmasin.
 */
const tex = (src: string) => {
  const s = src.replace(/(?<!\\left)\([^()]{1,24}\)/g, m => (m.includes('\\right') ? m : `{${m}}`)).replace(/:/g, '\\mathbin{:}')
  return katex.renderToString(`\\displaystyle ${s}`, { throwOnError: false })
}

/** Alohida qatordagi formula. "\\qquad" bilan ajratilganlari va uzun tenglik zanjirlari tor joyda keyingi qatorga tushadi. */
export function MathFormula({ children }: { children: string }) {
  const parts = useMemo(() => children.split('\\qquad').map(p => tex(p.trim().replace(/,$/, ''))), [children])
  return (
    <div className="flex flex-wrap items-center justify-center gap-x-8 gap-y-1 py-2 text-center text-[1.05em] leading-10">
      {parts.map((html, i) => <span key={i} className="min-w-0" dangerouslySetInnerHTML={{ __html: html }} />)}
    </div>
  )
}

/** Dars matni (doim o'zbekcha, interfeys tili boshqa bo'lsa ham). Oddiy matn ichida $formula$ va **qalin** bo'laklar. Kasrlar o'qiladigan bo'lishi uchun to'liq o'lchamda. */
export function MathText({ children }: { children: string }) {
  const parts = useMemo(() => children.split(/(\$[^$]+\$|\*\*[^*]+\*\*)/).filter(Boolean), [children])
  return (
    <>
      {parts.map((p, i) => {
        if (p.startsWith('$')) {
          return <span key={i} dangerouslySetInnerHTML={{ __html: tex(p.slice(1, -1)) }} />
        }
        if (p.startsWith('**')) return <b key={i}><MathText>{p.slice(2, -2)}</MathText></b>
        return <span key={i} lang="uz">{p}</span>
      })}
    </>
  )
}
