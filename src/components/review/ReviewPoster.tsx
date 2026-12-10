// =============================================================================
// Fikr posteri (1024×1280, 4:5): tor-panjarali ko'k fon, o'yiqli shisha karta,
// avatar + ism, matn, yulduzlar, uchta dumaloq tugma va QR. Ilovadagi
// `lib/widgets/review_poster.dart` bilan bir xil o'lcham va shakl.
// =============================================================================
import { useEffect, useRef, useState } from 'react'
import QRCode from 'qrcode'
import { Globe, Heart, Mail, MapPin, MessageCircle, Send, Star, User } from 'lucide-react'
import { EMAIL_HELLO } from '@/lib/contacts'
import type { PublicReview } from '@/lib/reviews'

/** Karta o'lchami va o'yiqlari (dizayn koordinatalarida). */
const W = 666, H = 830, R = 44
const NOTCH_X = 478, NOTCH_R = 64
const SIDE_Y = 637, SIDE_R = 22

export const CARD_PATH = [
  `M ${R} 0`, `L ${NOTCH_X - NOTCH_R} 0`,
  `A ${NOTCH_R} ${NOTCH_R} 0 0 0 ${NOTCH_X + NOTCH_R} 0`,
  `L ${W - R} 0`, `A ${R} ${R} 0 0 1 ${W} ${R}`,
  `L ${W} ${SIDE_Y - SIDE_R}`, `A ${SIDE_R} ${SIDE_R} 0 0 0 ${W} ${SIDE_Y + SIDE_R}`,
  `L ${W} ${H - R}`, `A ${R} ${R} 0 0 1 ${W - R} ${H}`,
  `L ${R} ${H}`, `A ${R} ${R} 0 0 1 0 ${H - R}`,
  `L 0 ${SIDE_Y + SIDE_R}`, `A ${SIDE_R} ${SIDE_R} 0 0 0 0 ${SIDE_Y - SIDE_R}`,
  `L 0 ${R}`, `A ${R} ${R} 0 0 1 ${R} 0`, 'Z',
].join(' ')

const LIME = '#D4F53C'

function useFonts() {
  useEffect(() => {
    const id = 'poppins-font'
    if (document.getElementById(id)) return
    const l = document.createElement('link')
    l.id = id
    l.rel = 'stylesheet'
    l.href = 'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap'
    document.head.appendChild(l)
  }, [])
}

/** Tugmalar ishlashi uchun (ochiq sahifada). Berilmasa — faqat rasm (ulashish uchun). */
export interface PosterActions {
  liked: boolean
  likes: number
  comments: number
  onLike: () => void
  onComment: () => void
  onShare: () => void
  labels: { like: string; comment: string; share: string }
}

export function ReviewPoster({ review, url, reviewsLabel, actions }: { review: PublicReview; url: string; reviewsLabel: string; actions?: PosterActions }) {
  useFonts()
  const box = useRef<HTMLDivElement>(null)
  const [scale, setScale] = useState(1)
  const [qr, setQr] = useState('')

  useEffect(() => {
    QRCode.toDataURL(url, { margin: 1, width: 300, errorCorrectionLevel: 'M', color: { dark: '#0B1530', light: '#FFFFFF' } })
      .then(setQr)
      .catch(() => setQr(''))
  }, [url])

  useEffect(() => {
    const el = box.current
    if (!el) return
    const ro = new ResizeObserver(([e]) => setScale(e.contentRect.width / 1024))
    ro.observe(el)
    return () => ro.disconnect()
  }, [])

  return (
    <div ref={box} className="relative w-full overflow-hidden" style={{ aspectRatio: '1024 / 1280' }}>
      <div
        className="absolute left-0 top-0 origin-top-left text-white"
        style={{ width: 1024, height: 1280, transform: `scale(${scale})`, fontFamily: "'Poppins', 'Inter', sans-serif" }}
      >
        {/* Fon: to'q ko'k, panjara, pastda nur */}
        <div className="absolute inset-0" style={{ background: 'linear-gradient(180deg, #050B24 0%, #0A1A52 45%, #0B3BB8 100%)' }} />
        <div
          className="absolute inset-0 opacity-40"
          style={{
            backgroundImage:
              'linear-gradient(rgba(80,130,255,.35) 1px, transparent 1px), linear-gradient(90deg, rgba(80,130,255,.35) 1px, transparent 1px)',
            backgroundSize: '64px 64px',
          }}
        />
        <div className="absolute" style={{ left: -200, right: -200, top: 760, height: 420, background: 'radial-gradient(60% 50% at 50% 70%, rgba(40,140,255,.85), transparent 70%)' }} />
        <div className="absolute" style={{ left: -120, top: 820, width: 520, height: 120, transform: 'rotate(14deg)', background: 'radial-gradient(closest-side, rgba(255,255,255,.35), transparent)', filter: 'blur(18px)' }} />
        <div className="absolute" style={{ right: -120, top: 900, width: 520, height: 120, transform: 'rotate(-18deg)', background: 'radial-gradient(closest-side, rgba(255,255,255,.3), transparent)', filter: 'blur(18px)' }} />

        {/* Tepadagi belgi */}
        <img src="/logo.png" alt="LingRow" className="absolute" style={{ left: 472, top: 75, width: 80, height: 80, objectFit: 'contain' }} />

        {/* Shisha karta */}
        <div className="absolute" style={{ left: 182, top: 275, width: W, height: H }}>
          <div
            className="absolute inset-0"
            style={{
              clipPath: `path('${CARD_PATH}')`,
              background: 'linear-gradient(180deg, rgba(20,40,110,.55) 0%, rgba(25,70,200,.35) 60%, rgba(40,120,255,.45) 100%)',
              backdropFilter: 'blur(14px)',
              WebkitBackdropFilter: 'blur(14px)',
            }}
          />
          <svg className="absolute inset-0 overflow-visible" width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
            <path d={CARD_PATH} fill="none" stroke="rgba(190,215,255,.55)" strokeWidth="2" />
          </svg>

          {/* O'yiqdagi yurak */}
          <div className="absolute grid place-items-center rounded-full" style={{ left: NOTCH_X - 50, top: -50, width: 100, height: 100, background: 'rgba(60,80,140,.55)', border: '2px solid rgba(190,215,255,.35)', boxShadow: 'inset 0 2px 12px rgba(255,255,255,.12)' }}>
            <Heart size={46} fill={LIME} color={LIME} />
          </div>

          {/* Muallif */}
          <div className="absolute flex items-center" style={{ left: 52, top: 42, gap: 30 }}>
            <div className="grid place-items-center overflow-hidden rounded-full" style={{ width: 66, height: 66, background: 'linear-gradient(180deg, #5EB8FF, #1E7BE6)' }}>
              {review.avatar_url
                ? <img src={review.avatar_url} alt="" className="h-full w-full object-cover" />
                : <User size={44} color="#fff" fill="#fff" />}
            </div>
            <div>
              <div style={{ fontSize: 25, fontWeight: 600, lineHeight: 1.2 }}>{review.name}</div>
              <div className="flex items-center" style={{ gap: 10, fontSize: 23, marginTop: 4 }}>
                <span className="grid place-items-center" style={{ width: 22, height: 22, border: '2px solid #fff', borderRadius: 4 }}>
                  <Star size={12} fill="#fff" color="#fff" />
                </span>
                {reviewsLabel}
              </div>
            </div>
          </div>

          {/* Matn */}
          <div
            className="absolute whitespace-pre-line"
            style={{ left: 58, top: 205, width: 546, height: 330, fontSize: 23, fontWeight: 400, lineHeight: 1.27, letterSpacing: '0.01em', textAlign: 'justify', overflow: 'hidden' }}
          >
            {review.body}
          </div>

          {/* Yulduzlar */}
          <div className="absolute flex items-center justify-center rounded-full" style={{ left: 80, top: 565, width: 213, height: 63, gap: 6, background: 'rgba(120,150,220,.28)', border: '1.5px solid rgba(190,215,255,.3)' }}>
            {[1, 2, 3, 4, 5].map(i => (
              <Star key={i} size={28} fill={i <= review.rating ? LIME : 'transparent'} color={i <= review.rating ? LIME : 'rgba(212,245,60,.45)'} />
            ))}
          </div>

          {/* Dumaloq tugmalar */}
          {([
            [Heart, actions?.onLike, actions?.labels.like, actions?.likes],
            [MessageCircle, actions?.onComment, actions?.labels.comment, actions?.comments],
            [Send, actions?.onShare, actions?.labels.share, undefined],
          ] as const).map(([Icon, onClick, label, count], i) => {
            const on = i === 0 && actions?.liked
            const style = { left: 68 + i * 85, top: 706, width: 74, height: 74, background: on ? 'rgba(212,245,60,.22)' : 'rgba(150,180,240,.28)', border: `1.5px solid ${on ? 'rgba(212,245,60,.55)' : 'rgba(190,215,255,.25)'}` }
            const inner = (
              <>
                <Icon size={32} color={on ? LIME : '#fff'} fill={on ? LIME : 'none'} strokeWidth={2} />
                {!!count && (
                  <span className="absolute grid place-items-center rounded-full font-semibold"
                        style={{ right: -6, top: -6, minWidth: 30, height: 30, padding: '0 8px', fontSize: 16, background: LIME, color: '#0B1530' }}>
                    {count > 999 ? '999+' : count}
                  </span>
                )}
              </>
            )
            return onClick ? (
              <button key={i} type="button" onClick={onClick} aria-label={label} aria-pressed={i === 0 ? !!on : undefined}
                      className="absolute grid place-items-center rounded-full cursor-pointer transition-transform hover:brightness-125 active:scale-95" style={style}>
                {inner}
              </button>
            ) : (
              <div key={i} className="absolute grid place-items-center rounded-full" style={style}>{inner}</div>
            )
          })}

          {/* QR — shu fikr sahifasi */}
          <div className="absolute bg-white" style={{ left: 503, top: 682, width: 101, height: 101, padding: 4 }}>
            {qr && <img src={qr} alt="QR" className="h-full w-full" style={{ imageRendering: 'pixelated' }} />}
          </div>
        </div>

        {/* Pastki qator */}
        <div className="absolute flex items-center" style={{ left: 60, top: 1188, gap: 14, fontSize: 17 }}>
          <Mail size={22} color="#5EA0FF" /> {EMAIL_HELLO}
        </div>
        <div className="absolute flex items-center" style={{ left: 410, top: 1188, gap: 14, fontSize: 17 }}>
          <Globe size={22} color="#5EA0FF" /> ling-row.uz
        </div>
        <div className="absolute flex items-start" style={{ left: 668, top: 1178, gap: 14, fontSize: 16, lineHeight: 1.25 }}>
          <MapPin size={22} color="#5EA0FF" style={{ marginTop: 6 }} />
          <span>LingRow — ingliz tili, IELTS, DTM<br />Toshkent, O'zbekiston</span>
        </div>
      </div>
    </div>
  )
}
