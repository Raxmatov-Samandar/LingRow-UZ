import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { loadTilmo } from '@/lib/tilmo';
import { composeReply, type Next, type Reply } from '@/lib/tilmo/reply';
import { createTalker, measureSpeech, startTranscript, utterances, type Transcript } from '@/lib/tilmoVoice';

export type TalkPhase = 'idle' | 'listening' | 'thinking' | 'talking';
export interface Turn extends Reply { you: string | null; seconds: number; question: string }
export interface Answered {
  question: string; part: 1 | 2 | 3; next?: Next;
  /** Shows the next question; called at the moment Tilmo starts reading it. */ onNext?: () => void;
  /** Text from the server, used when the browser could not hear the words itself. */ server: Promise<string | null>;
}

const MUTE = 'lr-tilmo-mute';
const readMuted = () => { try { return localStorage.getItem(MUTE) === '1'; } catch { return false; } };

/** A spoken exchange with Tilmo: listen while the key is held, then answer aloud with the microphone off. */
export function useTalk() {
  const talker = useMemo(createTalker, []);
  const [phase, setPhase] = useState<TalkPhase>('idle');
  const [caption, setCaption] = useState('');
  const [turn, setTurn] = useState<Turn | null>(null);
  const [muted, setMuted] = useState(readMuted);
  const run = useRef(0), count = useRef(0), silent = useRef(muted), ear = useRef<Transcript | null>(null), shortOn = useRef<string | null>(null);
  silent.current = muted;

  const hush = useCallback(() => { run.current++; ear.current?.abort(); ear.current = null; talker.hush(); setPhase('idle'); setCaption(''); }, [talker]);
  useEffect(() => hush, [hush]);

  /** The learner pressed the key: Tilmo stops talking at once. */
  const prepare = useCallback(() => { hush(); talker.prime(); void loadTilmo().catch(() => {}); }, [hush, talker]);
  const listen = useCallback(() => { ear.current = startTranscript(setCaption); setPhase('listening'); }, []);

  const answer = useCallback(async (audio: Blob | null, { question, part, next, onNext, server }: Answered) => {
    const token = ++run.current, live = () => token === run.current, own = ear.current;
    ear.current = null;
    if (!audio) { own?.abort(); setPhase('idle'); return; }
    setPhase('thinking');
    const [heard, measured] = await Promise.all([own?.stop() ?? null, measureSpeech(audio)]);
    let text = heard || null;
    if (!text && measured.voiced > .6) text = await Promise.race([server, new Promise<null>(r => window.setTimeout(() => r(null), 15_000))]);
    const tilmo = text ? await loadTilmo().catch(() => null) : null;
    if (!live()) return;
    const reply = composeReply({ ...measured, text }, {
      question, next, part, turn: count.current++, again: shortOn.current === question, touch: matchMedia('(hover: none)').matches,
      check: tilmo ? s => tilmo.check(s) : undefined, isTopic: tilmo ? w => tilmo.isTopic(w) : undefined,
    });
    shortOn.current = reply.kind === 'short' ? question : null;
    setTurn({ ...reply, you: text, seconds: Math.round(measured.seconds), question }); setCaption(''); setPhase('talking');
    const about = reply.nextAt < 0 ? reply.say : reply.say.slice(0, reply.nextAt), asking = reply.nextAt < 0 ? [] : reply.say.slice(reply.nextAt);
    for (const [part, sentences] of [about, asking].entries()) {
      if (part && asking.length) onNext?.();
      for (const line of utterances(sentences)) { if (!silent.current) await talker.say(line); if (!live()) return; }
    }
    setPhase('idle');
  }, [talker]);

  const toggleMute = useCallback(() => setMuted(was => {
    if (!was) talker.hush();
    try { localStorage.setItem(MUTE, was ? '0' : '1'); } catch { /* private mode */ }
    return !was;
  }), [talker]);
  const clear = useCallback(() => { hush(); setTurn(null); shortOn.current = null; }, [hush]);

  return { phase, caption, turn, muted, talker, prepare, listen, answer, hush, clear, toggleMute };
}
export type Talk = ReturnType<typeof useTalk>;
