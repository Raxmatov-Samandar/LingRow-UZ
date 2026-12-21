# 5-bo'lim, 89–94-mavzular: trigonometrik funksiyalar. Yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from mathlib import *

def kind(e):
    """Funksiyaning juft-toqligi (formula bo'yicha, nuqtalarda)."""
    ps = [(at(e, {'x': x}), at(e, {'x': -x})) for x in (.31, .77, 1.13, 1.9, 2.6, 3.7, 4.4)]
    ps = [p for p in ps if None not in p]
    return 'juft' if all(abs(a-b) < 1e-7 for a, b in ps) else 'toq' if all(abs(a+b) < 1e-7 for a, b in ps) else None
def KQ(p, right, wrong, explain, k):
    opts = [right, *wrong]
    return Q(p, right, wrong, explain, lambda: only(o for o in opts if kind(o.strip('$').split('==')[1]) == k))
def grows(e, a, b, sign=1):
    """[a; b] da o'sadimi (sign=-1 — kamayadimi)."""
    xs = [a + (b - a) * k / 50 for k in range(1, 50)]; vs = [at(e, {'x': x}) for x in xs]
    return None not in vs and all(sign * (v - u) > 0 for u, v in zip(vs, vs[1:]))
def MQ(p, right, wrong, explain, e, sign=1):
    def ends(o): return [float(value(t)) for t in o.strip('$').replace('\\left', '').replace('\\right', '')[1:-1].split(';')]
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if grows(e, *ends(o), sign)))

T89 = topic(89, "Trigonometrik funksiyalarning aniqlanish sohasi va qiymatlar to'plami", [
  H("Asosiy jadval"),
  TB(["Funksiya", "Aniqlanish sohasi", "Qiymatlar to'plami"], [
    [r"$\sin x$", "istalgan son", r"$[-1;1]$"], [r"$\cos x$", "istalgan son", r"$[-1;1]$"],
    [r"$\tg x$", r"$x\ne\frac{\pi}{2}+\pi n$", "istalgan son"], [r"$\ctg x$", r"$x\ne\pi n$", "istalgan son"],
  ]),
  H("Qiymatlar to'plamini topish"),
  P(r"$y==a\sin x+b$ uchun $-1\le\sin x\le 1$ dan boshlab, $a$ ga ko'paytiramiz va $b$ ni qo'shamiz. Natija: $[b-|a|;b+|a|]$."),
  P(r"$y==a\sin x+b\cos x$ uchun:"),
  FM(r"-\sqrt{a^2+b^2}\le a\sin x+b\cos x\le\sqrt{a^2+b^2}"),
  P(r"$\sin^2 x$ va $\cos^2 x$ ning qiymatlari $[0;1]$ da. $\sin x\cos x=\frac{1}{2}\sin 2x$, uning qiymatlari $\left[-\frac{1}{2};\frac{1}{2}\right]$ da."),
  H("Kvadrat ifoda"),
  P(r"$\cos 2x+4\sin x$ kabi ifodada $t==\sin x$ deymiz va $[-1;1]$ kesmada kvadrat funksiyaning eng katta, eng kichik qiymatini topamiz."),
  W(r"Parabola uchi $[-1;1]$ dan **tashqarida** bo'lsa, eng katta va eng kichik qiymat kesma uchlarida bo'ladi — uchdagi qiymatni olmang."),
], [
  EX(r"$y==3-2\cos x$ ning qiymatlar to'plamini toping.", [r"$-2\cos x$ ning qiymatlari $[-2;2]$ da.", r"$3$ ni qo'shamiz: $3-2=1$ va $3+2=5$."], r"$[1;5]$"),
  EX(r"$y==\tg 2x$ ning aniqlanish sohasini toping.", [r"$2x\ne\frac{\pi}{2}+\pi n$.", r"$x\ne\frac{\pi}{4}+\frac{\pi n}{2}$."], r"$x\ne\frac{\pi}{4}+\frac{\pi n}{2}$"),
  EX(r"$y==3\sin x+4\cos x$ ning eng katta qiymatini toping.", [r"$\sqrt{3^2+4^2}=5$."], r"$5$"),
  EX(r"$y==\sin^2 x-4\sin x$ ning qiymatlar to'plamini toping.", [r"$\sin x$ ni $t$ deymiz: $t^2-4t$, uchi $2$ da — $[-1;1]$ dan tashqarida.", r"Uchlarda: $(-1)^2-4\cdot(-1)=5$ va $1^2-4\cdot 1=-3$."], r"$[-3;5]$"),
], [
  RQ(r"$y==2\sin x+5$ ning qiymatlar to'plamini toping.", r"$[3;7]$", [r"$[-2;2]$", r"$[5;7]$", r"$[4;6]$"], r"$5-2=3$ dan $5+2=7$ gacha.", r"2\sin x+5"),
  TD(r"$y==\ctg x$ ning aniqlanish sohasini toping.", r"$x\ne\pi n$", [r"$x\ne\frac{\pi}{2}+\pi n$", r"$x\ne 2\pi n$", "Istalgan son"], r"$\ctg x=\frac{\cos x}{\sin x}$, maxraj $\pi n$ nuqtalarda nol.", r"\ctg x"),
  TD(r"$y==\frac{1}{\cos x-1}$ ning aniqlanish sohasini toping.", r"$x\ne 2\pi n$", [r"$x\ne\pi n$", r"$x\ne\frac{\pi}{2}+\pi n$", r"$x\ne\pi+2\pi n$"], r"Maxraj $\cos x==1$ bo'lganda nol, bu $2\pi n$ nuqtalar.", r"\frac{1}{\cos x-1}"),
  Q(r"$y==5\sin x-12\cos x$ ning eng katta qiymatini toping.", r"$13$", [r"$5$", r"$7$", r"$17$"], r"$\sqrt{5^2+12^2}=13$.", lambda: F(round(vrange(r"5\sin x-12\cos x")[1], 3)).limit_denominator(100)),
  RQ(r"$y==\sin x\cos x$ ning qiymatlar to'plamini toping.", r"$[-0{,}5;0{,}5]$", [r"$[-1;1]$", r"$[-2;2]$", r"$[0;0{,}5]$"], r"$\sin x\cos x=\frac{1}{2}\sin 2x$.", r"\sin x\cos x"),
  RQ(r"$y==3\cos^2 x-1$ ning qiymatlar to'plamini toping.", r"$[-1;2]$", [r"$[-4;2]$", r"$[-1;1]$", r"$[0;2]$"], r"$\cos^2 x$ ning qiymatlari $[0;1]$ da: $3\cdot 0-1=-1$ va $3\cdot 1-1=2$.", r"3\cos^2 x-1"),
  RQ(r"$y==\sin^4 x+\cos^4 x$ ning qiymatlar to'plamini toping.", r"$[0{,}5;1]$", [r"$[0;1]$", r"$[0;2]$", r"$[1;2]$"], r"$1-\frac{1}{2}\sin^2 2x$: eng kichik qiymati $1-0{,}5=0{,}5$, eng kattasi $1$.", r"\sin^4 x+\cos^4 x"),
  RQ(r"$y==\cos 2x+2\sin x$ ning qiymatlar to'plamini toping.", r"$[-3;1{,}5]$", [r"$[-3;3]$", r"$[-1;1{,}5]$", r"$[-3;1]$"], r"$\sin x$ ni $t$ desak, $1-2t^2+2t$. Uchi $0{,}5$ da: $1-2\cdot 0{,}25+1=1{,}5$. $-1$ da: $1-2-2=-3$.", r"\cos 2x+2\sin x"),
  Q(r"$y==\sqrt{\cos x-1}$ funksiyaning $[0;2\pi]$ kesmada nechta nuqtada qiymati mavjud?", r"$2$", [r"$0$", r"$1$", "Cheksiz ko'p"], r"$\cos x-1\ge 0$ faqat $\cos x==1$ da bajariladi: $0$ va $2\pi$ nuqtalar.",
    lambda: F(sum(at(r"\sqrt{\cos x-1}", {'x': k * math.pi / 360}) is not None for k in range(721))), S(r"\cos x==1")),
  Q(r"$a$ ning nechta butun qiymatida $\sin x+\cos x==a$ tenglamaning ildizi bor?", r"$3$", [r"$1$", r"$2$", r"$5$"], r"$|a|\le\sqrt{2}$, butunlari $-1$, $0$, $1$.", lambda: F(sum(bool(troots(f"\\sin x+\\cos x=={a}")) for a in range(-4, 5)))),
])

T90 = topic(90, "Trigonometrik funksiyalarning juftligi, toqligi va davriyligi", [
  H("Juft va toq"),
  P(r"$\cos x$ — **juft**: $\cos(-x)=\cos x$. $\sin x$, $\tg x$, $\ctg x$ — **toq**: $\sin(-x)=-\sin x$."),
  L(["Juft · juft va toq · toq — juft.", "Juft · toq — toq.", "Juft + toq (ikkalasi ham noldan farqli) — na juft, na toq."]),
  H("Davr"),
  P(r"$f(x+T)==f(x)$ hamma $x$ da bajarilsa, $T$ — davr. **Eng kichik musbat davr** asosiy davr deyiladi: $\sin x$ va $\cos x$ da $2\pi$, $\tg x$ va $\ctg x$ da $\pi$."),
  H("Argument koeffitsiyenti"),
  TB(["Funksiya", "Asosiy davri"], [[r"$\sin(kx+b)$, $\cos(kx+b)$", r"$\frac{2\pi}{|k|}$"], [r"$\tg(kx+b)$, $\ctg(kx+b)$", r"$\frac{\pi}{|k|}$"]]),
  P(r"Oldidagi ko'paytuvchi, qo'shiluvchi son va $b$ surilish davrga ta'sir qilmaydi."),
  H("Yig'indining davri"),
  P(r"Har bir qo'shiluvchining davrini topib, ularning **eng kichik umumiy karralisini** olamiz: $\sin 2x$ da $\pi$, $\sin 3x$ da $\frac{2\pi}{3}$, yig'indida $2\pi$."),
  W(r"$\sin^2 x$ ning davri $2\pi$ emas, $\pi$: $\sin^2 x=\frac{1-\cos 2x}{2}$. Darajani avval pasaytiring."),
], [
  EX(r"$y==5\cos\left(4x-\frac{\pi}{3}\right)+1$ ning asosiy davrini toping.", [r"$k$ — $4$: $\frac{2\pi}{4}=\frac{\pi}{2}$."], r"$\frac{\pi}{2}$"),
  EX(r"$f(x)==x^2\sin x$ juftmi yoki toqmi?", [r"$x^2$ juft, $\sin x$ toq.", r"$(-x)^2\sin(-x)=-x^2\sin x$."], "Toq"),
  EX(r"$y==\sin\frac{x}{2}+\cos\frac{x}{3}$ ning asosiy davrini toping.", [r"Davrlar: $2\pi:\frac{1}{2}=4\pi$ va $2\pi:\frac{1}{3}=6\pi$.", r"$4$ va $6$ ning EKUK i $12$: davr $12\pi$."], r"$12\pi$"),
  EX(r"$y==\sin x\cos x$ ning asosiy davrini toping.", [r"$\sin x\cos x=\frac{1}{2}\sin 2x$.", r"$2\pi:2=\pi$."], r"$\pi$"),
], [
  PQ(r"$y==\sin 5x$ ning asosiy davrini toping.", r"$\frac{2\pi}{5}$", [r"$\frac{\pi}{5}$", r"$10\pi$", r"$2\pi$"], r"$2\pi:5=\frac{2\pi}{5}$.", r"\sin 5x"),
  PQ(r"$y==\tg\frac{x}{3}$ ning asosiy davrini toping.", r"$3\pi$", [r"$\frac{\pi}{3}$", r"$6\pi$", r"$\pi$"], r"$\pi:\frac{1}{3}=3\pi$.", r"\tg\frac{x}{3}"),
  PQ(r"$y==\cos^2 x$ ning asosiy davrini toping.", r"$\pi$", [r"$2\pi$", r"$\frac{\pi}{2}$", r"$4\pi$"], r"$\cos^2 x=\frac{1+\cos 2x}{2}$, davr $2\pi:2=\pi$.", r"\cos^2 x"),
  KQ("Qaysi funksiya juft?", r"$y==x\sin x$", [r"$y==x\cos x$", r"$y==\sin x+1$", r"$y==\tg x$"], r"Ikki toq funksiya ko'paytmasi juft: $(-x)\sin(-x)=x\sin x$.", 'juft'),
  KQ("Qaysi funksiya toq?", r"$y==\sin x\cos x$", [r"$y==\cos 2x$", r"$y==\sin^2 x$", r"$y==\sin x+\cos x$"], r"Toq va juftning ko'paytmasi: $\sin(-x)\cos(-x)=-\sin x\cos x$.", 'toq'),
  PQ(r"$y==\sin 2x+\cos 3x$ ning asosiy davrini toping.", r"$2\pi$", [r"$\pi$", r"$\frac{\pi}{3}$", r"$6\pi$"], r"Davrlar $\pi$ va $\frac{2\pi}{3}$. Ikkalasiga butun marta karrali eng kichigi $2\pi$.", r"\sin 2x+\cos 3x"),
  PQ(r"$y==\cos^2 3x-\sin^2 3x$ ning asosiy davrini toping.", r"$\frac{\pi}{3}$", [r"$\frac{2\pi}{3}$", r"$\frac{\pi}{6}$", r"$2\pi$"], r"$\cos^2 3x-\sin^2 3x=\cos 6x$, davr $2\pi:6=\frac{\pi}{3}$.", r"\cos^2 3x-\sin^2 3x"),
  Q(r"$f(x)$ — davri $4$ bo'lgan davriy funksiya, $f(1)==7$. $f(13)+f(-3)$ ni toping.", r"$14$", [r"$0$", r"$7$", r"$10$"], r"$13=1+3\cdot 4$, $-3=1-4$: ikkalasi ham $f(1)$ ga teng, $7+7=14$.", lambda: (lambda f: f(13)+f(-3))(lambda x: F({0: 2, 1: 7, 2: 3, 3: 5}[x % 4]))),
  PQ(r"$y==|\sin x|$ ning asosiy davrini toping.", r"$\pi$", [r"$2\pi$", r"$\frac{\pi}{2}$", r"$4\pi$"], r"$|\sin(x+\pi)|=|-\sin x|=|\sin x|$.", r"|\sin x|"),
  Q("Qaysi funksiya juft ham, toq ham emas?", r"$y==\sin x+\cos x$", [r"$y==\sin x\cos x$", r"$y==\cos x+x^2$", r"$y==\tg x+x$"], "Toq va juft funksiyalar yig'indisi na juft, na toq.",
    lambda: only(o for o in (r"$y==\sin x+\cos x$", r"$y==\sin x\cos x$", r"$y==\cos x+x^2$", r"$y==\tg x+x$") if kind(o.strip('$').split('==')[1]) is None)),
])

T91 = topic(91, "y = cos x funksiya, uning xossalari va grafigi", [
  H("Grafik"),
  G([r"\cos x"], (-4, 4), (-2, 2), [(-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1)], pi=True),
  P(r"Grafik — **kosinusoida**. U $2\pi$ da takrorlanadi va $Oy$ o'qiga nisbatan simmetrik."),
  H("Xossalari"),
  L([r"Aniqlanish sohasi — hamma sonlar, qiymatlar to'plami $[-1;1]$.", r"Juft, asosiy davri $2\pi$.",
     r"Nollari: $\frac{\pi}{2}+\pi n$.", r"$2\pi n$ nuqtalarda eng katta qiymati $1$, $\pi+2\pi n$ nuqtalarda eng kichik qiymati $-1$.",
     r"$[2\pi n;\pi+2\pi n]$ da kamayadi, $[-\pi+2\pi n;2\pi n]$ da o'sadi."]),
  H("Grafikni o'zgartirish"),
  TB(["Funksiya", r"$\cos x$ grafigi bilan nima bo'ladi"], [
    [r"$\cos x+b$", r"$b$ birlik yuqoriga suriladi"], [r"$\cos(x-c)$", r"$c$ birlik o'ngga suriladi"],
    [r"$a\cos x$", r"$Oy$ bo'yicha $a$ marta cho'ziladi"], [r"$\cos kx$", r"$Ox$ bo'yicha $k$ marta siqiladi"], [r"$-\cos x$", r"$Ox$ o'qiga nisbatan akslanadi"],
  ]),
  H("Taqqoslash"),
  P(r"$[0;\pi]$ da kosinus **kamayadi**: $\cos 1>\cos 2>\cos 3$. Boshqa burchaklarni avval shu kesmaga keltiring."),
  W("O'tkir burchakda burchak kattalashsa, kosinus kichrayadi: $\\cos 50^\\circ<\\cos 40^\\circ$. Sinusda esa aksincha."),
], [
  EX(r"Taqqoslang: $\cos 100^\circ$ va $\cos 130^\circ$", [r"Ikkala burchak ham $[0;\pi]$ da, kosinus kamayadi.", r"$\cos 100^\circ>\cos 130^\circ$."], "Birinchisi katta"),
  EX(r"$y==2\cos x-3$ ning eng katta va eng kichik qiymatini toping.", [r"$2\cdot 1-3=-1$ va $2\cdot(-1)-3=-5$."], r"$-1$ va $-5$"),
  EX(r"$y==\cos x$ grafigini qanday surib $y==\sin x$ grafigini hosil qilish mumkin?", [r"$\sin x=\cos\left(x-\frac{\pi}{2}\right)$.", r"Argumentdan $\frac{\pi}{2}$ ayirilgan — grafik o'ngga suriladi."], r"$\frac{\pi}{2}$ birlik o'ngga"),
  EX(r"$y==\cos x$ funksiyaning $\left[\frac{\pi}{3};\frac{3\pi}{2}\right]$ kesmadagi eng katta va eng kichik qiymatini toping.", [r"Uchlarda: $\cos\frac{\pi}{3}=\frac{1}{2}$, $\cos\frac{3\pi}{2}=0$.", r"Kesma ichida $\pi$ nuqta bor: $\cos\pi=-1$."], r"$\frac{1}{2}$ va $-1$"),
], [
  Q("Eng katta sonni toping.", r"$\cos 1$", [r"$\cos 2$", r"$\cos 3$", r"$\cos 1{,}5$"], r"$[0;\pi]$ da kosinus kamayadi — eng kichik burchakniki eng katta.", lambda: norm(max(math.cos(t) for t in (1, 2, 3, 1.5)))),
  MQ(r"$y==\cos x$ qaysi kesmada o'sadi?", r"$[\pi;2\pi]$", [r"$[0;\pi]$", r"$\left[\frac{\pi}{2};\frac{3\pi}{2}\right]$", r"$\left[-\frac{\pi}{2};\frac{\pi}{2}\right]$"], r"$\pi$ da eng kichik qiymat $-1$, $2\pi$ da eng katta qiymat $1$.", r"\cos x"),
  RQ(r"$y==-3\cos x+2$ ning qiymatlar to'plamini toping.", r"$[-1;5]$", [r"$[-3;3]$", r"$[-5;1]$", r"$[2;5]$"], r"$2-3=-1$ dan $2+3=5$ gacha.", r"-3\cos x+2"),
  PQ(r"$y==4\cos\frac{x}{2}-1$ ning asosiy davrini toping.", r"$4\pi$", [r"$\pi$", r"$2\pi$", r"$8\pi$"], r"$2\pi:\frac{1}{2}=4\pi$.", r"4\cos\frac{x}{2}-1"),
  Q(r"$y==\cos x$ ning $\left[0;\frac{2\pi}{3}\right]$ kesmadagi eng kichik qiymatini toping.", r"$-\frac{1}{2}$", [r"$-1$", r"$0$", r"$-\frac{\sqrt{3}}{2}$"], r"Kesmada kamayadi, eng kichigi o'ng uchida: $\cos\frac{2\pi}{3}=-\frac{1}{2}$.", lambda: norm(min(math.cos(2*math.pi/3*k/600) for k in range(601)))),
  Q(r"$y==\cos x$ grafigi $3$ birlik pastga va $\frac{\pi}{4}$ birlik chapga surildi. Hosil bo'lgan funksiyani toping.", r"$y==\cos\left(x+\frac{\pi}{4}\right)-3$", [r"$y==\cos\left(x-\frac{\pi}{4}\right)-3$", r"$y==\cos\left(x+\frac{\pi}{4}\right)+3$", r"$y==\cos(x-3)+\frac{\pi}{4}$"], "Chapga surishda argumentga qo'shiladi, pastga surishda funksiyadan ayiriladi.",
    lambda: only(o for o in (r"$y==\cos\left(x+\frac{\pi}{4}\right)-3$", r"$y==\cos\left(x-\frac{\pi}{4}\right)-3$", r"$y==\cos\left(x+\frac{\pi}{4}\right)+3$", r"$y==\cos(x-3)+\frac{\pi}{4}$") if all(abs(value(o.strip('$').split('==')[1], {'x': x-math.pi/4}) - (math.cos(x)-3)) < 1e-9 for x in (.3, 1.2, 2.5)))),
  Q(r"$y==\cos x$ va $y==\frac{1}{4}$ grafiklari $[0;4\pi]$ kesmada nechta nuqtada kesishadi?", r"$4$", [r"$2$", r"$3$", r"$8$"], r"Har $2\pi$ uzunlikda ikkitadan, kesmada ikkita davr bor.", lambda: F(len(troots(r"\cos x==\frac{1}{4}", 0, 4*math.pi)))),
  Q(r"$\cos x==x^2+1$ tenglamaning nechta ildizi bor?", r"$1$", [r"$0$", r"$2$", "Cheksiz ko'p"], r"Chap tomon $1$ dan katta emas, o'ng tomon $1$ dan kichik emas. Tenglik faqat $x==0$ da.", lambda: F(len(troots(r"\cos x==x^2+1"))), {'x': 0}),
  Q("Qaysi tengsizlik to'g'ri?", r"$\cos 20^\circ>\cos 70^\circ$", [r"$\cos 20^\circ<\cos 21^\circ$", r"$\cos 100^\circ>\cos 90^\circ$", r"$\cos 170^\circ>\cos 160^\circ$"], r"$0^\circ$ dan $180^\circ$ gacha kosinus kamayadi.", lambda: only(o for o in (r"$\cos 20^\circ>\cos 70^\circ$", r"$\cos 20^\circ<\cos 21^\circ$", r"$\cos 100^\circ>\cos 90^\circ$", r"$\cos 170^\circ>\cos 160^\circ$") if holds(o, {}))),
  Q(r"$y==a\cos x+b$ ning qiymatlar to'plami $[-2;8]$, $a>0$. $a+b$ ni toping.", r"$8$", [r"$3$", r"$5$", r"$6$"], r"$b+a==8$, $b-a==-2$: $b==3$, $a==5$.", lambda: only(F(a+b) for a in range(1, 30) for b in range(-30, 30) if b-a == -2 and b+a == 8), {'a': 5, 'b': 3}),
])

T92 = topic(92, "y = sin x funksiya, uning xossalari va grafigi", [
  H("Grafik"),
  G([r"\sin x"], (-4, 4), (-2, 2), [(-2, 0), (-1, -1), (0, 0), (1, 1), (2, 0)], pi=True),
  P(r"Grafik — **sinusoida**. U koordinata boshiga nisbatan simmetrik va $\cos x$ grafigining $\frac{\pi}{2}$ birlik o'ngga surilgani."),
  H("Xossalari"),
  L([r"Aniqlanish sohasi — hamma sonlar, qiymatlar to'plami $[-1;1]$.", r"Toq, asosiy davri $2\pi$.", r"Nollari: $\pi n$.",
     r"$\frac{\pi}{2}+2\pi n$ nuqtalarda eng katta qiymati $1$, $-\frac{\pi}{2}+2\pi n$ nuqtalarda eng kichik qiymati $-1$.",
     r"$\left[-\frac{\pi}{2}+2\pi n;\frac{\pi}{2}+2\pi n\right]$ da o'sadi, $\left[\frac{\pi}{2}+2\pi n;\frac{3\pi}{2}+2\pi n\right]$ da kamayadi."]),
  H("Grafikni cho'zish va siqish"),
  G([r"\sin x", r"2\sin x", r"\sin 2x"], (0, 4), (-3, 3), [(1, 1), (1, 2)], pi=True),
  P(r"$2\sin x$ da balandlik ikki marta oshadi, davr o'zgarmaydi. $\sin 2x$ da balandlik o'zgarmaydi, davr ikki marta qisqaradi."),
  H("Taqqoslash"),
  P(r"$\left[-\frac{\pi}{2};\frac{\pi}{2}\right]$ da sinus o'sadi. Undan tashqaridagi burchakni $\sin(\pi-x)=\sin x$ bilan keltiramiz: $\sin 2=\sin(\pi-2)$, bu yerda $\pi-2$ taxminan $1{,}14$."),
  W(r"$\sin 3<\sin 1$, garchi $3>1$ bo'lsa ham: $3$ radian $\pi$ ga yaqin, sinusi nolga yaqin."),
], [
  EX(r"$\sin 1$, $\sin 2$, $\sin 3$ sonlarni o'sish tartibida joylashtiring.", [r"$\sin 2=\sin(\pi-2)$, burchak taxminan $1{,}14$; $\sin 3=\sin(\pi-3)$, burchak taxminan $0{,}14$.", r"O'sish tartibi burchaklarniki kabi: $\sin 3<\sin 1<\sin 2$."], r"$\sin 3$, $\sin 1$, $\sin 2$"),
  EX(r"$y==3\sin 2x+1$ ning davri va qiymatlar to'plamini toping.", [r"Davr: $2\pi:2=\pi$.", r"$1-3=-2$, $1+3=4$."], r"$\pi$ va $[-2;4]$"),
  EX(r"$y==\sin x$ ning $\left[\frac{\pi}{6};\pi\right]$ kesmadagi eng katta va eng kichik qiymatini toping.", [r"Uchlarda: $\sin\frac{\pi}{6}=\frac{1}{2}$, $\sin\pi=0$.", r"Ichida: $\sin\frac{\pi}{2}=1$."], r"$1$ va $0$"),
  EX(r"$\sin x==\frac{x}{10}$ tenglamaning nechta musbat ildizi bor?", [r"$\frac{x}{10}\le 1$, demak $x\le 10$ da qidiramiz.", r"To'g'ri chiziq sinusoidaning $(0;\pi)$ dagi to'lqinini bir marta, $(2\pi;3\pi)$ dagisini ikki marta kesadi."], r"$3$ ta"),
], [
  Q("Eng katta sonni toping.", r"$\sin 2$", [r"$\sin 1$", r"$\sin 3$", r"$\sin 4$"], r"$\frac{\pi}{2}$ ga eng yaqin burchak — $2$ (farqi $0{,}43$; $1$ niki $0{,}57$).", lambda: norm(max(math.sin(t) for t in (1, 2, 3, 4)))),
  MQ(r"$y==\sin x$ qaysi kesmada kamayadi?", r"$\left[\frac{\pi}{2};\frac{3\pi}{2}\right]$", [r"$[0;\pi]$", r"$[\pi;2\pi]$", r"$\left[-\frac{\pi}{2};\frac{\pi}{2}\right]$"], r"$\frac{\pi}{2}$ da $1$, $\frac{3\pi}{2}$ da $-1$.", r"\sin x", -1),
  RQ(r"$y==4-\sin x$ ning qiymatlar to'plamini toping.", r"$[3;5]$", [r"$[-1;1]$", r"$[3;4]$", r"$[4;5]$"], r"$4-1=3$ va $4+1=5$.", r"4-\sin x"),
  PQ(r"$y==2\sin\left(3x+\frac{\pi}{5}\right)$ ning asosiy davrini toping.", r"$\frac{2\pi}{3}$", [r"$\frac{\pi}{3}$", r"$6\pi$", r"$\frac{4\pi}{3}$"], r"$2\pi:3=\frac{2\pi}{3}$.", r"2\sin\left(3x+\frac{\pi}{5}\right)"),
  Q("Qaysi tenglik ayniyat?", r"$\sin x==\cos\left(x-\frac{\pi}{2}\right)$", [r"$\sin x==\cos(x-\pi)$", r"$\sin x==\cos\left(x+\frac{\pi}{2}\right)$", r"$\sin x==-\sin(x+2\pi)$"], r"Kosinusoida $\frac{\pi}{2}$ birlik o'ngga surilsa, sinusoida hosil bo'ladi.",
    lambda: only(o for o in (r"$\sin x==\cos\left(x-\frac{\pi}{2}\right)$", r"$\sin x==\cos(x-\pi)$", r"$\sin x==\cos\left(x+\frac{\pi}{2}\right)$", r"$\sin x==-\sin(x+2\pi)$") if all(abs(value(o.strip('$').split('==')[0], {'x': x}) - value(o.strip('$').split('==')[1], {'x': x})) < 1e-9 for x in (.4, 1.9, 3.3)))),
  Q(r"$y==\sin x$ ning $\left[\frac{\pi}{4};\frac{5\pi}{6}\right]$ kesmadagi eng kichik qiymatini toping.", r"$\frac{1}{2}$", [r"$\frac{\sqrt{2}}{2}$", r"$0$", r"$-\frac{1}{2}$"], r"Uchlarda $\frac{\sqrt{2}}{2}$ va $\sin\frac{5\pi}{6}=\frac{1}{2}$; ichida eng katta qiymat $1$.", lambda: norm(min(math.sin(math.pi/4+(5/6-1/4)*math.pi*k/600) for k in range(601)))),
  Q(r"$y==\sin x$ va $y==0{,}5$ grafiklari $[0;3\pi]$ kesmada nechta nuqtada kesishadi?", r"$4$", [r"$2$", r"$3$", r"$6$"], r"$(0;\pi)$ da ikkita, $(2\pi;3\pi)$ da ikkita.", lambda: F(len(troots(r"\sin x==0{,}5", 0, 3*math.pi)))),
  Q(r"$\sin 70^\circ$, $\sin 100^\circ$, $\sin 170^\circ$ sonlardan eng kichigini toping.", r"$\sin 170^\circ$", [r"$\sin 70^\circ$", r"$\sin 100^\circ$", "Hammasi teng"], r"$\sin 170^\circ=\sin 10^\circ$, $\sin 100^\circ=\sin 80^\circ$. Eng kichik burchak — $10^\circ$.", lambda: norm(min(math.sin(math.radians(d)) for d in (70, 100, 170)))),
  Q(r"$y==a\sin x$ grafigi $\left(\frac{\pi}{6};3\right)$ nuqtadan o'tadi. $a$ ni toping.", r"$6$", [r"$1{,}5$", r"$3$", r"$2\sqrt{3}$"], r"$a\cdot\frac{1}{2}==3$, $a==6$.", lambda: norm(3/math.sin(math.pi/6)), {'a': 6}),
  Q(r"$y==\sin^2 x-2\sin x+3$ ning eng katta qiymatini toping.", r"$6$", [r"$2$", r"$3$", r"$5$"], r"$(\sin x-1)^2+2$ — $\sin x==-1$ da eng katta: $(-1-1)^2+2=6$.", lambda: F(round(vrange(r"\sin^2 x-2\sin x+3")[1], 3)).limit_denominator(100), S(r"\sin x==-1")),
])

T93 = topic(93, "y = tg x va y = ctg x funksiyalar, ularning xossalari va grafigi", [
  H(r"$y==\tg x$"),
  G([r"\tg x"], (-3, 3), (-4, 4), [(0, 0), (-2, 0), (2, 0)], [-3, -1, 1, 3], pi=True),
  L([r"Aniqlanish sohasi: $x\ne\frac{\pi}{2}+\pi n$, qiymatlari — hamma sonlar.", r"Toq, asosiy davri $\pi$, nollari $\pi n$.",
     r"Har bir $\left(-\frac{\pi}{2}+\pi n;\frac{\pi}{2}+\pi n\right)$ oraliqda **o'sadi**.", r"Asimptotalari: $x==\frac{\pi}{2}+\pi n$ vertikal chiziqlar."]),
  H(r"$y==\ctg x$"),
  G([r"\ctg x"], (-2, 4), (-4, 4), [(-1, 0), (1, 0), (3, 0)], [-2, 0, 2, 4], pi=True),
  L([r"Aniqlanish sohasi: $x\ne\pi n$, qiymatlari — hamma sonlar.", r"Toq, asosiy davri $\pi$, nollari $\frac{\pi}{2}+\pi n$.", r"Har bir $(\pi n;\pi+\pi n)$ oraliqda **kamayadi**."]),
  H("Bog'lanish"),
  FM(r"\ctg x=\tg\left(\frac{\pi}{2}-x\right), \qquad \ctg x=\frac{1}{\tg x}"),
  W(r"«Tangens butun aniqlanish sohasida o'sadi» deyish xato: $\frac{\pi}{4}$ dan $\frac{3\pi}{4}$ ga o'tganda qiymat $1$ dan $-1$ ga tushadi. U faqat har bir **oraliqda** o'sadi."),
], [
  EX(r"Taqqoslang: $\tg 1$ va $\tg 1{,}5$", [r"Ikkala burchak $\left(0;\frac{\pi}{2}\right)$ da, tangens o'sadi.", r"$\tg 1<\tg 1{,}5$."], "Ikkinchisi katta"),
  EX(r"$y==\tg\left(x-\frac{\pi}{3}\right)$ ning aniqlanish sohasini toping.", [r"$x-\frac{\pi}{3}\ne\frac{\pi}{2}+\pi n$.", r"$x\ne\frac{5\pi}{6}+\pi n$."], r"$x\ne\frac{5\pi}{6}+\pi n$"),
  EX(r"$y==\ctg 4x$ ning asosiy davrini toping.", [r"$\pi:4=\frac{\pi}{4}$."], r"$\frac{\pi}{4}$"),
  EX(r"$y==\tg x$ ning $\left[-\frac{\pi}{4};\frac{\pi}{3}\right]$ kesmadagi eng katta va eng kichik qiymatini toping.", [r"Kesmada tangens o'sadi, qiymatlar uchlarda.", r"$\tg\frac{\pi}{3}=\sqrt{3}$, $\tg\left(-\frac{\pi}{4}\right)=-1$."], r"$\sqrt{3}$ va $-1$"),
], [
  PQ(r"$y==\tg 2x$ ning asosiy davrini toping.", r"$\frac{\pi}{2}$", [r"$\pi$", r"$2\pi$", r"$\frac{\pi}{4}$"], r"$\pi:2=\frac{\pi}{2}$.", r"\tg 2x"),
  TD(r"$y==\tg\left(x+\frac{\pi}{4}\right)$ ning aniqlanish sohasini toping.", r"$x\ne\frac{\pi}{4}+\pi n$", [r"$x\ne\frac{\pi}{2}+\pi n$", r"$x\ne-\frac{\pi}{4}+\pi n$", r"$x\ne\frac{\pi}{4}+2\pi n$"], r"$x+\frac{\pi}{4}\ne\frac{\pi}{2}+\pi n$.", r"\tg\left(x+\frac{\pi}{4}\right)"),
  Q("Eng katta sonni toping.", r"$\tg 80^\circ$", [r"$\tg 20^\circ$", r"$\tg 100^\circ$", r"$\tg 250^\circ$"], r"$\tg 100^\circ$ manfiy, $\tg 250^\circ=\tg 70^\circ$. O'tkir burchakda tangens o'sadi, $80^\circ$ niki eng katta.", lambda: norm(max(math.tan(math.radians(d)) for d in (80, 20, 100, 250)))),
  TD(r"$y==\ctg\frac{x}{2}$ ning aniqlanish sohasini toping.", r"$x\ne 2\pi n$", [r"$x\ne\pi n$", r"$x\ne\frac{\pi n}{2}$", r"$x\ne\pi+2\pi n$"], r"$\frac{x}{2}\ne\pi n$, demak $x\ne 2\pi n$.", r"\ctg\frac{x}{2}"),
  Q(r"$y==\tg x$ ning $\left[\frac{\pi}{6};\frac{\pi}{4}\right]$ kesmadagi eng katta va eng kichik qiymatlari ko'paytmasini toping.", r"$\frac{\sqrt{3}}{3}$", [r"$1$", r"$\sqrt{3}$", r"$\frac{1}{3}$"], r"$\tg\frac{\pi}{4}\cdot\tg\frac{\pi}{6}=\frac{\sqrt{3}}{3}$.", lambda: (lambda v: norm(max(v)*min(v)))([math.tan(math.pi/6+math.pi/12*k/200) for k in range(201)])),
  Q("Qaysi funksiya o'zining har bir aniqlanish oralig'ida kamayadi?", r"$y==\ctg x$", [r"$y==\tg x$", r"$y==-\ctg x$", r"$y==\tg 2x$"], r"$\ctg x$ kamayadi; $-\ctg x$ va tangenslar o'sadi.",
    lambda: only(o for o in (r"$y==\ctg x$", r"$y==\tg x$", r"$y==-\ctg x$", r"$y==\tg 2x$") if grows(o.strip('$').split('==')[1], .1, .7, -1))),
  Q(r"$y==\tg x$ va $y==2$ grafiklari $[0;3\pi]$ kesmada nechta nuqtada kesishadi?", r"$3$", [r"$1$", r"$2$", r"$6$"], r"Har $\pi$ uzunlikdagi davrda bittadan.", lambda: F(len(troots(r"\tg x==2", 0, 3*math.pi)))),
  EQ(r"\tg 1\cdot\ctg 1+\tg(\pi+2)-\tg 2", r"$1$", [r"$0$", r"$2$", r"$2\tg 2$"], r"$\tg 1\cdot\ctg 1=1$, $\tg(\pi+2)=\tg 2$."),
  Q("Qaysi son manfiy?", r"$\ctg 2$", [r"$\tg 1$", r"$\ctg 1$", r"$\tg 4$"], r"$2$ radian II chorakda. $4$ radian III chorakda, tangens musbat.", lambda: E(only(o for o in (r"\ctg 2", r"\tg 1", r"\ctg 1", r"\tg 4") if value(o) < 0))),
  PQ(r"$y==\tg x+\ctg x$ ning asosiy davrini toping.", r"$\pi$", [r"$\frac{\pi}{2}$", r"$2\pi$", r"$4\pi$"], r"$\tg x+\ctg x=\frac{2}{\sin 2x}$, davr $2\pi:2=\pi$.", r"\tg x+\ctg x"),
])

T94 = topic(94, "Murakkab trigonometriya", [
  H("Qaysi usulni tanlash"),
  TB(["Belgisi", "Usul"], [
    ["burchaklar ikki martadan oshib boradi", "sinusga ko'paytirib-bo'lish"], ["juft darajalar", "darajani pasaytirish"],
    ["burchaklar yig'indisi yoki ayirmasi jadvalda", "yig'indini ko'paytmaga aylantirish"], [r"$a\sin x+b\cos x$", "yordamchi burchak"], ["maxrajda sinus va kosinus", "umumiy maxraj, keyin ikkilangan burchak"],
  ]),
  H("Zanjirlar"),
  FM(r"\cos\alpha\cos 2\alpha\cos 4\alpha=\frac{\sin 8\alpha}{8\sin\alpha}"),
  P(r"Kosinuslar yig'indisi $\cos\alpha+\cos 3\alpha+\cos 5\alpha$ ni ham $2\sin\alpha$ ga ko'paytirib-bo'lamiz: natija $\frac{\sin 6\alpha}{2\sin\alpha}$."),
  H("Baholash usuli"),
  P(r"$\sin x+\cos 4x==2$ da har qo'shiluvchi $1$ dan katta emas. Yig'indi $2$ bo'lishi uchun ikkalasi ham $1$ ga teng bo'lishi shart: $\sin x==1$ va $\cos 4x==1$."),
  H("Tenglamada aniqlanish sohasi"),
  P(r"Tangens, kotangens yoki maxraj qatnashsa, topilgan ildizlardan ifoda ma'noga ega bo'lmaganlarini chiqarib tashlang."),
  W("Kvadratga ko'tarish chet ildiz qo'shadi. Trigonometriyada uni sezish qiyin, shuning uchun imkon bo'lsa, yordamchi burchakdan foydalaning."),
  P(r"$\sin x+\cos x==t$ almashtirishda $\sin 2x==t^2-1$ — yig'indi va ko'paytma birga kelsa qulay."),
], [
  EX(r"Hisoblang: $\frac{1}{\sin 10^\circ}-\frac{\sqrt{3}}{\cos 10^\circ}$", [r"Umumiy maxraj: $\frac{\cos 10^\circ-\sqrt{3}\sin 10^\circ}{\sin 10^\circ\cos 10^\circ}$.", r"Surat: $2\sin(30^\circ-10^\circ)=2\sin 20^\circ$. Maxraj: $\frac{1}{2}\sin 20^\circ$.", r"$2:\frac{1}{2}=4$."], r"$4$"),
  EX(r"Hisoblang: $\cos\frac{\pi}{7}\cos\frac{2\pi}{7}\cos\frac{4\pi}{7}$", [r"$\frac{\sin\frac{8\pi}{7}}{8\sin\frac{\pi}{7}}$.", r"$\sin\frac{8\pi}{7}=-\sin\frac{\pi}{7}$, demak $-\frac{1}{8}$."], r"$-\frac{1}{8}$"),
  TE(r"Tenglamani yeching: $\sin x+\cos 4x==2$", [r"$\sin x==1$ dan $x==\frac{\pi}{2}+2\pi n$.", r"Bu nuqtalarda $4x$ burchak $2\pi$ ga karrali, $\cos 4x==1$ — mos."], r"$\frac{\pi}{2}+2\pi n$", r"\sin x+\cos 4x==2", r"\cos 4x==1"),
  EX(r"$\sin^6\alpha+\cos^6\alpha$ ning eng kichik qiymatini toping.", [r"$\sin^6\alpha+\cos^6\alpha=1-3\sin^2\alpha\cos^2\alpha=1-\frac{3}{4}\sin^2 2\alpha$.", r"$\sin^2 2\alpha$ ning eng katta qiymati $1$: $1-\frac{3}{4}=\frac{1}{4}$."], r"$\frac{1}{4}$"),
], [
  EQ(r"\sin 18^\circ\cos 36^\circ", r"$\frac{1}{4}$", [r"$\frac{1}{2}$", r"$\frac{1}{8}$", r"$\frac{\sqrt{5}}{4}$"], r"$\sin 18^\circ=\cos 72^\circ$, $\cos 36^\circ\cos 72^\circ=\frac{\sin 144^\circ}{4\sin 36^\circ}=\frac{1}{4}$."),
  EQ(r"\cos\frac{\pi}{7}+\cos\frac{3\pi}{7}+\cos\frac{5\pi}{7}", r"$\frac{1}{2}$", [r"$0$", r"$1$", r"$-\frac{1}{2}$"], r"$\frac{\sin\frac{6\pi}{7}}{2\sin\frac{\pi}{7}}=\frac{1}{2}$, chunki $\sin\frac{6\pi}{7}=\sin\frac{\pi}{7}$."),
  EQ(r"\frac{\sqrt{3}}{\sin 20^\circ}-\frac{1}{\cos 20^\circ}", r"$4$", [r"$2$", r"$1$", r"$2\sqrt{3}$"], r"$\frac{\sqrt{3}\cos 20^\circ-\sin 20^\circ}{\sin 20^\circ\cos 20^\circ}=\frac{2\sin 40^\circ}{\frac{1}{2}\sin 40^\circ}=4$."),
  EQ(r"\sin^4 15^\circ+\cos^4 15^\circ", r"$\frac{7}{8}$", [r"$\frac{3}{4}$", r"$\frac{15}{16}$", r"$\frac{1}{2}$"], r"$1-\frac{1}{2}\sin^2 30^\circ=1-\frac{1}{8}=\frac{7}{8}$."),
  TQ(r"Tenglamani yeching: $\cos x+\cos 2x==2$", r"$2\pi n$", [r"$\pi n$", r"$\frac{\pi}{2}+2\pi n$", "Ildizi yo'q"], r"Ikkala qo'shiluvchi ham $1$ ga teng bo'lishi kerak: $\cos x==1$ dan $x==2\pi n$, bunda $\cos 2x==1$.", r"\cos x+\cos 2x==2", r"\cos 2x==1"),
  TQ(r"Tenglamani yeching: $\frac{\cos x}{1-\sin x}==0$", r"$-\frac{\pi}{2}+2\pi n$", [r"$\frac{\pi}{2}+\pi n$", r"$\frac{\pi}{2}+2\pi n$", r"$\pi n$"], r"$\cos x==0$ bo'lgan nuqtalardan $\sin x$ ning $1$ ga teng bo'lganlari chiqariladi.", r"\frac{\cos x}{1-\sin x}==0", r"\cos x==0"),
  Q(r"$6\sin x-8\cos x+3$ ning eng katta qiymatini toping.", r"$13$", [r"$5$", r"$10$", r"$17$"], r"$\sqrt{6^2+8^2}=10$, $10+3=13$.", lambda: F(round(vrange(r"6\sin x-8\cos x+3")[1], 3)).limit_denominator(100)),
  CQ(r"$\sin\alpha+\cos\alpha==0{,}5$ bo'lsa, $\sin^3\alpha+\cos^3\alpha$ ni toping.", r"$\frac{11}{16}$", [r"$\frac{5}{16}$", r"$\frac{1}{8}$", r"$\frac{7}{16}$"], r"$\sin\alpha\cos\alpha==-\frac{3}{8}$. $(\sin\alpha+\cos\alpha)(1-\sin\alpha\cos\alpha)==\frac{1}{2}\cdot\frac{11}{8}$.", {'α': math.pi/4 + math.acos(.5/math.sqrt(2))}, r"\sin^3\alpha+\cos^3\alpha"),
  EQ(r"\tg 20^\circ+\tg 40^\circ+\sqrt{3}\tg 20^\circ\tg 40^\circ", r"$\sqrt{3}$", [r"$1$", r"$3$", r"$\frac{\sqrt{3}}{3}$"], r"$\tg 60^\circ=\frac{\tg 20^\circ+\tg 40^\circ}{1-\tg 20^\circ\tg 40^\circ}$, bundan $\tg 20^\circ+\tg 40^\circ=\sqrt{3}(1-\tg 20^\circ\tg 40^\circ)$."),
  Q(r"$\sin x==\frac{x}{100}$ tenglamaning $[0;2\pi]$ kesmada nechta ildizi bor?", r"$2$", [r"$1$", r"$3$", r"$0$"], r"$0$ — ildiz. $(0;\pi)$ da to'g'ri chiziq sinusoidani $\pi$ ga yaqin joyda yana bir marta kesadi. $(\pi;2\pi)$ da sinus manfiy, to'g'ri chiziq musbat.", lambda: F(len(inr(r"\sin x==\frac{x}{100}", "0", r"2\pi")))),
])

TOPICS = [T89, T90, T91, T92, T93, T94]
