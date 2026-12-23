// Ulashiladigan rasm (1200 × 630). Tayyor JPG'lar scripts/og/make_og.mjs bilan shu komponentdan olinadi.
import '@fontsource-variable/nunito/index.css'
import '@/pages/LevelTest.css'
import seo from '@/data/seo.json'
import type { Lang } from '@/i18n'
import { LEVEL_NAMES, type LevelName } from '@/lib/levelTest'
import { BookStairs } from './BookStairs'

const TEXT: Record<Lang, { my: string; ask: string; home: [string, string]; test: [string, string] }> = {
  uz: { my: 'Ingliz tili darajam', ask: 'Sizniki-chi? Bepul test, 5 daqiqa', home: ['Ingliz tili, IELTS va DTM', "O'zbekcha tushuntirish bilan, bepul"], test: ['Ingliz tili darajangizni bepul biling', "10–20 ta savol, ro'yxatdan o'tish shart emas"] },
  ru: { my: 'Мой уровень английского', ask: 'А ваш? Бесплатный тест, 5 минут', home: ['Английский, IELTS и DTM', 'Бесплатно'], test: ['Узнайте свой уровень английского', '10–20 вопросов, бесплатно и без регистрации'] },
  en: { my: 'My English level', ask: "What's yours? Free test, 5 minutes", home: ['English, IELTS and DTM', 'Free'], test: ['Find your English level for free', '10–20 questions, no sign-up'] },
}

export function ShareCard({ lang, level, home }: { lang: Lang; level?: LevelName; home?: boolean }) {
  const t = TEXT[lang], at = level ? LEVEL_NAMES.indexOf(level) : home ? 4 : 2
  const [head, sub] = home ? t.home : t.test
  return (
    <div className="lt-card" data-ready>
      <div className="lt-card-text">
        <p className="lt-card-brand"><img src="/logo.png" alt="" />LingRow</p>
        {level ? <><p className="lt-card-my">{t.my}</p><p className="lt-card-level">{level}</p><p className="lt-card-sub">{t.ask}</p></>
          : <><p className="lt-card-head">{head}</p><p className="lt-card-sub">{sub}</p></>}
        <p className="lt-card-url">{seo.site.replace('https://www.', '')}{home ? '' : seo.levelTest[lang].path}</p>
      </div>
      <BookStairs at={at} lit={LEVEL_NAMES.map((_, i) => (i <= at ? 1 : 0))} cheer={!!level} title="" />
    </div>
  )
}
