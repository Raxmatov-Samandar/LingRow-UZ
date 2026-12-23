import { useEffect, useRef } from 'react';

const typing = (el: EventTarget | null) => el instanceof HTMLElement && (el.isContentEditable || /^(?:INPUT|TEXTAREA|SELECT)$/.test(el.tagName));

/** Space anywhere on the page: `down` when pressed, `up` when released (or when the window loses focus). */
export function useSpace(down: () => void, up?: () => void) {
  const latest = useRef({ down, up });
  latest.current = { down, up };
  useEffect(() => {
    const press = (e: KeyboardEvent) => {
      if (e.code !== 'Space' || e.ctrlKey || e.metaKey || e.altKey || typing(e.target)) return;
      e.preventDefault();   // otherwise Space scrolls the page or presses the focused button
      if (!e.repeat) latest.current.down();
    };
    const lift = (e: KeyboardEvent) => { if (e.code === 'Space') { if (!typing(e.target)) e.preventDefault(); latest.current.up?.(); } };
    const leave = () => latest.current.up?.();
    window.addEventListener('keydown', press); window.addEventListener('keyup', lift); window.addEventListener('blur', leave);
    return () => { window.removeEventListener('keydown', press); window.removeEventListener('keyup', lift); window.removeEventListener('blur', leave); };
  }, []);
}
