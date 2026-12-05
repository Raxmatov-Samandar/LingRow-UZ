import { useEffect, useRef } from 'react';

export function SpeakingOrb({ stream }: { stream: MediaStream | null }) {
  const imageRef = useRef<HTMLImageElement>(null);

  useEffect(() => {
    const image = imageRef.current;
    if (!image || !stream || !window.AudioContext) return;
    const context = new AudioContext();
    const source = context.createMediaStreamSource(stream);
    const analyser = context.createAnalyser();
    analyser.fftSize = 1024;
    source.connect(analyser);
    void context.resume().catch(() => {});
    const samples = new Uint8Array(analyser.fftSize);
    const spectrum = new Uint8Array(analyser.frequencyBinCount);
    const highBin = Math.min(spectrum.length - 1, Math.round(2200 * analyser.fftSize / context.sampleRate));
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    let frame = 0;
    let level = 0;
    let phase = 0;

    function draw() {
      if (!image) return;
      analyser.getByteTimeDomainData(samples);
      analyser.getByteFrequencyData(spectrum);
      let power = 0;
      for (const byte of samples) power += ((byte - 128) / 128) ** 2;
      const rms = Math.sqrt(power / samples.length);
      const target = Math.min(1, Math.sqrt(Math.max(0, rms - .0015)) * 2.8);
      level += (target - level) * (target > level ? .65 : .16);
      const treble = spectrum[highBin] / 255;
      phase += .28 + treble * .45;
      const motion = reduced.matches ? 0 : level;
      image.style.transform = `translateX(${Math.sin(phase) * motion * 4}px) scale(${1 + motion * .23}, ${1 + motion * (.13 + treble * .12)})`;
      image.style.filter = `brightness(${1 + level * .4})`;
      frame = requestAnimationFrame(draw);
    }
    draw();
    return () => {
      cancelAnimationFrame(frame);
      source.disconnect();
      analyser.disconnect();
      void context.close().catch(() => {});
      image.style.transform = '';
      image.style.filter = '';
    };
  }, [stream]);

  return <picture aria-hidden="true" className="pointer-events-none block shrink-0 w-32 sm:w-40 aspect-square mb-2">
    <source media="(prefers-reduced-motion: reduce)" srcSet="/speaking-orb.webp" />
    <img ref={imageRef} className="block w-full h-full" src="/speaking-orb-motion.webp"
      width="256" height="256" alt="" draggable={false} />
  </picture>;
}
