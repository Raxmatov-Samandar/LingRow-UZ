import { useEffect, useRef } from 'react';
import './new-year.css';

// Joint coordinates in the 600 × 300 illustration. Each leg gets its own
// transparent layer so its hoof can swing without stretching the sleigh.
function prepareTeam(image: HTMLImageElement) {
  function layer() {
    const canvas = document.createElement('canvas');
    canvas.width = 600;
    canvas.height = 300;
    return canvas;
  }
  const body = layer();
  const base = body.getContext('2d')!;
  base.drawImage(image, 0, 0, 600, 300);
  const joints = [
    { x: 70, y: 175, outline: 'M0 155 L45 163 Q66 178 86 170 L88 182 L43 199 L16 241 L0 242Z' },
    { x: 168, y: 193, outline: 'M93 178 L126 186 Q153 203 179 185 L188 202 L151 216 L115 259 L92 253Z' },
    { x: 210, y: 213, outline: 'M180 212 L219 211 L252 248 L253 269 L225 266Z' },
    { x: 263, y: 214, outline: 'M233 206 L277 213 L306 238 L320 264 L281 262Z' },
  ];
  const legs = joints.map(({x, y, outline}) => {
    const limb = layer();
    const mask = new Path2D(outline);
    const ctx = limb.getContext('2d')!;
    ctx.clip(mask);
    ctx.drawImage(image, 0, 0, 600, 300);
    base.globalCompositeOperation = 'destination-out';
    base.fill(mask);
    return { limb, x, y };
  });
  return { body, legs };
}

/** All effects use the same cover transform as the landscape, including portrait screens. */
export function NewYearScene() {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas=ref.current!;
    const ctx=canvas.getContext('2d')!;
    const reduced=matchMedia('(prefers-reduced-motion: reduce)');
    const branches = new Image();
    branches.src = '/images/new-year/branch-mask.png';
    const santa = new Image();
    let team: ReturnType<typeof prepareTeam> | undefined;
    santa.onload = () => { team = prepareTeam(santa); };
    santa.src='/images/new-year/santa-sleigh.png';
    let frame=0;
    const start=performance.now();
    function draw(now:number) {
      const w=canvas.clientWidth,h=canvas.clientHeight,dpr=Math.min(devicePixelRatio,2);
      if(canvas.width!==w*dpr||canvas.height!==h*dpr){canvas.width=w*dpr;canvas.height=h*dpr;}
      ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,w,h);
      const scale=Math.max(w/1819,h/865),ox=(w-1819*scale)*(w<700?.84:.5),oy=(h-865*scale)/2;
      ctx.translate(ox,oy);ctx.scale(scale,scale);
      const t=reduced.matches?0:(now-start)/1000;
      if (team && branches.complete && branches.naturalWidth) {
        const phase = t * Math.PI / 24;
        const progress = (1 - Math.cos(phase)) / 2;
        const width = Math.min(94, w / scale * .3);
        const margin = width / 2 + 5;
        const left = -ox / scale + margin;
        const right = (w - ox) / scale - margin;
        const x = right + (left - right) * progress;
        const y = 139 - 47 * Math.sin(Math.PI * progress);
        const facing = Math.sin(phase) >= 0 ? 1 : -1;
        // Reconstruct each spark from the sleigh position at its emission time.
        // Old sparks keep drifting in their original direction through a turn.
        ctx.save();
        ctx.fillStyle = '#fff1aa';
        ctx.shadowColor = '#ffb53e';
        ctx.shadowBlur = 5;
        const latest = Math.floor(t * 24);
        for (let index = latest; index >= Math.max(0, latest - 48); index--) {
          const age = t - index / 24;
          const seed = Math.sin(index * 78.233);
          const life = 1.5 + .45 * seed;
          if (age >= life || reduced.matches) continue;
          const birthPhase = index / 24 * Math.PI / 24;
          const travel = (1 - Math.cos(birthPhase)) / 2;
          const direction = Math.sin(birthPhase) >= 0 ? 1 : -1;
          const px = right + (left - right) * travel + direction * (width * .45 + age * (16 + seed * 8));
          const py = 145 - 47 * Math.sin(Math.PI * travel) + age * seed * 13 + age * age * 7;
          const fade = 1 - age / life;
          ctx.globalAlpha = fade * (.72 + .28 * Math.cos(index + age * 8));
          const radius = (.9 + Math.abs(seed)) * (.5 + fade * .5);
          ctx.beginPath();
          ctx.arc(px, py, radius, 0, Math.PI * 2);
          ctx.fill();
          if (index % 5 === 0) {
            ctx.fillRect(px - radius * 2.6, py - .45, radius * 5.2, .9);
            ctx.fillRect(px - .45, py - radius * 2.6, .9, radius * 5.2);
          }
        }
        ctx.restore();
        ctx.save();
        ctx.translate(x, y + Math.sin(t * 3) * 1.1);
        ctx.scale(facing * width / 600, width / 600);
        ctx.translate(-300, -150);
        team.legs.forEach(({limb, x: hip, y: knee}, index) => {
          ctx.save();
          ctx.translate(hip, knee);
          ctx.rotate(Math.sin(t * 5 + index * 2.3) * .22);
          ctx.drawImage(limb, -hip, -knee);
          ctx.restore();
        });
        ctx.drawImage(team.body, 0, 0);
        ctx.restore();
        // Reveal the original foreground needles through the flight layer.
        ctx.save();
        ctx.globalCompositeOperation = 'destination-out';
        ctx.drawImage(branches, 0, 0);
        ctx.restore();
      }
      // Snow drifts gently across the entire composition.
      for(let i=0;i<100;i++){
        const x=(i*197.3+t*(8+i%5))%1819,y=(i*83.7+t*(12+i%9))%865;
        ctx.fillStyle='rgba(236,247,255,.65)';ctx.beginPath();ctx.arc(x,y,1+i%3*.55,0,Math.PI*2);ctx.fill();
      }
      // Each bulb has an independent slow brightness envelope.
      const bulbs:number[][]=[];
      for(let i=0;i<16;i++){const y=245+i*15;const span=(y-200)*.35;bulbs.push([160+Math.sin(i*2.5)*span,y]);}
      for(const [cx,cy,size] of [[390,550,40],[650,555,19],[1180,550,22],[1353,550,35]]){
        for(let j=0;j<9;j++)bulbs.push([cx+Math.sin(j*2.4)*size*(j/9),cy-j*8]);
      }
      for(let j=0;j<14;j++)bulbs.push([1565+Math.cos(j*.45)*30,438+Math.sin(j*.45)*30]);
      bulbs.push([163,195],[80,760]);
      for(let i=0;i<16;i++){bulbs.push([1423+i*9,493-i*9],[1560+i*10,353+i*9]);}
      for(let i=0;i<16;i++)bulbs.push([25+i*31,45+Math.sin(i)*25]);
      for(let i=0;i<8;i++)bulbs.push([1660+i*23,25+Math.sin(i)*25]);
      for(const [i,[x,y]] of bulbs.entries()){
        const a=.08+.92*(.5+.5*Math.sin(t*2.6+i*2.4))**1.7;
        const glow=ctx.createRadialGradient(x,y,0,x,y,22);glow.addColorStop(0,`rgba(255,221,119,${a})`);glow.addColorStop(1,'rgba(255,170,30,0)');
        ctx.fillStyle=glow;ctx.fillRect(x-22,y-22,44,44);
        ctx.fillStyle=`rgba(255,248,207,${a})`;ctx.beginPath();ctx.arc(x,y,2.5,0,Math.PI*2);ctx.fill();
      }
      // A resident passes behind the lit window, constrained to the window opening.
      const visit=t%23;
      if(visit>9&&visit<16){
        ctx.save();ctx.beginPath();ctx.rect(1508,501,125,65);ctx.clip();
        const x=1490+(visit-9)*25;ctx.fillStyle='rgba(53,28,25,.52)';
        ctx.beginPath();ctx.ellipse(x,523,6,8,0,0,Math.PI*2);ctx.fill();
        ctx.beginPath();ctx.ellipse(x,550,12,23,0,0,Math.PI*2);ctx.fill();ctx.restore();
      }
      frame=requestAnimationFrame(draw);
    }
    frame=requestAnimationFrame(draw);return()=>cancelAnimationFrame(frame);
  },[]);
  return <><div className="new-year-landscape" aria-hidden="true"/><canvas ref={ref} className="new-year-effects" aria-hidden="true"/></>;
}
