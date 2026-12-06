import { useEffect, useState } from 'react';
import { createPortal } from 'react-dom';
import { useTranslation } from 'react-i18next';

const LINES = ['farewell.line1', 'farewell.line2', 'farewell.line3', 'farewell.line4'] as const;
/** Har qator shuncha ms dan keyin paydo bo'ladi; oxirida izoh va tugmalar. */
const STEP_MS = 900;

/**
 * Akkauntni o'chirishdan oldingi xayrlashuv sahifasi: qora fon, qatorlar
 * birin-ketin paydo bo'ladi. Matn ilova tilida (i18n `farewell.*`) — yangi til
 * qo'shilganda faqat uning locale fayliga `farewell` guruhi yoziladi.
 */
export function FarewellOverlay({ onStay, onLeave }: { onStay: () => void; onLeave: () => void }) {
  const { t } = useTranslation();
  const [shown, setShown] = useState(0);

  useEffect(() => {
    if (shown > LINES.length) return;
    const id = window.setTimeout(() => setShown((n) => n + 1), shown === 0 ? 300 : STEP_MS);
    return () => window.clearTimeout(id);
  }, [shown]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onStay();
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onStay]);

  const fade = (visible: boolean) =>
    `transition-all duration-1000 motion-reduce:transition-none ${visible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-2'}`;

  return createPortal(
    <div role="dialog" aria-modal="true" aria-label={t('profile.deleteAccount')}
         className="fixed inset-0 z-[100] bg-black flex flex-col items-center justify-center px-6 text-center">
      <div className="flex flex-col gap-4">
        {LINES.map((k, i) => (
          <p key={k} className={`text-white text-xl md:text-3xl leading-snug ${fade(shown > i)}`}>{t(k)}</p>
        ))}
      </div>
      <div className={`mt-12 max-w-md flex flex-col items-center gap-3 ${fade(shown > LINES.length)}`}>
        <p className="text-sm text-slate-400">{t('farewell.note')}</p>
        <button autoFocus onClick={onStay}
                className="mt-3 px-8 py-3 rounded-2xl bg-white text-black font-semibold hover:bg-slate-200">
          {t('farewell.stay')}
        </button>
        <button onClick={onLeave} className="text-sm text-slate-500 hover:text-rose-300">
          {t('farewell.leave')}
        </button>
      </div>
    </div>,
    document.body,
  );
}
