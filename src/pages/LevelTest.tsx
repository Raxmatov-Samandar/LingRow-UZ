// Ochiq daraja testi: akkauntsiz ishlanadi. Kirish → test → natija va ulashish.
import { useEffect, useRef, useState } from 'react'
import { Link, useLocation, useNavigate, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { useQuery } from '@tanstack/react-query'
import { Copy, Image as ImageIcon, RotateCcw, Send } from 'lucide-react'
import '@fontsource-variable/nunito/index.css'
import { BookStairs } from '@/components/levelTest/BookStairs'
import { LandingFooter } from '@/components/layout/LandingFooter'
import { PaperQuestion } from '@/components/path/PaperQuestion'
import { loadPlacement, PlacementRun, type PlacementReport } from '@/components/path/PlacementTest'
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher'
import { getLang } from '@/i18n'
import {
  between, countLevelTest, LEVEL_NAMES, lessonLevel, levelName, parseLevel, pathLang, shareImage, shareText, shareUrl, testPath, useLevelTest,
  type LevelResult,
} from '@/lib/levelTest'
import { lessonTitle } from '@/lib/path/useLearner'
import { topicOf } from '@/lib/skills'
import { useAuth } from '@/store/auth'
import './LevelTest.css'

/** IELTS bilan taxminiy moslik (ielts.org jadvali): B1 dan past darajaga band berilmaydi. */
const IELTS = [null, null, '4.0–5.0', '5.5–6.5', '7.0–8.0'] as const

export function LevelTest() {
  const { t, i18n } = useTranslation()
  const { pathname } = useLocation()
  const navigate = useNavigate()
  const friend = parseLevel(useParams().level)
  const user = useAuth(s => s.user)
  const saved = useLevelTest(s => s.result)
  const [view, setView] = useState<'intro' | 'test' | 'result'>('intro')
  const top = useRef<HTMLDivElement>(null)

  // Til almashtirilsa, manzil ham o'sha tildagi sahifaga o'tadi (manzildagi tilni i18n/index.ts o'zi oladi).
  useEffect(() => { if (getLang() !== pathLang(pathname)) navigate(testPath(getLang(), friend ?? undefined), { replace: true }) }, [i18n.language, pathname]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { if (friend) countLevelTest('shared_visit', pathLang(pathname), friend) }, []) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { top.current?.scrollTo({ top: 0 }) }, [view])

  const start = () => { countLevelTest('start', getLang()); setView('test') }
  return (
    <div className="lt-page" ref={top}>
      <header className="lt-wrap lt-top">
        <Link to={user ? '/home' : '/'} className="lt-brand"><img src="/logo.png" alt="" />LingRow</Link>
        <div><LanguageSwitcher />{!user && <Link to="/login">{t('common.signIn')}</Link>}</div>
      </header>
      {view === 'test' ? <Run onEnd={() => setView('result')} /> : view === 'result' && saved ? <Result result={saved} onAgain={start} /> : (
        <>
          <main className="lt-wrap lt-hero">
            <div>
              {friend && <p className="lt-dare">{t('levelTest.dare', { level: friend })}</p>}
              <h1>{t('levelTest.title')}</h1>
              <p>{t('levelTest.lead')}</p>
              <button type="button" className="lt-btn main" onClick={start}>{t('levelTest.start')}</button>
              {saved && <button type="button" className="lt-last" onClick={() => setView('result')}>{t('levelTest.last', { level: levelName(saved.passed) })}</button>}
            </div>
            <BookStairs at={friend ? LEVEL_NAMES.indexOf(friend) : 0} lit={LEVEL_NAMES.map((_, i) => (friend ? (i <= LEVEL_NAMES.indexOf(friend) ? 1 : 0.35) : 1))} title={t('levelTest.stairs')} />
          </main>
          <section className="lt-wrap lt-about">
            <h2>{t('levelTest.levelsTitle')}</h2>
            <dl className="lt-levels">
              {LEVEL_NAMES.map((l, i) => (
                <div key={l}><dt>{l}</dt><dd>{t(`levelTest.can.${l}`)}</dd><dd>{IELTS[i] ? t('levelTest.ielts', { band: IELTS[i] }) : ''}</dd></div>
              ))}
            </dl>
          </section>
          <section className="lt-wrap lt-about">
            <h2>{t('levelTest.howTitle')}</h2>
            <p>{t('levelTest.how')}</p>
            <p>{t('levelTest.limits')}</p>
          </section>
        </>
      )}
      <LandingFooter compact />
    </div>
  )
}

function Run({ onEnd }: { onEnd: () => void }) {
  const { t } = useTranslation()
  const { data, isError } = useQuery({ queryKey: ['placement'], queryFn: loadPlacement, staleTime: Infinity })
  const level = useAuth(s => s.onboarding.level)
  const save = useLevelTest(s => s.save)
  const [shares, setShares] = useState<number[] | null>(null)

  const finish = ({ passed, shares, answers }: PlacementReport) => {
    const wrong = answers.filter(a => !a.ok).sort((a, b) => a.stage - b.stage)
    const result: LevelResult = {
      passed, shares, at: Date.now(), correct: answers.length - wrong.length, total: answers.length,
      weak: [...new Set(wrong.flatMap(a => { const l = topicOf(a.question.id); return l && lessonTitle(l) ? [l] : [] }))].slice(0, 3),
      mistakes: wrong.map(({ question: q, picked }) => ({ id: q.id, prompt: q.prompt, options: q.options, answer: q.options[q.correctIndex], picked, explanation: q.explanation })),
    }
    save(result)
    countLevelTest('finish', getLang(), levelName(passed))
    onEnd()
  }
  // Boshida hamma zina bir xil xira; javoblar kelgani sari o'tilgani aniqlangan zinalar yorishadi.
  const lit = LEVEL_NAMES.map((_, i) => (shares ? shares.slice(i + 1).reduce((a, b) => a + b, 0) : 0.25))
  const at = shares ? shares.indexOf(Math.max(...shares)) - 1 : -1
  return (
    <main className="lt-run">
      <BookStairs at={at} lit={lit} title={t('levelTest.stairs')} />
      {!data ? <p role="status" className="lt-note text-center">{isError ? t('path.loadError') : t('common.loading')}</p>
        : <PlacementRun stages={data.stages} level={level} onProgress={setShares} onEnd={finish} />}
      <p className="lt-note">{t('levelTest.runHint')}</p>
    </main>
  )
}

function Result({ result, onAgain }: { result: LevelResult; onAgain: () => void }) {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const user = useAuth(s => s.user), setLevel = useAuth(s => s.setLevel)
  const [note, setNote] = useState('')
  const lang = getLang(), level = levelName(result.passed), at = LEVEL_NAMES.indexOf(level), near = between(result)
  const url = shareUrl(lang, level), text = shareText(lang, level)
  const shared = () => countLevelTest('share', lang, level)
  const say = (m: string) => { setNote(m); window.setTimeout(() => setNote(''), 2500) }

  const copy = async () => {
    try { await navigator.clipboard.writeText(`${text}\n${url}`); shared(); say(t('levelTest.copied')) } catch { say(t('levelTest.copyFailed')) }
  }
  const picture = async () => {
    try {
      const file = new File([await (await fetch(shareImage(lang, level))).blob()], `LingRow-${level}.jpg`, { type: 'image/jpeg' })
      shared()
      if (navigator.canShare?.({ files: [file] }) && matchMedia('(pointer: coarse)').matches) return await navigator.share({ files: [file], text: `${text}\n${url}` })
      const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(file), download: file.name })
      a.click()
      window.setTimeout(() => URL.revokeObjectURL(a.href), 5000)
    } catch (e) { if ((e as Error).name !== 'AbortError') say(t('levelTest.pictureFailed')) }
  }
  const learn = () => { if (user && user.role !== 'parent') { setLevel(lessonLevel(result.passed)); navigate(`/learn/${lessonLevel(result.passed)}`) } else navigate(user ? '/parent' : '/register') }

  return (
    <main className="lt-wrap" data-testid="level-result">
      <section className="lt-result">
        <div>
          <h1>{t('levelTest.yours')} <b>{level}</b></h1>
          <p className="lt-can">{t(result.passed ? `levelTest.can.${level}` : 'levelTest.fromZero')}</p>
          <p className="lt-meta">
            {near && <>{t('levelTest.between', { a: [level, near].sort()[0], b: [level, near].sort()[1] })} </>}
            {IELTS[at] && <>{t('levelTest.ielts', { band: IELTS[at] })}. </>}
            {t('levelTest.score', { c: result.correct, n: result.total })}
          </p>
          <div className="lt-row">
            <button type="button" className="lt-btn main" onClick={learn}>{t(user ? 'levelTest.learnUser' : 'levelTest.learn', { level })}</button>
            <a className="lt-btn telegram" target="_blank" rel="noopener noreferrer" onClick={shared} href={`https://t.me/share/url?url=${encodeURIComponent(url)}&text=${encodeURIComponent(text)}`}><Send aria-hidden size={19} />{t('levelTest.telegram')}</a>
          </div>
          <div className="lt-row small">
            <button type="button" className="lt-btn" onClick={picture}><ImageIcon aria-hidden size={17} />{t('levelTest.picture')}</button>
            <button type="button" className="lt-btn" onClick={copy}><Copy aria-hidden size={17} />{t('levelTest.copy')}</button>
          </div>
          <p role="status" className="lt-note min-h-[1.5em]">{note || (!user ? t('levelTest.kept') : '')}</p>
        </div>
        <BookStairs at={at} lit={LEVEL_NAMES.map((_, i) => (i <= at ? 1 : 0))} cheer title={t('levelTest.stairsAt', { level })} />
      </section>
      <section className="lt-next">
        <div>
          <h2>{t(result.weak.length ? 'levelTest.weakTitle' : 'levelTest.nextTitle')}</h2>
          {result.weak.length ? <ul>{result.weak.map(l => <li key={l} lang="uz">{lessonTitle(l)}</li>)}</ul> : <p className="mt-2.5">{t('levelTest.noWeak')}</p>}
        </div>
        <div>
          <h2>{t('levelTest.whatTitle')}</h2>
          <p className="mt-2.5">{t('levelTest.limits')}</p>
          <button type="button" className="lt-last" onClick={onAgain}><RotateCcw aria-hidden size={15} className="mr-1.5 inline align-[-2px]" />{t('levelTest.again')}</button>
        </div>
      </section>
      {result.mistakes.length > 0 && (
        <details className="lt-review">
          <summary>{t('levelTest.mistakes', { n: result.mistakes.length })}</summary>
          <div className="paper-panel !p-3 sm:!p-5">
            {result.mistakes.map((m, i) => (
              <PaperQuestion key={m.id} num={i + 1} prompt={m.prompt} options={m.options} value={m.picked} onChange={() => {}} checked={{ right: false, answer: m.answer, explain: m.explanation }} />
            ))}
          </div>
        </details>
      )}
    </main>
  )
}
