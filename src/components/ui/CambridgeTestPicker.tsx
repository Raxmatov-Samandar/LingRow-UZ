// Book dropdown + test chips — same look as the Reading/Listening selector.
import { useTranslation } from 'react-i18next';
import type { CambridgeEntry } from '@/data/cambridge/writingSpeaking';

export function CambridgeTestPicker<T extends { id: string }>({
  entries, activeId, onSelect,
}: { entries: CambridgeEntry<T>[]; activeId: string; onSelect(id: string): void }) {
  const { t } = useTranslation();
  const books = [...new Set(entries.map(e => e.book))];
  const activeBook = entries.find(e => e.test.id === activeId)?.book ?? books[0];
  const bookTests = entries.filter(e => e.book === activeBook);

  return (
    <div className="glass-panel px-4 py-2.5 flex items-center gap-2 flex-wrap">
      <span className="text-[10px] tracking-[0.2em] text-slate-400">{t('ui.layout.book')}</span>
      <select
        value={activeBook}
        onChange={e => {
          const first = entries.find(x => x.book === e.target.value);
          if (first) onSelect(first.test.id);
        }}
        className="input-glass text-xs py-1.5 px-2.5 w-auto"
      >
        {books.map(b => <option key={b} value={b}>{b}</option>)}
      </select>
      {bookTests.length > 1 && (
        <div className="flex gap-1.5 flex-wrap">
          {bookTests.map(e => (
            <button key={e.test.id}
                    onClick={() => onSelect(e.test.id)}
                    className={`px-3 py-1.5 rounded-full text-xs font-bold transition active:scale-[0.97]
                                ${e.test.id === activeId
                                  ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                  : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
              {e.label}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

/** Selected test id kept in the URL (?test=…) so a reload or shared link keeps it. */
export function pickEntry<T extends { id: string }>(entries: CambridgeEntry<T>[], id: string | null): CambridgeEntry<T> {
  return entries.find(e => e.test.id === id) ?? entries[0];
}
