import { StudentReviews } from './StudentReviews';
import { useEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { PLAY_URL } from '@/lib/contacts';
import { useTranslation } from 'react-i18next';
import { Headset, Mail, ShieldCheck, Smartphone, ArrowRight, Dna, UsersRound, Sparkles } from 'lucide-react';
import '@fontsource-variable/nunito/index.css';

import { Gamepad2, Gauge, GraduationCap, Bot, Hand, Check, RotateCcw } from 'lucide-react';
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher';
import { LandingFooter } from '@/components/layout/LandingFooter';
import { isNativeApp } from '@/lib/platform';
import { getLang } from '@/i18n';
import { testPath } from '@/lib/levelTest';
import { EMAIL_HELLO, EMAIL_SUPPORT, EMAIL_LEGAL, mailto } from '@/lib/contacts';
import './Landing.css';

const headlines = {
  uz: ['Ingliz tilini', 'LingRow bilan', 'o‘rganing.', 'IELTS va DTM imtihonlariga tayyorlaning. AI ustoz bilan mashq qiling, xatolaringizni tahlil qiling va natijangizni kuzating.'],
  en: ['Learn English', 'with LingRow', 'at your pace.', 'Prepare for IELTS and DTM. Practice with your AI tutor, understand your mistakes and track your progress.'],
  ru: ['Учите английский', 'с LingRow', 'в своём темпе.', 'Готовьтесь к IELTS и DTM. Практикуйтесь с ИИ-репетитором, разбирайте ошибки и следите за прогрессом.'],
};

const copy = {
  uz: ['Salomlashish', 'Mini test', 'To‘g‘ri!', 'Yana urinib ko‘ring', 'Keyingi savol', 'Qayta boshlash', 'Salom!'],
  en: ['Say hello', 'Mini quiz', 'Correct!', 'Try again', 'Next question', 'Try again', 'Hello!'],
  ru: ['Поздороваться', 'Мини-тест', 'Верно!', 'Попробуйте ещё раз', 'Далее', 'Повторить', 'Привет!'],
};

function Reader({ words }: {words:string[]}) {
  const [greeting, setGreeting] = useState(false);
  useEffect(() => {
    if (!greeting) return;
    const timer = setTimeout(() => setGreeting(false), 1800);
    return () => clearTimeout(timer);
  }, [greeting]);
  return <div className="lr-reader" data-greeting={greeting}

    onPointerMove={event => {
      if (event.pointerType !== 'mouse') return;
      const bounds = event.currentTarget.getBoundingClientRect();
      const x = (event.clientX - bounds.left) / bounds.width - .5;
      event.currentTarget.style.setProperty('--lean', (x * 3) + 'deg');
    }}
    onPointerLeave={event => event.currentTarget.style.removeProperty('--lean')}>
    <svg className="lr-original" viewBox="0 0 220 302" aria-hidden="true">
      <defs>
        <clipPath id="reader-cover">
          <path d="M0 0H220V161H197L199 209Q200 225 184 227V302H0Z"/>
        </clipPath>
        <linearGradient id="reader-arm" x2="0" y2="1">
          <stop stopColor="#f3a039"/><stop offset=".42" stopColor="#ae500d"/><stop offset="1" stopColor="#642206"/>
        </linearGradient>
        <radialGradient id="reader-palm" cx=".55" cy=".2" r=".8">
          <stop stopColor="#ffb34a"/><stop offset=".56" stopColor="#cf6613"/><stop offset="1" stopColor="#823006"/>
        </radialGradient>
      </defs>
      <path d="M190 179Q216 212 240 177" fill="none" stroke="url(#reader-arm)" strokeWidth="17" strokeLinecap="round"/>
      <path fill="url(#reader-palm)" d="M229 181Q227 173 223 167C220 159 230 156 236 166L240 170Q253 173 267 161C276 155 280 164 274 171Q263 188 242 187Q234 187 229 181Z"/>
      <path d="M245 176Q264 175 275 162" fill="none" stroke="#ffbf66" strokeWidth="2" opacity=".65"/>
      <image href="/mascot-card.png" width="220" height="302" clipPath="url(#reader-cover)"/>
      <g className="lr-blink">
        <ellipse cx="82" cy="136" rx="20" ry="22" fill="#e1ce26"/>
        <ellipse cx="142" cy="135" rx="21" ry="23" fill="#d8cb1d"/>
        <path d="M66 138q15 11 31 -1m29 -1q16 12 31 -2" fill="none" stroke="#613f15" strokeWidth="3" strokeLinecap="round"/>
      </g>
    </svg>
    <img className="lr-cheer" src="/mascot-cheer.png" alt=""/>
    <button className="lr-greet" onClick={() => setGreeting(true)} aria-label={words[0]}>
    <span aria-live="polite"><Hand size={19} />{greeting ? words[6] : words[0]}</span>
    </button>
    {!greeting && !isNativeApp() && <a className="lr-play" href={PLAY_URL} target="_blank" rel="noopener noreferrer" aria-label="LingRow — Google Play" title="LingRow — Google Play">
      <svg viewBox="0 0 48 48" aria-hidden="true">
        <path fill="#4285f4" d="M8 4Q6 5 6 8V40Q6 43 8 44L29 24Z"/>
        <path fill="#34a853" d="M8 4Q10 2 14 4L35 16L27 25Z"/>
        <path fill="#ea4335" d="M8 44Q10 46 14 44L35 32L27 23Z"/>
        <path fill="#fbbc04" d="M27 24L35 16L44 21Q48 24 44 27L35 32Z"/>
      </svg>
    </a>}
  </div>;
}

const questions = [
  {sentence:'She ___ my best friend.', options:['am','is','are'], answer:1},
  {sentence:'They ___ to school every day.', options:['go','goes','going'], answer:0},
  {sentence:'I ___ this book yesterday.', options:['buy','buying','bought'], answer:2},
];

function MiniQuiz({ words }: {words:string[]}) {
  const [index,setIndex] = useState(0);
  const [missed,setMissed] = useState<number[]>([]);
  const [pick,setPick] = useState<number>();
  const q = questions[index];
  const correct = pick === q.answer;
  return <section className="lr-quiz">
    <div className="lr-quiz-title"><Gamepad2/>{words[1]} <strong>0{index+1} / 03</strong></div>
    <div className="lr-progress">{questions.map((item,i) => <i key={item.sentence} className={i < index || (i === index && correct) ? 'filled' : ''}/>)}</div>
    <h2>{correct ? q.sentence.replace('___',q.options[q.answer]) : q.sentence}</h2>
    <div className="lr-options">{q.options.map((option,i) => <button key={option} disabled={correct}
      aria-pressed={pick===i} className={i===pick ? correct ? 'right' : 'wrong' : ''}
      onClick={() => {
        setPick(i);
        if (i !== q.answer && !missed.includes(index)) setMissed([...missed,index]);
      }}><b>{String.fromCharCode(65+i)}</b>{option}{pick===i && correct && <Check size={20}/>}</button>)}</div>
    <div className="lr-result"><p aria-live="polite">{pick !== undefined && words[correct ? 2 : 3]} {correct && index === 2 && <b> · {3-missed.length}/3</b>}</p>
    {correct && <button onClick={() => { if(index === 2) setMissed([]); setPick(undefined); setIndex((index+1)%questions.length) }}>
      {words[index===questions.length-1?5:4]} {index === 2 ? <RotateCcw size={16}/> : <ArrowRight size={16}/>}</button>}</div>
  </section>;
}

function SupportMenu() {
  const { t } = useTranslation();
  const menu = useRef<HTMLDetailsElement>(null);
  useEffect(() => {
    function closeOutside(event: Event) {
      if (menu.current?.open && !menu.current.contains(event.target as Node)) menu.current.open = false;
    }
    function onKey(event: KeyboardEvent) {
      if (event.key === 'Escape' && menu.current?.open) {
        menu.current.open = false;
        menu.current.querySelector('summary')?.focus();
      }
    }
    document.addEventListener('pointerdown', closeOutside);
    document.addEventListener('focusin', closeOutside);
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('pointerdown', closeOutside);
      document.removeEventListener('focusin', closeOutside);
      document.removeEventListener('keydown', onKey);
    };
  }, []);
  const contacts = [
    { Icon: Mail, key: 'contact', email: EMAIL_HELLO, subject: 'Hello LingRow' },
    { Icon: Headset, key: 'support', email: EMAIL_SUPPORT, subject: 'Support request' },
    { Icon: ShieldCheck, key: 'legal', email: EMAIL_LEGAL, subject: 'Legal inquiry' },
  ];
  return <details ref={menu} className="lr-support">
    <summary aria-label={t('footer.supportTitle')} title={t('footer.supportTitle')}><Headset size={21}/></summary>
    <div>
      {contacts.map(({Icon,key,email,subject}) => (
        <a key={key} href={mailto(email, subject)}>
          <Icon size={20} aria-hidden />
          <span><b>{t('footer.'+key+'Title')}</b>{email}<small>{t('footer.'+key+'Hint')}</small></span>
        </a>
      ))}
    </div>
  </details>;
}

export function Landing() {
  const { t, i18n } = useTranslation();
  const [first, accent, last, description] = headlines[i18n.language.split('-')[0] as keyof typeof headlines] ?? headlines.en;
  const words = copy[i18n.language.split('-')[0] as keyof typeof copy] ?? copy.en;
  const lang = i18n.language.split('-')[0];
  const [features, tryIt, note] = lang === 'uz'
    ? ['Imkoniyatlar', 'O‘zingizni sinab ko‘ring', '3 ta savol. Birinchi urinishda nechta to‘g‘ri javob topasiz?']
    : lang === 'ru' ? ['Возможности', 'Проверьте себя', 'Сколько из трёх ответов вы угадаете с первой попытки?']
    : ['Features', 'Test yourself', 'Three questions. How many can you get right on your first try?'];
  const stats = [
    { icon: <GraduationCap/>, title: 'IELTS 4/4', label: t('landing.stats.ieltsSkills') },
    { icon: <Dna/>, title: "Error DNA", label: t('landing.stats.errorDna') },
    { icon: <Bot/>, title: 'AI 24/7', label: t('landing.stats.tutor247') },
    { icon: <UsersRound/>, title: lang==="uz"?"Oila":lang==="ru"?"Семья":"Family", label: t('landing.stats.parentPanel') },
  ];

  return <>

    <div className="lr-welcome">
      <div className="lr-intro">
        <header>
          <strong><img src="/logo.png" alt=""/>LingRow</strong>
          <nav><a href="#features">{features}</a><Link to={testPath(getLang())}>{t('levelTest.nav')}</Link><Link to="/milliy-sertifikat">{t('nav.certificate')}</Link></nav>
          <div className="lr-tools"><LanguageSwitcher /><SupportMenu /><Link to="/login">{t('common.signIn')}</Link></div>
        </header>
        <main>
          <div className="lr-copy">
            <div className="lr-track"><Sparkles size={16}/> English · IELTS · DTM</div>
            <h1>{first} <em>{accent}<svg viewBox="0 0 340 20" aria-hidden><path d="M4 15Q131 -3 335 10M58 17Q175 7 278 14" stroke="currentColor" fill="none" strokeWidth="4" strokeLinecap="round"/></svg></em> {last}</h1>
            <p>{description}</p>
            <div className="lr-actions">
              <Link to="/register">{t('landing.getStarted')} <ArrowRight size={20}/></Link>
              <Link to={testPath(getLang())}><Gauge size={22}/>{t('levelTest.short')}</Link>
            </div>
            {!isNativeApp() && <a className="lr-android" href={PLAY_URL} target="_blank" rel="noopener">
              <Smartphone size={30}/><span><small>{t('landing.appHint')}</small>{t('landing.appLink')}</span>
            </a>}
          </div>
          <div className="lr-scene">
            <div className="lr-lights" aria-hidden>{Array.from({length:22},(_,i)=><i key={i} style={{left:(50+i*17%49)+'%',top:(15+i*31%62)+'%',animationDelay:-i*.42+'s'}}/>)}</div>
            <Reader words={words} />
          </div>
        </main>
      </div>
        <ul className="lr-benefits" id="features">{stats.map(({icon,label,title}) =>
          <li key={label}><b aria-hidden>{icon}</b><div><strong>{title}</strong>{label.replace(/^Error DNA: /i,"")}</div></li>
        )}</ul>
      <div className="lr-practice" id="mini-quiz">
        <div><div className="lr-track"><Sparkles size={17}/> English · A1</div><h2>{tryIt}</h2><p>{note}</p>
          <Link to={testPath(getLang())}>{t('levelTest.short')} <ArrowRight size={18}/></Link>
        </div>
        <MiniQuiz words={words} />
      </div>
      <StudentReviews />
      <LandingFooter compact />
    </div>
  </>;
}

