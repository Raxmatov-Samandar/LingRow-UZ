import { useEffect, useRef, useState } from 'react';
import dotsUrl from '@/assets/tilmo-dots.bin?url';
import type { Voice, VoiceSource } from '@/lib/tilmoVoice';

/**
 * Tilmo drawn from ~5 000 dots that move with the voice in `stream`: the mouth follows the
 * loudness, the outline ripples with the spectrum, the pages flutter and the arms go up.
 * While he listens the dots around him fly in, while he talks (`speech`) they fly out.
 * Dots come from scripts/tilmo/nuqtalar.py; all motion happens in the vertex shader.
 */
const BANDS = 8, SPARKS = 420, FIELDS = 8;

const VERTEX = `
attribute vec2 a_pos; attribute vec4 a_col; attribute float a_seed; attribute float a_spark;
uniform float u_t, u_level, u_open, u_energy, u_treble, u_blink, u_form, u_size, u_in, u_tilt, u_band[${BANDS}];
varying vec4 v_col;
const float PI = 3.14159265;
vec2 turn(vec2 p, vec2 c, float a) { float s = sin(a), k = cos(a); p -= c; return c + vec2(p.x * k - p.y * s, p.x * s + p.y * k); }
float bump(vec2 p, vec2 c, vec2 r) { vec2 d = (p - c) / r; return exp(-dot(d, d)); }
float band(float f) { float i = floor(f), x = fract(f); int a = int(min(i, ${BANDS - 1}.)), b = int(min(i + 1., ${BANDS - 1}.)); return mix(u_band[a], u_band[b], x); }
void main() {
  vec2 q = vec2(48. + a_pos.x * 316., 278. + a_pos.y * 432.);   // mascot.png coordinates, y down
  float part = floor(a_col.a * 255. + .5), alpha = 1.;
  vec3 col = a_col.rgb;
  if (a_spark < .5) {
    float side = (q.x - 215.) / 37., lip = max(0., 1. - side * side) * u_open * 32.;
    if (part == 6.) q.y += lip * smoothstep(512., 532., q.y);
    else if (part == 0.) q.y += lip * smoothstep(511., 530., q.y) * exp(-max(0., q.y - 530.) / 36.);
    if (part == 0. || part == 7.) q.y -= (u_open * 5. + u_energy * 4.) * (bump(q, vec2(155., 432.), vec2(34., 20.)) + bump(q, vec2(250., 412.), vec2(34., 20.)));
    if (part == 4. || part == 5.) { float c = part == 4. ? 474. : 471.; q.y = c + (q.y - c) * (1. - u_blink * .93); }
    float tip = clamp((400. - q.y) / 118., 0., 1.), out_ = clamp((q.x - 203.) / 60., -1., 1.);
    q = turn(q, vec2(203., 408.), tip * (.035 * sin(u_t * 1.7 + q.x * .03) + u_level * .13 * sin(u_t * 19. + q.x * .06) + out_ * u_energy * .2));
    float lift = u_energy * 2.05 + .04 * sin(u_t * 1.8) + u_level * .26 * sin(u_t * 12.);
    if (part == 1.) q = turn(q, vec2(97., 543.), lift);
    if (part == 2.) q = turn(q, vec2(333., 535.), -lift);
  }
  vec2 d = q - vec2(206., 500.); float r = max(length(d), 1.), up = abs(atan(d.x, -d.y)) / PI;
  float power = band((1. - up) * ${BANDS - 1}.);
  float wave = sin(r * .075 - u_t * 9. + up * 7.) * .6 + sin(r * .15 - u_t * 16.) * .4;
  if (a_spark < .5) {
    float calm = 1. - .85 * bump(q, vec2(210., 480.), vec2(82., 58.));
    q += d / r * calm * (power * (part == 1. || part == 2. ? 6. : 4. + 13. * smoothstep(30., 190., r)) * (.3 + wave) + 1.1 * sin(r * .05 - u_t * 2.2));
    q += (vec2(fract(a_seed * 91.7), fract(a_seed * 57.3)) - .5) * u_treble * 9. * calm;
    col += vec3(.05, .34, .26) * max(0., wave) * power * calm;
    float tall = 1. + u_level * .06 + .012 * sin(u_t * 1.9);
    q = vec2(206. + (q.x - 206.) * (1. - (tall - 1.) * .55), 706. - (706. - q.y) * tall - u_level * 9.);
    q.x += (706. - q.y) / 430. * (3. * sin(u_t * .9) + u_level * 5. * sin(u_t * 6.5));
  } else {
    float life = fract(a_seed * 13.7 + u_t * (.45 + a_seed * .5));
    float way = mix(life, 1. - life, u_in);
    q += d / r * (way * (26. + 74. * power + 26. * u_level) + 3. * wave) - 6.;
    q += vec2(-d.y, d.x) / r * (sin(life * 5. + a_seed * 40.) * 7. + (fract(a_seed * 37.1) - .5) * 30.);
    alpha = (1. - life) * smoothstep(0., .12, life) * min(1., u_level * 1.7) * .9;
  }
  if (a_spark < .5) q = turn(q, vec2(206., 706.), u_tilt);
  float form = clamp(u_form * 1.5 - a_seed * .5, 0., 1.); form = 1. - pow(1. - form, 3.);
  float spin = a_seed * 40.;
  q = mix(vec2(206., 494.) + vec2(cos(spin), sin(spin)) * (120. + 170. * fract(a_seed * 31.)), q, form);
  gl_Position = vec4((q.x - 206.) / 266., -(q.y - 486.) / 266., 0., 1.);
  gl_PointSize = u_size * (a_spark < .5 ? .94 + .5 * power * max(0., wave) + .1 * sin(u_t * 2. + a_seed * 50.) : .8);
  v_col = vec4(col, alpha * form);
}`;
const FRAGMENT = `
precision mediump float; varying vec4 v_col;
void main() { float a = smoothstep(1., .72, length(gl_PointCoord - .5) * 2.) * v_col.a; gl_FragColor = vec4(v_col.rgb * a, a * .9); }`;

let dots: Promise<Float32Array> | null = null;
/** [x, y, r, g, b, part / 255, seed, spark] per dot; sparks start on the outline. */
function loadDots() {
  dots ??= fetch(dotsUrl).then(r => { if (!r.ok) throw new Error(String(r.status)); return r.arrayBuffer(); }).then(buffer => {
    const view = new DataView(buffer), n = buffer.byteLength / 8, data = new Float32Array((n + SPARKS) * FIELDS);
    const outline = Array.from({ length: 72 }, () => [0, .5, .5]);
    for (let i = 0; i < n; i++) {
      const x = view.getUint16(i * 8, true) / 65535, y = view.getUint16(i * 8 + 2, true) / 65535;
      data.set([x, y, ...[4, 5, 6, 7].map(k => view.getUint8(i * 8 + k) / 255), (i * .61803398875) % 1, 0], i * FIELDS);
      const dx = 48 + x * 316 - 206, dy = 278 + y * 432 - 500, bin = Math.floor((Math.atan2(dy, dx) / Math.PI + 1) * 36) % 72, far = Math.hypot(dx, dy);
      if (far > outline[bin][0]) outline[bin] = [far, x, y];
    }
    for (let i = 0; i < SPARKS; i++) {
      const [, x, y] = outline[i % 72], mix = y * y;
      data.set([x, y, .2 + .75 * mix, .95 - .1 * mix, .75 - .55 * mix, 0, (i * .75487766625) % 1, 1], (n + i) * FIELDS);
    }
    return data;
  }).catch(e => { dots = null; throw e; });
  return dots;
}

function build(gl: WebGLRenderingContext) {
  const program = gl.createProgram()!;
  for (const [type, code] of [[gl.VERTEX_SHADER, VERTEX], [gl.FRAGMENT_SHADER, FRAGMENT]] as const) {
    const shader = gl.createShader(type)!;
    gl.shaderSource(shader, code); gl.compileShader(shader); gl.attachShader(program, shader); gl.deleteShader(shader);
  }
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(program) ?? 'shader');
  return program;
}

/** Loudness and spectrum of a microphone stream, read once per frame. */
function listen(stream: MediaStream) {
  const context = new AudioContext(), source = context.createMediaStreamSource(stream), analyser = context.createAnalyser();
  analyser.fftSize = 1024; analyser.smoothingTimeConstant = .55; source.connect(analyser);
  void context.resume().catch(() => {});
  const samples = new Uint8Array(analyser.fftSize), spectrum = new Uint8Array(analyser.frequencyBinCount), bands = new Float32Array(BANDS);
  const edges = Array.from({ length: BANDS + 1 }, (_, i) => Math.max(1, Math.round(90 * (6000 / 90) ** (i / BANDS) * analyser.fftSize / context.sampleRate)));
  return {
    read(): Voice {
      analyser.getByteTimeDomainData(samples); analyser.getByteFrequencyData(spectrum);
      let sum = 0; for (const byte of samples) sum += ((byte - 128) / 128) ** 2;
      const level = Math.min(1, Math.sqrt(Math.max(0, Math.sqrt(sum / samples.length) - .004)) * 2.7);
      for (let b = 0; b < BANDS; b++) {
        let top = 0; for (let i = edges[b]; i <= Math.max(edges[b], edges[b + 1] - 1); i++) top = Math.max(top, spectrum[i] ?? 0);
        bands[b] = Math.max(0, top / 255 - .3) / .7 * Math.min(1, level * 2);
      }
      return { level, bands, treble: (bands[BANDS - 1] + bands[BANDS - 2]) / 2 };
    },
    stop() { source.disconnect(); analyser.disconnect(); void context.close().catch(() => {}); },
  };
}

const SIZES = { lg: '-mt-2 h-[clamp(8rem,17vh,12rem)] lg:h-[clamp(8.5rem,calc(52vh_-_14rem),16rem)]', md: 'h-[clamp(7.5rem,19vh,11rem)]', sm: 'h-24 sm:h-28' };

export function SpeakingTilmo({ stream, speech, thinking = false, size = 'lg' }: { stream: MediaStream | null; speech?: VoiceSource; thinking?: boolean; size?: keyof typeof SIZES }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const voice = useRef<ReturnType<typeof listen> | null>(null);
  const mind = useRef({ speech, thinking });
  mind.current = { speech, thinking };
  const [plain, setPlain] = useState(false);

  useEffect(() => {
    if (!stream?.getAudioTracks().length || !window.AudioContext) return;
    const mic = listen(stream);
    voice.current = mic;
    return () => { voice.current = null; mic.stop(); };
  }, [stream]);

  useEffect(() => {
    const canvas = canvasRef.current, gl = canvas?.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
    if (!canvas || !gl) { setPlain(true); return; }
    let frame = 0, alive = true, release = () => {};
    const lost = (e: Event) => { e.preventDefault(); cancelAnimationFrame(frame); setPlain(true); };
    canvas.addEventListener('webglcontextlost', lost);

    loadDots().then(data => {
      if (!alive) return;
      const program = build(gl), buffer = gl.createBuffer(), total = data.length / FIELDS - SPARKS;
      gl.useProgram(program); gl.bindBuffer(gl.ARRAY_BUFFER, buffer); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
      ([['a_pos', 2, 0], ['a_col', 4, 2], ['a_seed', 1, 6], ['a_spark', 1, 7]] as const).forEach(([name, n, at]) => {
        const place = gl.getAttribLocation(program, name);
        gl.enableVertexAttribArray(place); gl.vertexAttribPointer(place, n, gl.FLOAT, false, FIELDS * 4, at * 4);
      });
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const at = Object.fromEntries(['t', 'level', 'open', 'energy', 'treble', 'blink', 'form', 'size', 'in', 'tilt', 'band'].map(n => [n, gl.getUniformLocation(program, `u_${n}`)]));
      release = () => { gl.deleteBuffer(buffer); gl.deleteProgram(program); };

      const still = matchMedia('(prefers-reduced-motion: reduce)'), bands = new Float32Array(BANDS), born = performance.now();
      let level = 0, open = 0, energy = 0, treble = 0, inward = 0, tilt = 0, last = born, blinkAt = born + 1800;
      const draw = (now: number) => {
        frame = requestAnimationFrame(draw);
        const step = Math.min(3, (now - last) / 16.7); last = now;
        const mic = still.matches ? null : voice.current?.read(), own = still.matches || mic ? null : mind.current.speech?.read(), heard = mic ?? own;
        const ease = (from: number, to: number, rise: number, fall: number) => from + (to - from) * (1 - (1 - (to > from ? rise : fall)) ** step);
        level = ease(level, heard?.level ?? 0, .5, .14); open = ease(open, heard?.level ?? 0, .6, .3);
        // listening: arms go up with the learner's voice; talking: smaller gestures that come and go
        energy = ease(energy, own ? .3 + .25 * Math.sin(now / 620) : level > .12 ? Math.min(1, .45 + level * .6) : 0, .05, .025);
        inward = mic ? 1 : own ? 0 : inward; tilt = ease(tilt, mind.current.thinking && !still.matches ? .075 + .02 * Math.sin(now / 300) : 0, .12, .12); treble = ease(treble, heard?.treble ?? 0, .5, .2);
        for (let i = 0; i < BANDS; i++) bands[i] = ease(bands[i], heard?.bands[i] ?? 0, .55, .16);
        if (now > blinkAt + 170) blinkAt = now + 2200 + Math.random() * 2800;
        const blink = still.matches || now < blinkAt ? 0 : Math.sin((now - blinkAt) / 170 * Math.PI);

        const sharp = Math.min(2, devicePixelRatio || 1), side = Math.round(canvas.clientWidth * Math.max(2, sharp)), real = canvas.clientWidth * Math.min(1.35, sharp);
        if (side && canvas.width !== side) { canvas.width = canvas.height = side; gl.viewport(0, 0, side, side); }
        // Small canvases get fewer dots, so they stay separate dots. Any first part of the list covers the whole figure.
        const count = Math.min(total, Math.max(1200, Math.round((real / 532) ** 2 * 74000 / 6))), gap = Math.sqrt(74000 / count) * side / 532;
        gl.uniform1f(at.t, still.matches ? 0 : (now - born) / 1000 % 3600); gl.uniform1f(at.level, level); gl.uniform1f(at.open, Math.min(1, open * 1.15));
        gl.uniform1f(at.energy, energy); gl.uniform1f(at.treble, treble); gl.uniform1f(at.blink, blink); gl.uniform1fv(at.band, bands);
        gl.uniform1f(at.in, inward); gl.uniform1f(at.tilt, tilt);
        gl.uniform1f(at.form, still.matches ? 1 : Math.min(1, (now - born) / 1100)); gl.uniform1f(at.size, Math.max(1.5, gap * .92));
        gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
        if (level > .02) gl.drawArrays(gl.POINTS, total, SPARKS);
        gl.drawArrays(gl.POINTS, 0, count);
      };
      frame = requestAnimationFrame(draw);
    }).catch(() => { if (alive) setPlain(true); });
    return () => { alive = false; cancelAnimationFrame(frame); canvas.removeEventListener('webglcontextlost', lost); release(); };
  }, []);

  return (
    <div aria-hidden="true" className={`pointer-events-none aspect-square shrink-0 ${SIZES[size]}`}>
      {plain ? <img src="/mascot-card.png" alt="" draggable={false} className="h-full w-full object-contain" /> : <canvas ref={canvasRef} className="block h-full w-full" />}
    </div>
  );
}
