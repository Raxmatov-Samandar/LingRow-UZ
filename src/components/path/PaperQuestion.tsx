// Bitta savol (qog'oz uslubida): variantli yoki yozma. Blok darsi, daraja imtihoni va daraja testida.
import { useTranslation } from 'react-i18next'

export interface PaperQuestionProps {
  num: number
  prompt: string
  /** Bo'sh bo'lsa — yozma javob. */
  options?: string[]
  value: string | undefined
  onChange: (value: string) => void
  /** Berilsa, savol tekshirilgan: to'g'ri javob va izoh ko'rinadi. */
  checked?: { right: boolean; answer: string; explain: string }
}

export function PaperQuestion({ num, prompt, options, value, onChange, checked }: PaperQuestionProps) {
  const { t } = useTranslation()
  const tone = !checked ? 'border-slate-300 bg-white/60' : checked.right ? 'border-emerald-500/60 bg-emerald-500/10' : 'border-rose-500/60 bg-rose-500/10'
  const longest = Math.max(0, ...(options ?? []).map(o => o.length))
  const cols = longest > 18 ? 'grid-cols-1' : options?.length === 3 && longest <= 11 ? 'grid-cols-3' : 'grid-cols-2'
  return (
    <div data-testid="question" className={`rounded-xl border p-3.5 transition ${tone}`}>
      <p className="mb-2.5 text-[15px] leading-7 text-slate-800"><b className="mr-2 text-slate-900">{num}.</b>{prompt}</p>
      {options ? (
        <div className={`grid gap-1.5 ${cols}`}>
          {options.map(o => (
            <button key={o} type="button" disabled={!!checked} aria-pressed={value === o} onClick={() => onChange(o)}
                    className={`rounded-lg border px-3 py-2 text-left text-[14.5px] transition disabled:cursor-default
                      ${checked && o === checked.answer ? 'bg-emerald-600 border-emerald-700 text-white'
                        : value === o ? (checked ? 'bg-rose-500 border-rose-600 text-white' : 'bg-blue-600 border-blue-700 text-white')
                        : 'border-slate-300 bg-white text-slate-800 hover:bg-slate-100'}`}>
              {o}
            </button>
          ))}
        </div>
      ) : (
        <input lang="en" className="paper-input" disabled={!!checked} value={value ?? ''} onChange={e => onChange(e.target.value)}
               aria-label={t('path.answerN', { n: num })} placeholder={t('path.typeAnswer')} autoComplete="off" autoCapitalize="off" spellCheck={false} />
      )}
      {checked && (!checked.right || checked.explain) && (
        <p className="mt-2 text-[13px] leading-relaxed text-slate-700">
          {!checked.right && !options && <b lang="en" className="mr-1.5 text-emerald-700">{checked.answer}</b>}
          <span lang="uz">{checked.explain}</span>
        </p>
      )}
    </div>
  )
}
