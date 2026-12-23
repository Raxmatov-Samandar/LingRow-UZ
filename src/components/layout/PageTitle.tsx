// Brauzer yorlig'idagi sarlavha: ochiq sahifalarda src/data/seo.json dan, ichki sahifalarda — LingRow.
import { useEffect } from 'react'
import { useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import seo from '@/data/seo.json'
import { getLang } from '@/i18n'
import { LANGS } from '@/lib/levelTest'

export function PageTitle() {
  const { pathname } = useLocation(), { i18n } = useTranslation()
  useEffect(() => {
    const test = LANGS.map(l => seo.levelTest[l]).find(p => pathname.startsWith(p.path)), home = (seo.home as Record<string, { title: string } | undefined>)[pathname]
    document.title = test?.title ?? (home && getLang() === 'uz' ? home.title : 'LingRow')
  }, [pathname, i18n.language])
  return null
}
