// Dev Panel → DTM → Maktab darsliklari: PDF yoki rasmiy havola, fan va sinf bo'yicha (0038).
import { useCallback, useEffect, useRef, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { GRADES, textbooks, type Textbook } from '@/lib/textbooks'
import type { DtmSubject } from '@/store/devContent'

const SUBJECTS: DtmSubject[] = ['history', 'native', 'math', 'english']

export function TextbooksAdmin() {
  const { t } = useTranslation()
  const [list, setList] = useState<Textbook[]>([])
  const [subject, setSubject] = useState<DtmSubject>('history')
  const [grade, setGrade] = useState<number>(7)
  const [title, setTitle] = useState('')
  const [url, setUrl] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const fileRef = useRef<HTMLInputElement>(null)

  const load = useCallback(() => {
    textbooks.list().then(setList).catch(e => setError(e?.message ?? String(e)))
  }, [])
  useEffect(load, [load])

  const urlOk = !url.trim() || /^https:\/\/\S+$/.test(url.trim())
  const ok = title.trim().length >= 2 && (file || url.trim()) && urlOk && !busy

  const add = async () => {
    if (!ok) return
    setBusy(true)
    setError(null)
    try {
      await textbooks.add({ subject, grade, title, file, url })
      setTitle('')
      setUrl('')
      setFile(null)
      if (fileRef.current) fileRef.current.value = ''
      load()
    } catch (e) {
      setError((e as { message?: string })?.message ?? String(e))
    } finally {
      setBusy(false)
    }
  }

  const remove = async (b: Textbook) => {
    if (!window.confirm(t('dev.textbooks.confirmDelete', { title: b.title }))) return
    try {
      await textbooks.remove(b)
      load()
    } catch (e) {
      setError((e as { message?: string })?.message ?? String(e))
    }
  }

  const input = 'w-full rounded-lg bg-white/5 border border-white/10 px-3 py-2 text-sm text-white focus:outline-none focus:border-cosmic-mint/50'

  return (
    <div className="glass-panel p-5 mt-5">
      <h3 className="text-lg font-bold text-white">{t('dev.textbooks.title')}</h3>
      <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.textbooks.sub')}</p>

      <div className="grid gap-3 mt-4 md:grid-cols-[140px_110px_1fr]">
        <select value={subject} onChange={e => setSubject(e.target.value as DtmSubject)} className={input}>
          {SUBJECTS.map(s => <option key={s} value={s} className="bg-slate-900">{t(`dev.dtm.subjects.${s}`)}</option>)}
        </select>
        <select value={grade} onChange={e => setGrade(Number(e.target.value))} className={input}>
          {GRADES.map(g => <option key={g} value={g} className="bg-slate-900">{t('dev.textbooks.grade', { n: g })}</option>)}
        </select>
        <input value={title} onChange={e => setTitle(e.target.value)} placeholder={t('dev.textbooks.titlePh')} className={input} />
      </div>
      <div className="grid gap-3 mt-3 md:grid-cols-2">
        <input ref={fileRef} type="file" accept="application/pdf" onChange={e => setFile(e.target.files?.[0] ?? null)}
               className="text-xs text-slate-300 file:mr-3 file:rounded-full file:border-0 file:bg-white/10 file:px-3 file:py-1.5 file:text-white" />
        <input value={url} onChange={e => setUrl(e.target.value)} placeholder={t('dev.textbooks.urlPh')}
               className={`${input} ${urlOk ? '' : '!border-amber-400/60'}`} />
      </div>
      {error && <p className="text-xs text-amber-300 mt-2 break-all">{error}</p>}
      <button onClick={add} disabled={!ok} className="btn-primary mt-3 disabled:opacity-40">
        {busy ? t('dev.textbooks.adding') : t('dev.textbooks.add')}
      </button>

      {list.length > 0 && (
        <ul className="mt-5 flex flex-col gap-1.5">
          {list.map(b => (
            <li key={b.id} className="flex items-center gap-3 text-[12px] text-slate-200 rounded-lg px-2 py-1.5 hover:bg-white/[0.04]">
              <span className="w-20 shrink-0 text-slate-400">{t(`dev.dtm.subjects.${b.subject}`)}</span>
              <span className="w-16 shrink-0">{t('dev.textbooks.grade', { n: b.grade })}</span>
              <a href={b.pdf_url ?? b.external_url ?? '#'} target="_blank" rel="noreferrer" className="flex-1 truncate text-white hover:underline">{b.title}</a>
              <span className="text-slate-500">{b.pdf_url ? 'PDF' : t('dev.textbooks.link')}</span>
              <button onClick={() => remove(b)} aria-label={t('common.delete')} className="text-rose-300 hover:text-rose-200 px-1">✕</button>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
