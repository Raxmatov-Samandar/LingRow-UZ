// Tilmo'ning quloq va ovozi: nutqni matnga aylantirish va o'qish brauzerning o'zida, og'iz harakati bo'g'inlardan.
import type { Heard } from './tilmo/reply';

export interface Voice { level: number; bands: Float32Array; treble: number }
export interface VoiceSource { read(): Voice | null }

const wait = (ms: number) => new Promise<void>(r => window.setTimeout(r, ms));

// ── Quloq ────────────────────────────────────────────────────────────────

interface Recognition {
  lang: string; continuous: boolean; interimResults: boolean; start(): void; stop(): void; abort(): void;
  onresult: ((e: { results: ArrayLike<ArrayLike<{ transcript: string }> & { isFinal: boolean }> }) => void) | null;
  onerror: ((e: { error: string }) => void) | null; onend: (() => void) | null;
}
export interface Transcript { /** Stops listening; null when the browser could not turn the speech into text. */ stop(): Promise<string | null>; abort(): void }

/** Live text of what is being said. Phones cannot share the microphone with the recorder, so there it is null. */
export function startTranscript(onText: (text: string) => void): Transcript | null {
  const w = window as unknown as { SpeechRecognition?: new () => Recognition; webkitSpeechRecognition?: new () => Recognition };
  const Engine = w.SpeechRecognition ?? w.webkitSpeechRecognition;
  if (!Engine || /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent)) return null;
  const engine = new Engine();
  let text = '', failed = false, open = true, done = () => {};
  const ended = new Promise<void>(r => { done = r; });
  engine.lang = 'en-US'; engine.continuous = true; engine.interimResults = true;
  engine.onresult = e => {
    text = Array.from(e.results, r => r[0].transcript.trim()).filter(Boolean).join('. ');
    if (open) onText(text.replace(/\. /g, ' '));
  };
  engine.onerror = e => { if (e.error !== 'no-speech') failed = true; };
  engine.onend = () => done();
  try { engine.start(); } catch { return null; }
  return {
    async stop() {
      try { engine.stop(); } catch { /* already stopped */ }
      await Promise.race([ended, wait(1800)]);
      open = false;
      try { engine.abort(); } catch { /* already stopped */ }
      return text || (failed ? null : '');
    },
    abort() { open = false; try { engine.abort(); } catch { /* already stopped */ } },
  };
}

/** How long the learner really spoke and how often they stopped. */
export async function measureSpeech(audio: Blob): Promise<Omit<Heard, 'text'>> {
  const context = new AudioContext();
  try {
    const sound = await context.decodeAudioData(await audio.arrayBuffer()), data = sound.getChannelData(0), size = Math.round(sound.sampleRate * .03), loud: number[] = [];
    for (let i = 0; i + size <= data.length; i += size) { let sum = 0; for (let k = i; k < i + size; k++) sum += data[k] ** 2; loud.push(Math.sqrt(sum / size)); }
    const sorted = [...loud].sort((a, b) => a - b), limit = Math.max(.006, Math.min(.03, (sorted[Math.floor(sorted.length * .95)] ?? 0) * .16));
    let voiced = 0, quiet = 0, pauses = 0, begun = false;
    for (const l of loud) {
      if (l > limit) { if (begun && quiet > 27) pauses++; begun = true; quiet = 0; voiced++; } else quiet++;
    }
    return { seconds: sound.duration, voiced: voiced * .03 * 1.25, pauses };
  } catch { return { seconds: 0, voiced: 0, pauses: 0 }; } finally { void context.close().catch(() => {}); }
}

// ── Ovoz ─────────────────────────────────────────────────────────────────

export const canTalk = () => typeof window !== 'undefined' && 'speechSynthesis' in window;

async function englishVoice(): Promise<SpeechSynthesisVoice | undefined> {
  const synth = window.speechSynthesis;
  for (let i = 0; i < 10 && !synth.getVoices().length; i++) await wait(100);
  const all = synth.getVoices().filter(v => /^en[-_]/i.test(v.lang));
  for (const name of VOICES) { const voice = all.find(v => v.name.includes(name)); if (voice) return voice; }
  return all.find(v => /GB/i.test(v.lang)) ?? all[0];
}
/** Best first: Edge's British child voice fits the mascot, then clear British and American voices. */
const VOICES = ['Microsoft Maisie Online', 'Microsoft Sonia Online', 'Google UK English Female', 'Microsoft Ana Online', 'Martha', 'Samantha'];

interface Beat { at: number; long: number; force: number; char: number }
/** Mouth beats of a sentence, one per syllable, in seconds from its start. */
function beatsOf(text: string): Beat[] {
  const out: Beat[] = []; let at = .05;
  for (const m of text.matchAll(/[A-Za-z']+|[,;:.?!]/g)) {
    if (!/[A-Za-z]/.test(m[0])) { at += /[,;:]/.test(m[0]) ? .2 : .45; continue; }
    const groups = m[0].toLowerCase().replace(/e$/, '').match(/[aeiouy]+/g) ?? ['e'];
    groups.forEach((g, i) => { const long = /[ao]/.test(g) ? .19 : .15; out.push({ at, long, force: /[ao]/.test(g) ? .85 : /[iy]/.test(g) ? .45 : .62, char: i ? -1 : m.index }); at += long; });
    at += .045;
  }
  return out;
}

/** Joins short sentences, because every utterance costs a pause; long ones are cut off by some Chrome voices. */
export function utterances(sentences: string[]): string[] {
  const out: string[] = [];
  for (const s of sentences) { if (out.length && out.at(-1)!.length + s.length < 170) out[out.length - 1] += ` ${s}`; else out.push(s); }
  return out;
}

/** Tilmo's speaking voice. `read()` gives the mouth movement for the current moment, or null when silent. */
export function createTalker(): VoiceSource & { say(text: string): Promise<void>; hush(): void; prime(): void } {
  const bands = new Float32Array(8);
  let beats: Beat[] = [], began = 0, keep: SpeechSynthesisUtterance | null = null, release = () => {};
  return {
    /** Phones only allow speech that a tap has started: called when the learner presses the button. */
    prime() { if (canTalk() && matchMedia('(hover: none)').matches && !window.speechSynthesis.speaking) { const u = new SpeechSynthesisUtterance(' '); u.volume = 0; window.speechSynthesis.speak(u); } },
    async say(text) {
      if (!canTalk()) return;
      const voice = await englishVoice(), rhythm = beatsOf(text), length = (rhythm.at(-1)?.at ?? 1) + .4;
      await new Promise<void>(resolve => {
        const u = new SpeechSynthesisUtterance(text), finish = () => { window.clearTimeout(guard); beats = []; if (keep === u) keep = null; resolve(); };
        const guard = window.setTimeout(finish, length * 2200 + 4000);   // some browsers never report the end
        keep = u; release = finish;
        if (voice) u.voice = voice;
        u.lang = voice?.lang ?? 'en-GB'; u.rate = 1.04; u.pitch = /Maisie|Ana /.test(voice?.name ?? '') ? 1 : 1.15;
        u.onstart = () => { beats = rhythm; began = performance.now(); };
        u.onboundary = e => { const beat = rhythm.find(b => b.char >= 0 && b.char >= e.charIndex); if (beat && e.name !== 'sentence') began = performance.now() - beat.at * 1000; };
        u.onend = u.onerror = finish;
        window.speechSynthesis.speak(u);
      });
    },
    hush() { if (canTalk()) window.speechSynthesis.cancel(); beats = []; release(); },
    read() {
      if (!beats.length) return null;
      const t = (performance.now() - began) / 1000, beat = beats.find(b => t >= b.at && t < b.at + b.long);
      const level = beat ? .12 + beat.force * Math.sin((t - beat.at) / beat.long * Math.PI) : .06;
      for (let i = 0; i < bands.length; i++) bands[i] = level * (.3 + .5 * Math.abs(Math.sin(t * 5 + i * 1.7)));
      return { level, bands, treble: level * .15 };
    },
  };
}
