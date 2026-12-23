// Imtihon audiosi: brauzer ovozi bilan o'qiladi (A — britancha, B — amerikacha), rasmiy testdagidek ikki martadan.
import { useCallback, useEffect, useRef, useState } from 'react'
import type { Line } from '@/data/multilevel/types'

export const canSpeak = () => typeof window !== 'undefined' && 'speechSynthesis' in window
const wait = (ms: number) => new Promise<void>(r => window.setTimeout(r, ms))
/** Uzun gapni Chrome yarmida to'xtatib qo'yadi — gaplarga bo'lib o'qiladi. */
const sentences = (t: string) => t.match(/[^.!?]+[.!?]+["']?|[^.!?]+$/g)?.map(s => s.trim()).filter(Boolean) ?? [t]

export function say(text: string, speaker: 'A' | 'B', rate: number): Promise<void> {
  return new Promise(resolve => {
    const lang = speaker === 'A' ? 'en-GB' : 'en-US', voices = window.speechSynthesis.getVoices().filter(v => v.lang.replace('_', '-').startsWith('en'))
    const u = new SpeechSynthesisUtterance(text), voice = voices.find(v => v.lang.replace('_', '-') === lang) ?? voices[speaker === 'A' ? 0 : voices.length - 1]
    if (voice) u.voice = voice
    u.lang = lang
    u.rate = rate
    // Bir xil ovoz chiqib qolsa ham, suhbatdoshlar farqlansin.
    u.pitch = speaker === 'A' ? 1.08 : 0.92
    u.onend = u.onerror = () => resolve()
    window.speechSynthesis.speak(u)
  })
}

export function useExamAudio() {
  const [playing, setPlaying] = useState<number | null>(null)
  const run = useRef(0)
  const stop = useCallback(() => { run.current++; if (canSpeak()) window.speechSynthesis.cancel(); setPlaying(null) }, [])
  useEffect(() => stop, [stop])
  /** `segments` ketma-ket, har biri `times` marta. Tugasa true, to'xtatilsa false. */
  const play = useCallback(async (segments: Line[][], { from = 0, times = 2, rate = 0.95, gap = 1500 } = {}): Promise<boolean> => {
    if (!canSpeak()) return false
    window.speechSynthesis.cancel()
    const token = ++run.current
    for (let i = 0; i < segments.length; i++) {
      setPlaying(from + i)
      for (let k = 0; k < times; k++) {
        for (const line of segments[i]) for (const s of sentences(line.t)) { await say(s, line.s, rate); if (token !== run.current) return false }
        await wait(gap)
        if (token !== run.current) return false
      }
    }
    setPlaying(null)
    return true
  }, [])
  return { playing, play, stop }
}

/** Gapirish boshlanadigan signal. */
export function chime() {
  try {
    const ctx = new AudioContext(), o = ctx.createOscillator(), g = ctx.createGain()
    o.frequency.value = 880
    g.gain.setValueAtTime(0.18, ctx.currentTime)
    g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.5)
    o.connect(g).connect(ctx.destination)
    o.start()
    o.stop(ctx.currentTime + 0.5)
    o.onended = () => void ctx.close()
  } catch { /* ovoz chiqmasa ham davom etadi */ }
}

/** Bitta yozuv, savollar orasida pauza bilan. */
export class Recorder {
  private rec: MediaRecorder | null = null
  stream: MediaStream | null = null
  private chunks: Blob[] = []
  async open() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    this.chunks = []
    this.stream = stream
    this.rec = new MediaRecorder(stream)
    this.rec.ondataavailable = e => { if (e.data.size) this.chunks.push(e.data) }
  }
  resume() { if (this.rec?.state === 'inactive') this.rec.start(); else if (this.rec?.state === 'paused') this.rec.resume() }
  pause() { if (this.rec?.state === 'recording') this.rec.pause() }
  close(): Promise<Blob | null> {
    const rec = this.rec
    this.rec = this.stream = null
    if (!rec) return Promise.resolve(null)
    const free = () => rec.stream.getTracks().forEach(t => t.stop())
    if (rec.state === 'inactive') { free(); return Promise.resolve(null) }
    return new Promise(resolve => { rec.onstop = () => { free(); resolve(this.chunks.length ? new Blob(this.chunks, { type: rec.mimeType }) : null) }; rec.stop() })
  }
}
