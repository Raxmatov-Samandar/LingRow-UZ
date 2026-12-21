import { InlineIcon } from '../../components/ui/InlineIcon'
// =============================================================================
// DTM subject pages — three core subjects per Uzbekistan university entrance
// exam: Mathematics, English, Native language (Ona tili va Adabiyot), History (Tarix).
// Plus Mock Tests, Past Papers and personal Stats.
//
// Each subject page follows the same shell. Real exercises will be wired in
// once content (PDFs, structured questions) is uploaded via Dev Panel.
// =============================================================================
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { BookOpen } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { useHistorySchool } from '@/store/historySchool'
import { useEnglishLessons, useMathLessons, useNativeLessons, type LessonStore } from '@/store/mathLessons'
import { ENGLISH_TOPICS } from '@/data/dtm/englishLessons'
import { NATIVE_TOPICS } from '@/data/dtm/nativeLessons'
import { topicQuestions, type LessonTopic } from '@/data/dtm/lesson'
import { MATH_PLANNED, MATH_SECTIONS, MATH_TOPICS } from '@/data/dtm/math'
import { READY_BOOKS, bookTopics, passedOf } from '@/data/dtm/school'

interface Topic { titleKey: string; descKey: string; count: number; to?: string }

function Shell({ titleKey, subtitleKey, accent, emoji, image, topics = [], ctaTo, ctaKey, children }: {
  titleKey:    string
  subtitleKey: string
  accent:      string
  emoji:       string
  image?:      string
  topics?:     Topic[]
  ctaTo:       string
  ctaKey:      string
  /** Mavzular to'ri o'rniga chiqadigan blok (Tarix: darsliklar). */
  children?:   React.ReactNode
}) {
  const { t } = useTranslation()
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner"
                bannerImage={image}
                bannerEmoji={image ? undefined : emoji}
                bannerTitle={t(titleKey)} bannerSubtitle={t(subtitleKey)} />

        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 [&>*]:shrink-0">
          {/* Hero */}
          <div className="glass-panel p-6 flex flex-col md:flex-row items-start md:items-center gap-5"
               style={{ background: `linear-gradient(120deg, ${accent}, transparent 70%)` }}>
            {image ? (
              <img src={image} alt="" className="w-24 h-24 rounded-2xl object-cover border border-white/12 shrink-0" />
            ) : (
              <div className="text-6xl"><InlineIcon>{emoji}</InlineIcon></div>
            )}
            <div className="flex-1">
              <h2 className="text-2xl font-extrabold text-white">{t(titleKey)}</h2>
              <p className="mt-1.5 text-sm text-slate-300 leading-relaxed max-w-2xl">{t(subtitleKey)}</p>
            </div>
            <Link to={ctaTo} className="btn-mint shrink-0">{t(ctaKey)}</Link>
          </div>

          {children ?? (
            <div>
              <h3 className="text-base font-bold text-white mb-3">{t('dtm.shell.topics')}</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                {topics.map((tp, i) => (
                  <Link key={i} to={tp.to ?? '#'} onClick={e => { if (!tp.to) e.preventDefault() }}
                        className="glass-panel p-4 hover:bg-white/[0.05] transition group cursor-pointer block">
                    <div className="flex items-center justify-between">
                      <p className="text-sm font-bold text-white">{t(tp.titleKey)}</p>
                      <span className="text-[10px] px-2 py-0.5 rounded-full bg-cosmic-mint/15 text-cosmic-mint font-bold border border-cosmic-mint/30">
                        {tp.count}
                      </span>
                    </div>
                    <p className="mt-1.5 text-[11.5px] text-slate-400 leading-relaxed">{t(tp.descKey)}</p>
                    <div className="mt-3 h-1 rounded-full bg-white/8 overflow-hidden">
                      <div className="h-full w-0 bg-gradient-to-r from-cosmic-mint to-cosmic-sky group-hover:w-1/4 transition-all duration-500" />
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          )}

          {!children && !topics.some(tp => tp.to) && (
            <p className="text-[11px] text-slate-500 italic text-center mt-2">
              {t('dtm.shell.comingSoon')}
            </p>
          )}
        </section>
      </AppShell>
    </>
  )
}

// ───────────────────── Mathematics ─────────────────────
export function DtmMath() {
  const results = useMathLessons(s => s.results)
  const start = MATH_TOPICS.find(tp => !passedOf(results[tp.id])) ?? MATH_TOPICS[0]
  return (
    <Shell
      titleKey="dtm.math.title"
      subtitleKey="dtm.math.subtitle"
      emoji="🔢"
      image="/icons/dtm/math-pi.webp"
      accent="rgba(90,169,255,0.10)"
      ctaTo={`/dtm/math/${start.n}`}
      ctaKey="dtm.math.startLesson"
    >
      <MathTopics />
    </Shell>
  )
}

/** Tayyor mavzular ro'yxati va har birining eng yaxshi natijasi. */
function MathTopics() {
  const { t } = useTranslation()
  const results = useMathLessons(s => s.results)
  return (
    <div className="space-y-6">
      {MATH_SECTIONS.map(({ section, topics }, i) => (
        <div key={section}>
          <div className="flex items-center gap-3 flex-wrap mb-3">
            <h3 className="text-base font-bold text-white">{t('dtm.math.section', { n: section })}</h3>
            {i === 0 && (
              <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-cosmic-mint/15 text-cosmic-mint font-bold border border-cosmic-mint/30">
                {t('dtm.math.ready', { n: MATH_TOPICS.length, total: MATH_PLANNED })}
              </span>
            )}
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2.5">
            {topics.map(topic => {
              const best = results[topic.id]
              return (
                <Link key={topic.id} to={`/dtm/math/${topic.n}`}
                      className="glass-panel flex items-center gap-3 p-3 hover:bg-white/[0.08] active:scale-[0.99] transition">
                  <span className="grid place-items-center w-8 h-8 shrink-0 rounded-lg bg-white/[0.06] text-[13px] font-bold text-cosmic-mint">{topic.n}</span>
                  <span className="flex-1 text-[13px] leading-snug text-slate-100" lang="uz">{topic.title}</span>
                  <span className={`shrink-0 text-[11px] font-semibold ${passedOf(best) ? 'text-cosmic-mint' : 'text-slate-400'}`}>
                    {best ? `${best.correct}/${best.total}` : t('dtm.history.school.questionsN', { n: topic.questions.length })}
                  </span>
                </Link>
              )
            })}
          </div>
        </div>
      ))}
    </div>
  )
}

// ───────────────────── English, Native ─────────────────────
export function DtmEnglish() {
  return <LessonSubjectPage subject="english" topics={ENGLISH_TOPICS} store={useEnglishLessons} emoji="📖" image="/icons/dtm/english.webp" accent="rgba(126,247,211,0.10)" />
}

export function DtmNative() {
  return <LessonSubjectPage subject="native" topics={NATIVE_TOPICS} store={useNativeLessons} emoji="✍️" image="/icons/dtm/native-book.webp" accent="rgba(167,139,250,0.10)" />
}

/** Mavzular ro'yxati: har kartada savollar soni yoki eng yaxshi natija. */
function LessonSubjectPage({ subject, topics, store: useLessons, emoji, image, accent }: {
  subject: 'english' | 'native'
  topics: LessonTopic[]
  store: LessonStore
  emoji: string
  image: string
  accent: string
}) {
  const { t } = useTranslation()
  const results = useLessons(s => s.results)
  const start = topics.find(tp => !passedOf(results[tp.id])) ?? topics[0]
  return (
    <Shell
      titleKey={`dtm.${subject}.title`}
      subtitleKey={`dtm.${subject}.subtitle`}
      emoji={emoji}
      image={image}
      accent={accent}
      ctaTo={`/dtm/${subject}/${start.id}`}
      ctaKey="dtm.math.startLesson"
    >
      <div>
        <h3 className="text-base font-bold text-white mb-3">{t('dtm.shell.topics')}</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {topics.map((tp, i) => {
            const best = results[tp.id]
            return (
              <Link key={tp.id} to={`/dtm/${subject}/${tp.id}`}
                    className="glass-panel flex items-start gap-3 p-4 hover:bg-white/[0.08] active:scale-[0.99] transition">
                <span className="grid place-items-center w-8 h-8 shrink-0 rounded-lg bg-white/[0.06] text-[13px] font-bold text-cosmic-mint">{i + 1}</span>
                <span className="flex-1 min-w-0">
                  <span className="block text-sm font-bold text-white">{t(`dtm.${subject}.t.${tp.id}`)}</span>
                  <span className="mt-1 block text-[11.5px] text-slate-400 leading-relaxed">{t(`dtm.${subject}.t.${tp.id}Desc`)}</span>
                </span>
                <span className={`shrink-0 text-[11px] font-semibold ${passedOf(best) ? 'text-cosmic-mint' : 'text-slate-400'}`}>
                  {best ? `${best.correct}/${best.total}` : t('dtm.history.school.questionsN', { n: topicQuestions(tp).length })}
                </span>
              </Link>
            )
          })}
        </div>
      </div>
    </Shell>
  )
}

// ───────────────────── History (Tarix) ─────────────────────
export function DtmHistory() {
  return (
    <Shell
      titleKey="dtm.history.title"
      subtitleKey="dtm.history.subtitle"
      emoji="🏛️"
      image="/icons/dtm/history-scroll.webp"
      accent="rgba(246,196,83,0.10)"
      ctaTo="/dtm/history/test"
      ctaKey="dtm.history.startDrill"
    >
      <HistoryBooks />
    </Shell>
  )
}

/** 5–11-sinf darsliklari: har sinf — bitta karta, ichida kitoblar va o'zlashtirish hisobi. */
function HistoryBooks() {
  const { t } = useTranslation()
  const results = useHistorySchool(s => s.results)
  const grades = [...new Set(READY_BOOKS.map(b => b.grade))]
  const total = READY_BOOKS.reduce((n, b) => n + bookTopics(b.data!).length, 0)
  return (
    <div>
      <div className="flex items-center gap-3 flex-wrap">
        <h3 className="text-base font-bold text-white">{t('dtm.history.school.books')}</h3>
        <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-cosmic-mint/15 text-cosmic-mint font-bold border border-cosmic-mint/30">
          {t('dtm.history.school.cardCount', { g: READY_BOOKS.length, n: total })}
        </span>
      </div>
      <p className="mt-1 mb-3 text-[12px] text-slate-400 leading-relaxed">{t('dtm.history.school.sub')}</p>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        {grades.map(g => (
          <div key={g} className="glass-panel p-4">
            <p className="mb-2 text-sm font-bold text-white">{t('dtm.textbooks.grade', { n: g })}</p>
            <div className="flex flex-col gap-1.5">
              {READY_BOOKS.filter(b => b.grade === g).map(b => {
                const topics = bookTopics(b.data!)
                const done = topics.filter(tp => passedOf(results[tp.id])).length
                return (
                  <Link key={b.id} to={`/dtm/history/school?book=${b.id}`}
                        className="flex items-center gap-2.5 rounded-lg border border-white/10 bg-white/[0.03] px-3 py-2.5
                                   hover:bg-white/[0.08] active:scale-[0.99] transition">
                    <BookOpen className="w-4 h-4 shrink-0 text-cosmic-mint" />
                    <span lang="uz" className="flex-1 text-[13px] leading-snug text-slate-100">{b.subject}</span>
                    <span title={t('dtm.history.school.progress', { done, total: topics.length })}
                          className="shrink-0 text-[11px] font-semibold text-slate-400">
                      {done}/{topics.length}
                    </span>
                  </Link>
                )
              })}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

// ───────────────────── Mock Tests ─────────────────────
export function DtmMock() {
  return (
    <Shell
      titleKey="dtm.mock.title"
      subtitleKey="dtm.mock.subtitle"
      emoji="🎯"
      image="/icons/dtm/mock.png"
      accent="rgba(251,191,36,0.10)"
      ctaTo="/dtm/mock"
      ctaKey="dtm.mock.startDrill"
      topics={[
        { titleKey: 'dtm.mock.t.full',  descKey: 'dtm.mock.t.fullDesc',  count: 0 },
        { titleKey: 'dtm.mock.t.mini',  descKey: 'dtm.mock.t.miniDesc',  count: 0 },
        { titleKey: 'dtm.mock.t.timed', descKey: 'dtm.mock.t.timedDesc', count: 0 },
      ]}
    />
  )
}

// ───────────────────── Past Papers ─────────────────────
export function DtmPastPapers() {
  return (
    <Shell
      titleKey="dtm.past.title"
      subtitleKey="dtm.past.subtitle"
      emoji="🗂️"
      image="/icons/dtm/archive.jpg"
      accent="rgba(148,163,184,0.10)"
      ctaTo="/dtm/past-papers"
      ctaKey="dtm.past.startDrill"
      topics={[
        { titleKey: 'dtm.past.t.y2025', descKey: 'dtm.past.t.yDesc', count: 0 },
        { titleKey: 'dtm.past.t.y2024', descKey: 'dtm.past.t.yDesc', count: 0 },
        { titleKey: 'dtm.past.t.y2023', descKey: 'dtm.past.t.yDesc', count: 0 },
        { titleKey: 'dtm.past.t.y2022', descKey: 'dtm.past.t.yDesc', count: 0 },
      ]}
    />
  )
}

// ───────────────────── Stats ─────────────────────
export function DtmStats() {
  const { t } = useTranslation()
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="📊" bannerTitle={t('dtm.stats.title')} bannerSubtitle={t('dtm.stats.subtitle')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 [&>*]:shrink-0">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <Tile label={t('dtm.stats.solved')}     value="0" />
            <Tile label={t('dtm.stats.accuracy')}   value="—" />
            <Tile label={t('dtm.stats.streak')}     value="0" />
            <Tile label={t('dtm.stats.predicted')}  value="—" />
          </div>
          <div className="glass-panel p-6 text-center text-sm text-slate-400">
            {t('dtm.stats.empty')}
          </div>
        </section>
      </AppShell>
    </>
  )
}

function Tile({ label, value }: { label: string; value: string }) {
  return (
    <div className="glass-panel p-5">
      <p className="text-3xl font-extrabold text-white">{value}</p>
      <p className="text-xs uppercase tracking-wider text-cosmic-mint mt-1.5 font-bold">{label}</p>
    </div>
  )
}
