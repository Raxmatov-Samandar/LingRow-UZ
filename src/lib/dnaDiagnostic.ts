// Error DNA diagnostikasi: 20 savol, har turdan kamida 3 ta, qolgani natijasi eng noaniq turlarga (ilovadagi bilan bir xil).
import { adaptiveOrder, dnaKey, type History } from '@/lib/adaptive'
import { DIAGNOSTIC_QUESTIONS } from '@/data/errorDna'
import evidence from '@/data/path/evidence.json'
import { topicOf } from '@/lib/skills'
import type { DiagnosticQuestion } from '@/types'

const LENGTH = 20, LEAST = 3

export class AdaptiveDiagnostic {
  readonly total: number
  private pools = new Map<string, DiagnosticQuestion[]>()
  private score = new Map<string, { ok: number; wrong: number }>()

  constructor(bank: DiagnosticQuestion[], history: History) {
    this.total = Math.min(LENGTH, bank.length)
    for (const c of new Set(bank.map(q => q.category))) {
      this.pools.set(c, adaptiveOrder(bank.filter(q => q.category === c), dnaKey, history))
      this.score.set(c, { ok: 0, wrong: 0 })
    }
  }

  private asked(c: string) { const s = this.score.get(c)!; return s.ok + s.wrong }
  private doubt(c: string) { const s = this.score.get(c)!, a = 1 + s.ok, b = 1 + s.wrong, n = a + b; return a * b / (n * n * (n + 1)) }

  answered(q: DiagnosticQuestion, ok: boolean) { this.score.get(q.category)![ok ? 'ok' : 'wrong']++ }

  next(): DiagnosticQuestion | null {
    const open = [...this.pools.keys()].filter(c => this.pools.get(c)!.length)
    if (!open.length) return null
    const short = open.filter(c => this.asked(c) < LEAST)
    const c = short.length ? short.reduce((a, b) => (this.asked(b) < this.asked(a) ? b : a)) : open.reduce((a, b) => (this.doubt(b) > this.doubt(a) ? b : a))
    return this.pools.get(c)!.shift()!
  }
}

const DNA: Record<string, string | undefined> = evidence.dna
/** Savol qaysi mavzudan. Serverda savol raqami boshqa, shuning uchun variantlaridan topiladi; topilmasa — turning asosiy darsi. */
export function dnaTopic(q: DiagnosticQuestion): string | undefined {
  const key = dnaKey(q), known = DIAGNOSTIC_QUESTIONS.find(x => dnaKey(x) === key)
  return (known && topicOf(known.id)) ?? DNA[q.category]
}
