import { useTranslation } from 'react-i18next';
import { Volume2, VolumeX } from 'lucide-react';
import { explain, type Lang } from '@/lib/tilmo/explain';
import type { Talk } from './useTalk';

/** The last exchange in writing: what the learner said, what Tilmo answered, and why each correction is needed. */
export function TalkCard({ talk }: { talk: Talk }) {
  const { t, i18n } = useTranslation();
  const { phase, caption, turn, muted } = talk, lang = (['uz', 'ru', 'en'].includes(i18n.language) ? i18n.language : 'uz') as Lang;
  const you = phase === 'listening' ? caption : turn?.you;
  return (
    <div data-testid="tilmo-talk" className="glass-soft rounded-2xl p-4 text-sm">
      <div className="mb-2 flex items-center justify-between gap-2">
        <p className="font-bold text-white">{t('ui.tst.talkTitle')}</p>
        <button type="button" onClick={talk.toggleMute} aria-pressed={muted} aria-label={t(muted ? 'ui.tst.voiceOn' : 'ui.tst.voiceOff')} title={t(muted ? 'ui.tst.voiceOn' : 'ui.tst.voiceOff')}
                className="grid h-8 w-8 place-items-center rounded-full border border-white/15 text-slate-200 transition hover:bg-white/10">
          {muted ? <VolumeX aria-hidden className="h-4 w-4" /> : <Volume2 aria-hidden className="h-4 w-4" />}
        </button>
      </div>
      {phase === 'listening' || turn ? (
        <div className="flex flex-col gap-3">
          {(you || phase === 'listening') && <div><p className="text-xs text-slate-400">{t('ui.tst.youSaid')}</p><p lang="en" className="text-slate-100">{you || '…'}</p></div>}
          {turn && phase !== 'listening' && phase !== 'thinking' && (
            <>
              {!turn.you && turn.kind !== 'silent' && <p className="text-xs text-slate-300">{t('ui.tst.noText')}</p>}
              <div aria-live="polite"><p className="text-xs text-slate-400">Tilmo</p><p lang="en" className="font-semibold text-cosmic-mint">{turn.say.join(' ')}</p></div>
              {turn.fixes.length > 0 && (
                <ul className="flex flex-col gap-2 border-t border-white/10 pt-3">
                  {turn.fixes.slice(0, 4).map((f, i) => <li key={i}><p lang="en"><s className="text-rose-300">{f.from || '∅'}</s> <b className="text-white">{f.to || '∅'}</b></p><p className="text-xs text-slate-300">{explain(f.rule, lang)}</p></li>)}
                </ul>
              )}
              {turn.kind !== 'silent' && <p className="text-xs text-slate-400">{turn.words ? t('ui.tst.talkStats', { w: turn.words, s: turn.seconds }) : t('ui.tst.talkTime', { s: turn.seconds })}{turn.you && !turn.fixes.length && ` ${t('ui.tst.noFix')}`}</p>}
            </>
          )}
        </div>
      ) : <p className="text-slate-300">{t('ui.tst.tapHold')}</p>}
    </div>
  );
}
