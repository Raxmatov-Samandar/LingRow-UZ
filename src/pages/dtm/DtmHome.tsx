import { useState } from 'react'
import { ArrowRight, Clock, Target, SquareCheck } from 'lucide-react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { useAuth } from '@/store/auth'
import { useActivity } from '@/store/activity'
import { todayResult, useDtmDaily } from '@/store/dtmDaily'
import { ContinueCard } from '@/components/path/parts'
import { useDtmPath } from '@/lib/path/usePath'
import { countSteps } from '@/lib/path/types'
import './DtmHome.css'

const subjects = [
  ['math','math-pi.webp','Algebra va geometriya'],
  ['english','english.webp',"Grammatika va lug‘at"],
  ['native','native-book.webp','O‘zbek tili va adabiyot'],
  ['history','history-scroll.webp','O‘zbekiston va jahon tarixi'],
]
const labels = {
  uz: ['Salom','10 daqiqa','Haftalik faollik','DSCPJSY'],
  ru: ['Привет','10 минут','За неделю','ПВСЧПСВ'],
  en: ['Hello','10 minutes','Weekly activity','MTWTFSS'],
}

const uzDays = ['Dushanba','Seshanba','Chorshanba','Payshanba','Juma','Shanba','Yakshanba']
const uzMonths = ['yanvar','fevral','mart','aprel','may','iyun','iyul','avgust','sentabr','oktabr','noyabr','dekabr']

export function DtmHome() {
  const { t, i18n } = useTranslation()
  const user = useAuth(s => s.user)
  const events = useActivity(s => s.events)
  const daily = useDtmDaily(todayResult)
  const path = useDtmPath()
  const passed = (id: string) => {
    const stage = path.stages.find(s => s.id === id)
    return stage ? countSteps(stage, 'learn') : { done: 0, total: 0 }
  }
  const lang = i18n.language.split('-')[0]
  const [hello,time,weekly,days] = labels[lang as keyof typeof labels] ?? labels.en
  const name = user?.name?.trim().split(' ')[0]
  const today = new Date()
  const monday = new Date(today.getFullYear(), today.getMonth(), today.getDate() - (today.getDay()+6)%7)
  const counts = Array<number>(7).fill(0)
  const hits = Array<number>(7).fill(0)
  const [day, setDay] = useState<number | null>(null)
  const dateLabel = (index: number) => {
    const date = new Date(monday)
    date.setDate(date.getDate() + index)
    // Chrome has no Uzbek date names, so they are written here.
    if (lang === 'uz') return `${uzDays[index]}, ${date.getDate()}-${uzMonths[date.getMonth()]}`
    return date.toLocaleDateString(lang, { weekday: 'long', day: 'numeric', month: 'short' })
  }
  for (const {kind,ts,meta} of events) {
    if (kind !== 'quiz_submitted' || !String(meta?.source).startsWith('dtm_') || ts < +monday || ts > +today) continue
    const index = (new Date(ts).getDay()+6)%7
    counts[index] += Number(meta?.total) || 0
    hits[index] += Number(meta?.correct ?? meta?.score) || 0
  }
  const selected = (values: number[]) => day === null ? values.reduce((a,b)=>a+b,0) : values[day]
  const solved = selected(counts)
  const correct = selected(hits)
  const target = 70
  return <>
    <Cosmos />
    <AppShell>
      <div className="dtm-head">
        <Topbar variant="banner" bannerTitle={name ? hello+', '+name+'!' : hello+'!'} bannerSubtitle={t('dtm.home.title')} />
      </div>
      <section className="dtm-view">
        <div className="dtm-board">
          <div>
            <div className="dtm-hike">
              <div className="dtm-sky" aria-hidden="true">
                {Array.from({length: 19}, (_,i) => <i key={i} style={{
                  left: (3 + (i*37)%93)+'%', top: (4 + (i*17)%22)+'%',
                  animationDelay: -i*.73+'s'
                }}/>)}
              </div>
              <strong>{t('dtm.home.todayLabel')}</strong>
              <h2>{t('dtm.home.todayTitle').split(': ').pop()}</h2>
              <span>{daily
                ? <><SquareCheck size="1.2em"/> {t('dtm.daily.today', { c: daily.correct, n: daily.total })}</>
                : <><Clock size="1.2em"/> {time}</>}</span>
              <Link to="/dtm/daily">{daily ? t('dtm.daily.more') : t('dtm.home.startBtn')} <ArrowRight strokeWidth={3}/></Link>
            </div>
            {path.next && <div className="mt-4"><ContinueCard next={path.next} compact /></div>}
            <h2 className="dtm-heading">{t('dtm.home.subjectsTitle')}</h2>
            <div className="dtm-tiles">
              {subjects.map(([id,img,desc]) =>
                <Link key={id} onPointerMove={event => {
                  if (event.pointerType !== 'mouse') return
                  const card = event.currentTarget
                  const rect = card.getBoundingClientRect()
                  card.style.setProperty('--spot', (event.clientX-rect.left)+'px '+(event.clientY-rect.top)+'px')
                }} to={'/dtm/'+id}>
                  <h3>{t('dtm.subjects.'+id+'.title')}</h3>
                  <p>{lang==='uz'?desc:t('dtm.subjects.'+id+'.desc')}</p>
                  <small>{t('path.topicsDone', { c: passed(id).done, n: passed(id).total })}</small>
                  <ArrowRight/>
                  <img src={'/icons/dtm/'+img} alt=""/>
                </Link>)}
            </div>
          </div>
          <aside>
            <div>
              <h3>{t('dtm.home.stats.target')}</h3>
              <svg viewBox="0 0 200 121" className="mt-2 w-full">
                <defs><linearGradient id="goal"><stop stopColor="#800aff"/><stop offset=".5" stopColor="#fb89ff"/><stop offset="1" stopColor="#aa90ff"/></linearGradient></defs>
                <path d="M12 100 A88 88 0 0 1 188 100" stroke="#5034b7" strokeWidth="18" strokeLinecap="round" fill="none"/>
                <path d="M12 100 A88 88 0 0 1 188 100" stroke="url(#goal)" pathLength="189" strokeDasharray={target+' 189'} strokeWidth="18" strokeLinecap="round" fill="none"/>
                <text x="100" y="85" textAnchor="middle" fontSize="46" fontWeight="800" fill="white">{target}</text>
                <text x="100" y="111" textAnchor="middle" fontSize="22" fill="#c7b7ff">/ 189</text>
              </svg>
            </div>
            <div className="dtm-week">
              <h3>{weekly}</h3>
              <div className="dtm-selection" aria-live="polite">
                {day !== null && <button onClick={() => setDay(null)}>{dateLabel(day)} ×</button>}
              </div>
              <div className="dtm-bars">{counts.map((n,i)=>
                <button key={i} title={dateLabel(i)} aria-label={dateLabel(i)+': '+n}
                        aria-pressed={day === i} onClick={() => setDay(day === i ? null : i)}>
                  <small>{n}</small>
                  <i style={{height: n*65/Math.max(1,...counts)+'%'}}/>{days[i]}
                </button>)}</div>
              <p><SquareCheck color="#41ffe0"/>{t('dtm.home.stats.solved')}<b>{solved}</b></p>
              <p><Target color="#ff9754"/>{t('dtm.home.stats.accuracy')}<b>{solved?Math.round(correct*100/solved)+'%':'—'}</b></p>
            </div>
          </aside>
        </div>
      </section>
    </AppShell>
  </>
}
