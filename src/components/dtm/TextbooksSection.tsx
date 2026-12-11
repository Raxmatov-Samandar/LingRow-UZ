// DTM fan sahifasi → "Maktab darsliklari": 5–11-sinf kartalari (0038).
import { useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { BookOpen, ExternalLink, FileText } from 'lucide-react'
import { GRADES, textbooks, type Textbook } from '@/lib/textbooks'
import type { DtmSubject } from '@/store/devContent'

export function TextbooksSection({ subject }: { subject: DtmSubject }) {
  const { t } = useTranslation()
  const [list, setList] = useState<Textbook[] | null>(null)

  useEffect(() => {
    textbooks.list(subject).then(setList).catch(() => setList([]))
  }, [subject])

  return (
    <div>
      <h3 className="text-base font-bold text-white mb-1">{t('dtm.textbooks.title')}</h3>
      <p className="text-[11.5px] text-slate-400 mb-3">{t('dtm.textbooks.sub')}</p>
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-7 gap-3">
        {GRADES.map(g => {
          const books = (list ?? []).filter(b => b.grade === g)
          return (
            <div key={g} className="glass-panel p-4 flex flex-col gap-2 min-h-[120px]">
              <div className="flex items-center gap-2">
                <span className="grid h-8 w-8 place-items-center rounded-lg bg-amber-400/15 text-amber-300"><BookOpen size={16} /></span>
                <p className="text-sm font-bold text-white">{t('dtm.textbooks.grade', { n: g })}</p>
              </div>
              {books.length === 0 ? (
                <p className="text-[11px] text-slate-500 italic">{list ? t('dtm.textbooks.none') : '…'}</p>
              ) : (
                books.map(b => (
                  <a key={b.id} href={b.pdf_url ?? b.external_url ?? '#'} target="_blank" rel="noopener noreferrer"
                     className="flex items-start gap-1.5 text-[12px] text-slate-200 hover:text-white">
                    {b.pdf_url
                      ? <FileText size={14} className="mt-0.5 shrink-0 text-cosmic-mint" />
                      : <ExternalLink size={14} className="mt-0.5 shrink-0 text-cosmic-mint" />}
                    <span className="leading-snug">{b.title}</span>
                  </a>
                ))
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
