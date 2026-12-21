// DTM — mock testlar: to'liq imtihon, mini mock, fan bo'yicha test va oxirgi natijalar.
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { DTM_SUBJECTS, type DtmSubject } from '@/data/dtm/bank'
import type { MockMode } from '@/data/dtm/mock'
import { useDtmMock, type MockResult } from '@/store/dtmMock'

export function DtmMock() {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const { exam, results, start, cancel } = useDtmMock()
  const [first, setFirst] = useState<DtmSubject>('math')
  const [second, setSecond] = useState<DtmSubject>('english')
  const [single, setSingle] = useState<DtmSubject>('math')
  const [sure, setSure] = useState(false)
  const active = exam && !exam.finishedAt ? exam : null

  const go = (mode: MockMode, subjects: DtmSubject[]) => {
    start(mode, subjects)
    navigate('/dtm/mock/exam')
  }
  // Ikki mutaxassislik fani bir xil bo'lolmaydi: band fan tanlansa, o'rni almashadi.
  const pickFirst = (s: DtmSubject) => { if (s === second) setSecond(first); setFirst(s) }
  const pickSecond = (s: DtmSubject) => { if (s === first) setFirst(second); setSecond(s) }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage="/icons/dtm/mock.png" bannerTitle={t('dtm.mock.title')} bannerSubtitle={t('dtm.mock.subtitle')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 pb-6 [&>*]:shrink-0">
          {active && (
            <div className="glass-panel p-5 flex flex-wrap items-center gap-4">
              <div className="min-w-0 flex-1 basis-56">
                <p className="text-base font-bold text-white">{t('dtm.mock.unfinished')}: {t(`dtm.mock.t.${active.mode}`)}</p>
                <p className="mt-1 text-xs text-slate-300">
                  {t('dtm.history.school.answered', { n: active.answers.filter(a => a !== null).length, total: active.items.length })}
                </p>
              </div>
              <Link to="/dtm/mock/exam" className="btn-mint">{t('dtm.mock.resume')}</Link>
              <button onClick={() => { if (sure) cancel(); setSure(!sure) }} className="btn-ghost">
                {sure ? t('dtm.mock.cancelSure') : t('dtm.mock.cancel')}
              </button>
            </div>
          )}

          <div className="grid gap-4 lg:grid-cols-3">
            <Card mode="full" disabled={!!active} onStart={() => go('full', [first, second])}>
              <Pick label={t('dtm.mock.first')} value={first} onChange={pickFirst} />
              <Pick label={t('dtm.mock.second')} value={second} onChange={pickSecond} />
            </Card>
            <Card mode="mini" disabled={!!active} onStart={() => go('mini', [])} />
            <Card mode="timed" disabled={!!active} onStart={() => go('timed', [single])}>
              <Pick label={t('dtm.mock.subject')} value={single} onChange={setSingle} />
            </Card>
          </div>

          <div>
            <h3 className="mb-3 text-base font-bold text-white">{t('dtm.mock.results')}</h3>
            {results.length ? (
              <ul className="grid gap-2">{results.slice(0, 10).map(r => <Row key={r.finishedAt} r={r} />)}</ul>
            ) : (
              <p className="glass-panel p-5 text-sm text-slate-300">{t('dtm.mock.noResults')}</p>
            )}
          </div>
        </section>
      </AppShell>
    </>
  )
}

function Card({ mode, disabled, onStart, children }: { mode: MockMode; disabled: boolean; onStart: () => void; children?: React.ReactNode }) {
  const { t } = useTranslation()
  return (
    <div className="glass-panel flex flex-col gap-3 p-5">
      <h3 className="text-lg font-extrabold text-white">{t(`dtm.mock.t.${mode}`)}</h3>
      <p className="text-[13px] leading-relaxed text-slate-300">{t(`dtm.mock.t.${mode}Desc`)}</p>
      {children}
      <button onClick={onStart} disabled={disabled} className="btn-mint mt-auto self-start disabled:opacity-40 disabled:cursor-not-allowed">
        {t('dtm.mock.startDrill')}
      </button>
    </div>
  )
}

function Pick({ label, value, onChange }: { label: string; value: DtmSubject; onChange: (s: DtmSubject) => void }) {
  const { t } = useTranslation()
  return (
    <label className="flex flex-col gap-1 text-xs text-slate-300">
      {label}
      <select value={value} onChange={e => onChange(e.target.value as DtmSubject)}
              className="rounded-xl border border-white/15 bg-[#17123f] px-3 py-2.5 text-sm font-semibold text-white">
        {DTM_SUBJECTS.map(s => <option key={s} value={s}>{t(`dtm.subjects.${s}.title`)}</option>)}
      </select>
    </label>
  )
}

function Row({ r }: { r: MockResult }) {
  const { t } = useTranslation()
  const d = new Date(r.finishedAt)
  const two = (n: number) => String(n).padStart(2, '0')
  return (
    <li className="glass-panel flex items-center gap-3 px-4 py-3 text-sm">
      <span className="min-w-0 flex-1">
        <span className="block font-bold text-white">
          {t(`dtm.mock.t.${r.mode}`)}{r.mode === 'timed' && `: ${t(`dtm.subjects.${r.parts[0].subject}.title`)}`}
        </span>
        <span className="block text-xs text-slate-400">
          {two(d.getDate())}.{two(d.getMonth() + 1)}.{d.getFullYear()} · {t('dtm.mock.minutes', { n: r.minutes })}
        </span>
      </span>
      <span className="text-right">
        <span className="block font-extrabold text-cosmic-mint">{r.mode === 'full' ? t('dtm.mock.ball', { n: r.score, max: r.max }) : `${r.correct}/${r.total}`}</span>
        <span className="block text-xs text-slate-400">{Math.round((r.correct * 100) / r.total)}%</span>
      </span>
    </li>
  )
}
