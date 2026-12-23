// Ulashish rasmining o'zi — make_og.mjs shu sahifani suratga oladi (?lang=uz&level=b1 yoki ?home=1).
import { createRoot } from 'react-dom/client'
import { ShareCard } from '@/components/levelTest/ShareCard'
import { parseLevel } from '@/lib/levelTest'
import type { Lang } from '@/i18n'

const q = new URLSearchParams(location.search)
createRoot(document.getElementById('root')!).render(<ShareCard lang={(q.get('lang') ?? 'uz') as Lang} level={parseLevel(q.get('level') ?? undefined) ?? undefined} home={q.has('home')} />)
