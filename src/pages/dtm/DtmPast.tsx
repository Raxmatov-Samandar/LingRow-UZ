// DTM — "O'tgan yillar": rasmiy namunaviy variantlar ro'yxati va javoblar varaqasi.
// Savollar rasmiy PDF'da o'qiladi (kompyuterda yonida, telefonda alohida oynada).
import { Link, Navigate, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { ExternalLink, FileText } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { MathText } from '@/components/ui/MathText'
import { PAST_PAPERS, PAST_SOURCE, PAST_YEAR, type PastPaper } from '@/data/dtm/past'
import { passedOf } from '@/data/dtm/school'
import { learnDtm } from '@/lib/dtmModel'
import { useActivity } from '@/store/activity'
import { useDtmPast } from '@/store/dtmPast'

function usePaperName() {
  const { t } = useTranslation()
  return ({ subject, block }: PastPaper) =>
    block === 'core' && subject === 'history' ? t('dtm.mock.uzHistory') : t(`dtm.subjects.${subject}.title`)
}

export function DtmPastPapers() {
  const { t } = useTranslation()
  const name = usePaperName()
  const { best, sheets } = useDtmPast()
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage="/icons/dtm/archive.jpg" bannerTitle={t('dtm.past.title')} bannerSubtitle={t('dtm.past.subtitle')} />
        <section className="flex min-h-0 flex-1 flex-col gap-5 overflow-auto pb-6 [&>*]:shrink-0">
          <div className="glass-panel p-5">
            <h2 className="text-base font-bold text-white">{t('dtm.past.aboutTitle')}</h2>
            <p className="mt-1.5 max-w-3xl text-[13px] leading-relaxed text-slate-300">{t('dtm.past.about')}</p>
            <a href={PAST_SOURCE} target="_blank" rel="noopener noreferrer" className="mt-2 inline-flex items-center gap-1.5 text-xs text-cosmic-sky hover:text-white">
              {t('dtm.past.source')}<ExternalLink aria-hidden className="h-3.5 w-3.5" />
            </a>
          </div>
          {(['core', 'major'] as const).map(block => (
          <div key={block}>
            <h3 className="mb-3 text-base font-bold text-white">{t(`dtm.past.${block}Title`, { year: PAST_YEAR })}</h3>
            <div className="grid grid-cols-1 gap-3 md:grid-cols-2 lg:grid-cols-3">
              {PAST_PAPERS.filter(p => p.block === block).map(p => {
                const done = sheets[p.id]?.answers.filter(a => a !== null).length ?? 0
                const top = best[p.id]
                return (
                  <Link key={p.id} to={`/dtm/past-papers/${p.id}`} className="glass-panel flex items-center gap-3 p-4 transition hover:bg-white/[0.08] active:scale-[0.99]">
                    <FileText aria-hidden className="h-6 w-6 shrink-0 text-cosmic-mint" />
                    <span className="min-w-0 flex-1">
                      <span className="block text-sm font-bold text-white">{name(p)}</span>
                      <span className="mt-1 block text-[11.5px] text-slate-400">
                        {done && !sheets[p.id].checked ? t('dtm.history.school.answered', { n: done, total: p.key.length }) : t('dtm.history.school.questionsN', { n: p.key.length })}
                      </span>
                    </span>
                    {top && <span className={`shrink-0 text-xs font-semibold ${passedOf(top) ? 'text-cosmic-mint' : 'text-slate-300'}`}>{top.correct}/{top.total}</span>}
                  </Link>
                )
              })}
            </div>
          </div>
          ))}
        </section>
      </AppShell>
    </>
  )
}

export function DtmPastPaper() {
  const { id } = useParams()
  const paper = PAST_PAPERS.find(p => p.id === id)
  if (!paper) return <Navigate to="/dtm/past-papers" replace />
  return (
    <>
      <Cosmos />
      <AppShell><Sheet key={paper.id} paper={paper} /></AppShell>
    </>
  )
}

function Sheet({ paper }: { paper: PastPaper }) {
  const { t } = useTranslation()
  const name = usePaperName()
  const log = useActivity(s => s.log)
  const { sheets, answer, check, reset } = useDtmPast()
  const total = paper.key.length
  const { answers, checked } = sheets[paper.id] ?? { answers: paper.key.map(() => null), checked: false }
  const isRight = (i: number) => answers[i] !== null && 'ABCD'[answers[i]!] === paper.key[i][0]
  const correct = paper.key.filter((_, i) => isRight(i)).length
  const filled = answers.filter(a => a !== null).length

  const submit = () => {
    check(paper.id, { correct, total })
    learnDtm(paper.key.flatMap((_, i) => (answers[i] === null ? [] : [{ id: `past-${paper.id}-${i}`, topic: `${paper.subject}-past`, ok: isRight(i) }])))
    log('quiz_submitted', { source: `dtm_${paper.subject}_past`, paper: paper.id, correct, total })
  }

  return (
    <>
      <div className="flex flex-wrap items-center gap-3">
        <div className="min-w-0 flex-1 basis-56">
          <Link to="/dtm/past-papers" className="text-xs text-slate-300 hover:text-white">← {t('dtm.past.title')}</Link>
          <h1 className="text-lg font-extrabold text-white">{name(paper)}, {PAST_YEAR}</h1>
        </div>
        <a href={paper.pdf} target="_blank" rel="noopener noreferrer" className="btn-ghost inline-flex shrink-0 items-center gap-2">
          {t('dtm.past.openPdf')}<ExternalLink aria-hidden className="h-4 w-4" />
        </a>
      </div>

      <section className="grid min-h-0 flex-1 auto-rows-max gap-5 overflow-auto lg:auto-rows-fr lg:grid-cols-[minmax(0,1fr)_380px] lg:overflow-hidden">
        <div className="hidden min-h-0 overflow-hidden rounded-2xl border border-white/12 bg-white lg:block">
          <iframe src={`${paper.pdf}#navpanes=0&view=FitH`} title={name(paper)} className="h-full w-full border-0" />
        </div>
        <div className="glass-panel min-h-0 p-4 sm:p-5 lg:overflow-auto">
          <h2 className="text-base font-bold text-white">{t('dtm.past.sheet')}</h2>
          {checked ? (
            <p role="status" className="mt-2 text-3xl font-extrabold text-white">{correct}<span className="text-lg text-slate-400"> / {total}</span></p>
          ) : (
            <p className="mt-1 text-[12px] leading-relaxed text-slate-300">
              <span className="lg:hidden">{t('dtm.past.hintPhone')}</span><span className="hidden lg:inline">{t('dtm.past.hint')}</span>
            </p>
          )}
          <ol className="mt-4 flex flex-col gap-3">
            {paper.key.map(([right, note], i) => (
              <li key={i}>
                <div role="group" aria-label={t('dtm.past.questionN', { n: i + 1 })} className="flex items-center gap-2">
                  <span className="w-7 shrink-0 text-sm font-bold text-slate-300">{i + 1}.</span>
                  {[...'ABCD'].map((letter, o) => {
                    const mine = answers[i] === o
                    const tone = checked && letter === right ? 'border-emerald-400 bg-emerald-500/30'
                      : checked && mine ? 'border-rose-400 bg-rose-500/30'
                      : mine ? 'border-cosmic-mint bg-cosmic-mint/30' : 'border-white/15 bg-white/[0.04]'
                    return (
                      <button key={letter} disabled={checked} aria-pressed={mine} onClick={() => answer(paper.id, total, i, o)}
                              className={`h-10 flex-1 rounded-lg border text-sm font-bold text-white transition enabled:hover:bg-white/15 enabled:active:scale-[0.97] ${tone}`}>
                        {letter}
                      </button>
                    )
                  })}
                </div>
                {checked && (
                  <p lang="uz" className={`mt-1.5 pl-9 text-[13px] text-slate-300 ${paper.subject === 'math' ? 'leading-8' : 'leading-relaxed'}`}>
                    <b className={isRight(i) ? 'text-emerald-300' : 'text-rose-300'}>{right}. </b>
                    {paper.subject === 'math' ? <MathText>{note}</MathText> : note}
                  </p>
                )}
              </li>
            ))}
          </ol>
          <div className="mt-5">
            {checked ? <button onClick={() => reset(paper.id)} className="btn-mint w-full">{t('dtm.past.again')}</button>
              : <button onClick={submit} disabled={filled === 0} className="btn-mint w-full disabled:opacity-40">{t('dtm.past.check', { n: filled, total })}</button>}
          </div>
          <p className="mt-3 text-[11.5px] leading-relaxed text-slate-400">{t('dtm.past.keyNote')}</p>
        </div>
      </section>
    </>
  )
}
