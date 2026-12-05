import { useId } from 'react';
import './book-character.css';

/** Front portrait and articulated side view share the same 220 × 302 registration. */
export function BookCharacter({ recovering, onRecovered }: { recovering: boolean; onRecovered: () => void }) {
  const id = useId().replace(/:/g, '');
  const paint = (name: string) => `url(#${id}-${name})`;
  return <svg className="book-character" viewBox="0 0 220 302" aria-hidden="true">
    <defs>
      <linearGradient id={id+'-cover'} x2=".45" y2="1" gradientUnits="objectBoundingBox">
        <stop stopColor="#b1d922"/><stop offset=".52" stopColor="#f0CE10"/><stop offset=".95" stopColor="#ffbd08"/><stop offset="1" stopColor="#b27600"/>
      </linearGradient>
      <linearGradient id={id+'-spine'}><stop stopColor="#467814"/><stop offset=".5" stopColor="#83b20d"/><stop offset="1" stopColor="#aac61c"/></linearGradient>
      <linearGradient id={id+'-boot'}><stop stopColor="#673407"/><stop offset=".58" stopColor="#a75b10"/><stop offset="1" stopColor="#713604"/></linearGradient>
      <linearGradient id={id+'-paper'}><stop stopColor="#b7823a"/><stop offset=".42" stopColor="#ffebbc"/><stop offset="1" stopColor="#fff8de"/></linearGradient>
      <linearGradient id={id+'-lid'} x2="0" y2="1"><stop stopColor="#bcc21d"/><stop offset="1" stopColor="#dfc718"/></linearGradient>
      <clipPath id={id+'-upper'}><path d="M0 0h220v246h-63v-4H63v12H0z"/></clipPath>
    </defs>
    <g className="book-regular">
    <g className="book-front">
      <g className="book-standing">
      <image href="/mascot-card.png" width="220" height="302"/>
      <g className="book-lids" fill={paint('lid')}>
        <ellipse cx="82" cy="136" rx="20" ry="22"/><ellipse cx="142" cy="135" rx="21" ry="23"/>
        <path d="M66 138q15 11 31 -1m29 -1q16 12 31 -2" fill="none" stroke="#613f15" strokeWidth="3" strokeLinecap="round"/>
      </g>
      </g>
      <g className="book-pencil" stroke="#653913" strokeWidth="3" strokeLinejoin="round">
        <path d="M-35 -5h57l13 5 -13 5h-57z" fill="#ffce32"/>
        <path d="M-35 -5h9v10h-9z" fill="#ff819c"/>
        <path d="M22 -5l13 5 -13 5z" fill="#f9dfab"/><path d="M30 -2l5 2 -5 2z"/>
      </g>
      <g className="book-reading">
        <image href="/mascot-reading.png" x="18" y="36" width="184" height="266"/>
        <path className="book-page" d="M112 226q-17 -15 -48 -18l-2 -7q35 0 50 20z" fill="#fff5d6"/>
      </g>
      <g className="book-plane">
        <path d="M-30 -15l61 9 -45 21 1 -16z" fill="#fffbec" stroke="#5a6997" strokeWidth="2.5" strokeLinejoin="round"/>
        <path d="M-13 -1l44 -5 -35 10 -10 11z" fill="#a4c7ee"/>
      </g>
      <g className="book-encore">
        <image href="/mascot-cheer.png" x="0" y="64" width="220" height="238"/>
      </g>
    </g>
    <g className="book-profile">
      <g className="book-facing">
        {[true,false].map(far => <g key={String(far)} className={far ? 'book-leg far' : 'book-leg'}>
          <path d="M106 220q7 24 0 44l-4 17" fill="none" stroke={far ? '#693907' : '#985311'} strokeWidth="15" strokeLinecap="round"/>
          <path d="M98 271q10 -4 15 5 21 0 23 12 1 8 -27 7 -17 0 -15 -10z" fill={paint('boot')}/>
        </g>)}
        <g className="book-torso">
          <path d="M64 88Q56 46 33 28q32 0 59 41Q82 33 70 7q33 7 46 60 8 -35 35 -50 -6 23 -16 49 13 -20 36 -22 -6 24 -29 45z" fill={paint('paper')} stroke="#d4a865" strokeWidth="2"/>
          <path d="M55 73q18 -10 90 0 11 2 12 14l4 135q0 12 -14 14l-75 4q-13 0 -14 -13z" fill={paint('cover')} stroke="#aa8f0d" strokeWidth="2"/>
          <path d="M51 77q6 -8 24 -6l6 166q-21 6 -24 -8z" fill={paint('spine')}/>
          <path d="M123 106q10 -10 21 -2" fill="none" stroke="#563716" strokeWidth="7" strokeLinecap="round"/>
          <g className="book-profile-eye"><ellipse cx="139" cy="131" rx="14" ry="19" fill="#fff4d4"/><ellipse cx="145" cy="133" rx="7" ry="12" fill="#342719"/><circle cx="147" cy="127" r="3" fill="white"/></g>
          <path d="M135 161q12 6 23 -2 -5 15 -17 11z" fill="#713315"/>
          <path className="book-arm" d="M81 159q-9 20 -1 36 4 8 11 7" fill="none" stroke={paint('boot')} strokeWidth="15" strokeLinecap="round"/>
        </g>
      </g>
    </g>
    </g>
    {recovering && <g className="book-recovery">
      <g className="book-fall" onAnimationEnd={event => {
        if (event.animationName === 'book-fall') onRecovered();
      }}>
        {[false,true].map(right => <g key={String(right)} transform={right ? 'translate(220 0) scale(-1 1)' : undefined}>
          <g className="book-fold-leg">
            <path d="M85 232l1 49" fill="none" stroke={paint('boot')} strokeWidth="17" strokeLinecap="round"/>
            <ellipse cx="81" cy="288" rx="19" ry="12" fill={paint('boot')}/>
          </g>
        </g>)}
        <g className="book-shoulders">
          <image href="/mascot-card.png" width="220" height="302" clipPath={paint('upper')}/>
          <g className="book-sad-face">
            <ellipse cx="116" cy="168" rx="26" ry="15" fill="#ecc51a"/>
            <path d="M100 174q15 -19 29 -3" fill="none" stroke="#613318" strokeWidth="5" strokeLinecap="round"/>
            <ellipse cx="82" cy="136" rx="20" ry="22" fill={paint('lid')}/>
            <ellipse cx="142" cy="135" rx="21" ry="23" fill={paint('lid')}/>
            <path d="M66 142l27 -7 -19 -6m82 11 -27 -6 20 -7" fill="none" stroke="#704715" strokeWidth="4" strokeLinecap="round"/>
            {[70,152].map(x => <g key={x} transform={`translate(${x} 146)`}>
              <path className="book-tear" style={{ animationDelay:x===70 ? '0s' : '-.35s' }}
                d="M0 0q-12 16 -1 17Q9 16 0 0" fill="#8ce9ff" stroke="#318cb3" strokeWidth="1.5"/>
            </g>)}
          </g>
        </g>
      </g>
      <g className="book-resolve">
        <rect x="-66" y="-81" width="286" height="70" rx="25" fill="#fff9e8"/>
        <path d="M86 -14l18 20 6 -20" fill="#fff9e8"/>
        <text x="77" y="-36" textAnchor="middle" fontSize="37" fontWeight="800" fill="#42331f">Never give up!</text>
      </g>
    </g>}
  </svg>;
}
