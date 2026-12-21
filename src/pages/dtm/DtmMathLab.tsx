// DTM — Matematika laboratoriyasi: 56 ta interaktiv chizma. Sahifa mustaqil HTML
// (public/labs/matematika.html, ichida math.js va three.js), shuning uchun iframe'da ochiladi
// va faqat shu yerga kirilganda yuklanadi. Mavzuga havola: /dtm/math/lab#<mavzu-id>.
import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'

export function DtmMathLab() {
  const { t } = useTranslation()
  const { hash } = useLocation()
  const [ready, setReady] = useState(false)
  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="min-w-0">
          <Link to="/dtm/math" className="text-xs text-slate-300 hover:text-white">← {t('dtm.math.title')}</Link>
          <h1 className="truncate text-lg font-extrabold text-white">{t('dtm.math.lab.title')}</h1>
        </div>
        <div className="relative min-h-0 flex-1 overflow-hidden rounded-2xl border border-white/12 bg-[#0e1120]">
          {!ready && <p className="absolute inset-0 grid place-items-center text-sm text-slate-300">{t('dtm.math.lab.loading')}</p>}
          <iframe src={`/labs/matematika.html${hash}`} title={t('dtm.math.lab.title')} lang="uz" onLoad={() => setReady(true)}
                  className="relative h-full w-full border-0" />
        </div>
      </AppShell>
    </>
  )
}
