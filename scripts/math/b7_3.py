# 7-bo'lim, 104–107-mavzular: eng katta/eng kichik qiymat, boshlang'ich funksiya, integral, yuza. Yordamchilar — calc.py.
import math
from calc import *

T104 = topic(104, "Funksiyaning eng katta va eng kichik qiymati", [
  H("Kesmada"),
  P(r"$[a;b]$ kesmada uzluksiz funksiya eng katta va eng kichik qiymatiga yo **kesma uchlarida**, yo **statsionar nuqtalarda** erishadi."),
  L([r"$f'(x)==0$ ni yechamiz va faqat $[a;b]$ ga tushgan ildizlarni olamiz.", r"$f(a)$, $f(b)$ va shu nuqtalardagi qiymatlarni hisoblaymiz.", "Ulardan eng kattasi va eng kichigini tanlaymiz."]),
  G([r"x^3-3x"], (-3, 3), (-3, 3), [(-1, 2), (1, -2), (2, 2), (0, 0)]),
  P(r"Rasmdagi $x^3-3x$ uchun $[0;2]$ kesmada: $0$ da $0$, $1$ da $-2$, $2$ da $2$. Eng kattasi $2$, eng kichigi $-2$."),
  H("Matnli masalalar"),
  P(r"Izlanayotgan kattalikni bitta o'zgaruvchi orqali yozamiz, hosilasini nolga tenglaymiz. Tayyor natijalar:"),
  L(["Yig'indisi berilgan ikki musbat sonning ko'paytmasi sonlar **teng** bo'lganda eng katta.",
     "Ko'paytmasi berilgan ikki musbat sonning yig'indisi sonlar **teng** bo'lganda eng kichik.",
     "Perimetri berilgan to'g'ri to'rtburchaklar ichida yuzi eng kattasi — **kvadrat**."]),
  W("Kesmaga kirmagan statsionar nuqtadagi qiymatni solishtirmang. Va ekstremum qiymatni topib to'xtamang — uchlarni ham hisoblang."),
], [
  EX(r"$f(x)=x^2-4x+1$ ning $[0;5]$ kesmadagi eng katta va eng kichik qiymatini toping.", [r"$f'(x)=2x-4$, $2x-4==0$, $x==2$ — kesmada.", r"$f(0)=1$, $f(2)=-3$, $f(5)=6$."], r"$6$ va $-3$", X(2)),
  EX(r"$f(x)=x^3-12x$ ning $[0;3]$ kesmadagi eng katta qiymatini toping.", [r"$f'(x)=3x^2-12$; $3x^2-12==0$ ning kesmadagi ildizi $2$.", r"$f(0)=0$, $f(2)=-16$, $f(3)=-9$."], r"$0$", X(2)),
  EX(r"$12$ sonini ko'paytmasi eng katta bo'ladigan ikki qo'shiluvchiga ajrating.", [r"Birinchisi $x$, ikkinchisi $12-x$. $f(x)=x(12-x)$.", r"$f'(x)=12-2x$, $12-2x==0$, $x==6$."], r"$6$ va $6$", X(6)),
  EX(r"$f(x)=x+\frac{16}{x}$ ning musbat $x$ lardagi eng kichik qiymatini toping.", [r"$f'(x)=1-\frac{16}{x^2}$, musbat ildizi $4$.", r"$f(4)=4+4=8$."], r"$8$"),
], [
  Q(r"$f(x)=x^2-6x+2$ ning $[1;4]$ kesmadagi eng kichik qiymatini toping.", r"$-7$", [r"$-3$", r"$-6$", r"$2$"], r"$f'(x)=2x-6$, $x==3$ kesmada. $f(1)=-3$, $f(3)=-7$, $f(4)=-6$.", lambda: seg("x^2-6x+2", "1", "4", min), X(3)),
  Q(r"$f(x)=x^3-3x^2$ ning $[1;4]$ kesmadagi eng katta qiymatini toping.", r"$16$", [r"$0$", r"$-2$", r"$4$"], r"$f'(x)=3x(x-2)$. $f(1)=-2$, $f(2)=-4$, $f(4)=64-48=16$.", lambda: seg("x^3-3x^2", "1", "4", max)),
  Q(r"$f(x)=x^4-2x^2+3$ ning $[-2;1]$ kesmadagi eng katta va eng kichik qiymatlari yig'indisini toping.", r"$13$", [r"$5$", r"$14$", r"$11$"], r"$f(-2)=11$, $f(-1)=2$, $f(0)=3$, $f(1)=2$: $11+2=13$.", lambda: seg("x^4-2x^2+3", "-2", "1", max) + seg("x^4-2x^2+3", "-2", "1", min)),
  Q(r"$f(x)=5-2x$ ning $[-1;3]$ kesmadagi eng katta qiymatini toping.", r"$7$", [r"$-1$", r"$5$", r"$3$"], r"$f'(x)=-2$ — funksiya kamayadi, eng kattasi chap uchda: $f(-1)=7$.", lambda: seg("5-2x", "-1", "3", max)),
  Q(r"$f(x)=x+\frac{9}{x}$ ning $[1;9]$ kesmadagi eng kichik qiymatini toping.", r"$6$", [r"$10$", r"$3$", r"$9$"], r"$f'(x)=1-\frac{9}{x^2}$, musbat ildizi $3$. $f(1)=10$, $f(3)=6$, $f(9)=10$.", lambda: seg(r"x+\frac{9}{x}", "1", "9", min)),
  Q(r"$f(x)=2\cos x+x$ ning $\left[0;\frac{\pi}{2}\right]$ kesmadagi eng katta qiymatini toping.", r"$\sqrt{3}+\frac{\pi}{6}$", [r"$2$", r"$\frac{\pi}{2}$", r"$1+\frac{\pi}{3}$"], r"$f'(x)=1-2\sin x$, kesmadagi ildizi $\frac{\pi}{6}$. $f\left(\frac{\pi}{6}\right)=\sqrt{3}+\frac{\pi}{6}$, $f(0)=2$, $f\left(\frac{\pi}{2}\right)=\frac{\pi}{2}$.", lambda: seg(r"2\cos x+x", "0", r"\frac{\pi}{2}", max)),
  Q(r"Yig'indisi $20$ bo'lgan ikki musbat son ko'paytmasining eng katta qiymatini toping.", r"$100$", [r"$96$", r"$75$", r"$400$"], r"$f(x)=x(20-x)$, $f'(x)=20-2x$, $x==10$: $f(10)=100$.", lambda: max(x*(20-x) for x in GRID if 0 < x < 20), X(10)),
  Q(r"Perimetri $36$ sm bo'lgan to'g'ri to'rtburchak yuzining eng katta qiymatini toping (sm$^2$).", r"$81$", [r"$72$", r"$80$", r"$324$"], r"Tomonlari $x$ va $18-x$: $f(x)=x(18-x)$, $x==9$ da eng katta, $f(9)=81$.", lambda: max(x*(18-x) for x in GRID if 0 < x < 18), X(9)),
  Q(r"Tomoni $12$ sm bo'lgan kvadrat tunukaning burchaklaridan bir xil kvadratlar qirqib, ochiq quti yasaldi. Quti hajmi eng katta bo'lishi uchun qirqilgan kvadrat tomoni necha sm bo'lishi kerak?", r"$2$", [r"$3$", r"$4$", r"$1$"], r"$f(x)=x(12-2x)^2$, $f'(x)=(12-2x)(12-6x)$. $6$ da hajm nol, ikkinchi ildizi $2$.", lambda: max((x for x in GRID if 0 < x < 6), key=lambda x: x*(12-2*x)**2)),
  Q(r"$f(x)=x^2+ax+5$ ning eng kichik qiymatiga $3$ nuqtada erishiladi. Shu qiymatni toping.", r"$-4$", [r"$5$", r"$-6$", r"$3$"], r"$f'(x)=2x+a$, $f'(3)=6+a$, $6+a==0$, $a==-6$. $9-18+5=-4$.", lambda: only(value(f"x^2+({a})x+5", {'x': F(3)}) for a in range(-20, 20) if dv(f"x^2+({a})x+5", 3) == 0), {'a': -6}),
])

T105 = topic(105, "Boshlang'ich funksiya", [
  H("Ta'rif"),
  P(r"$F'(x)==f(x)$ bo'lsa, $F(x)$ — $f(x)$ ning **boshlang'ich funksiyasi**. Bu — differensiallashga teskari amal."),
  P(r"Boshlang'ich funksiya bitta emas: $x^2$, $x^2+1$, $x^2-7$ ning hosilasi bir xil, $2x$. Shuning uchun $F(x)+C$ yozamiz, $C$ — ixtiyoriy son."),
  H("Jadval"),
  TB(["Funksiya", "Boshlang'ich funksiyasi"], [
    [r"$k$", r"$kx+C$"], [r"$x^n$, $n\ne -1$", r"$\frac{x^{n+1}}{n+1}+C$"], [r"$\frac{1}{x}$", r"$\ln|x|+C$"],
    [r"$e^x$", r"$e^x+C$"], [r"$a^x$", r"$\frac{a^x}{\ln a}+C$"], [r"$\sin x$", r"$-\cos x+C$"], [r"$\cos x$", r"$\sin x+C$"],
    [r"$\frac{1}{\cos^2 x}$", r"$\tg x+C$"], [r"$\frac{1}{\sin^2 x}$", r"$-\ctg x+C$"],
  ]),
  H("Qoidalar"),
  L(["Yig'indi hadma-had integrallanadi, sonli ko'paytuvchi oldinga chiqadi.", r"Ichida $kx+b$ bo'lsa, natija $k$ ga **bo'linadi**: $\cos 3x$ uchun $\frac{1}{3}\sin 3x+C$."]),
  H("Berilgan nuqtadan o'tuvchi boshlang'ich funksiya"),
  P(r"Avval $F(x)+C$ ni topamiz, keyin nuqta koordinatalarini qo'yib, $C$ ni aniqlaymiz."),
  W(r"Sinus va kosinusda ishorani adashtirmang: $(-\cos x)'=\sin x$, shuning uchun $\sin x$ ning boshlang'ich funksiyasi **minus** kosinus."),
], [
  EX(r"$f(x)=6x^2-4x+3$ ning boshlang'ich funksiyalarini toping.", [r"Hadma-had: $\frac{6x^3}{3}-\frac{4x^2}{2}+3x$.", r"Tekshiramiz: $(2x^3-2x^2+3x)'=6x^2-4x+3$."], r"$2x^3-2x^2+3x+C$"),
  EX(r"$f(x)=2x$ ning $(3;5)$ nuqtadan o'tuvchi boshlang'ich funksiyasini toping.", [r"$F(x)$ ning ko'rinishi $x^2+C$.", r"$9+C==5$, $C==-4$."], r"$x^2-4$", {'C': -4}),
  EX(r"$f(x)=(2x+1)^3$ ning boshlang'ich funksiyalarini toping.", [r"Daraja bittaga oshadi, $4$ ga va ichki koeffitsiyent $2$ ga bo'lamiz: $\frac{(2x+1)^4}{4\cdot 2}$.", r"Tekshiramiz: $\left(\frac{(2x+1)^4}{8}\right)'=(2x+1)^3$."], r"$\frac{(2x+1)^4}{8}+C$"),
  EX(r"$f(x)=e^{2x}+\frac{3}{x}$ ning boshlang'ich funksiyalarini toping.", [r"$\left(\frac{e^{2x}}{2}\right)'=e^{2x}$, $(3\ln|x|)'=\frac{3}{x}$."], r"$\frac{e^{2x}}{2}+3\ln|x|+C$"),
], [
  AQ("4x^3", r"$x^4+C$", [r"$12x^2+C$", r"$4x^4+C$", r"$\frac{x^4}{4}+C$"], r"$\frac{4x^4}{4}=x^4$; $(x^4)'=4x^3$."),
  AQ("3x^2-2x+5", r"$x^3-x^2+5x+C$", [r"$6x-2+C$", r"$x^3-2x^2+5x+C$", r"$3x^3-2x^2+5x+C$"], r"$(x^3-x^2+5x)'=3x^2-2x+5$."),
  AQ(r"\sin x+2\cos x", r"$2\sin x-\cos x+C$", [r"$\cos x-2\sin x+C$", r"$2\sin x+\cos x+C$", r"$-2\sin x-\cos x+C$"], r"$(-\cos x)'=\sin x$, $(2\sin x)'=2\cos x$."),
  AQ(r"\cos 5x", r"$\frac{1}{5}\sin 5x+C$", [r"$5\sin 5x+C$", r"$-\frac{1}{5}\sin 5x+C$", r"$\sin 5x+C$"], r"Ichki koeffitsiyent $5$ ga bo'lamiz: $\left(\frac{1}{5}\sin 5x\right)'=\cos 5x$."),
  AQ(r"\frac{1}{x^2}", r"$-\frac{1}{x}+C$", [r"$\frac{1}{x}+C$", r"$-\frac{2}{x^3}+C$", r"$\ln x^2+C$"], r"$\frac{1}{x^2}=x^{-2}$; $\left(-\frac{1}{x}\right)'=\frac{1}{x^2}$."),
  AQ(r"\sqrt{x}", r"$\frac{2}{3}x\sqrt{x}+C$", [r"$\frac{3}{2}x\sqrt{x}+C$", r"$\frac{1}{2\sqrt{x}}+C$", r"$\frac{2}{3}\sqrt{x}+C$"], r"$\sqrt{x}=x^{\frac{1}{2}}$, ko'rsatkich $\frac{3}{2}$ bo'ladi va unga bo'lamiz: $\left(\frac{2}{3}x\sqrt{x}\right)'=\sqrt{x}$."),
  AQ("e^{3x}", r"$\frac{e^{3x}}{3}+C$", [r"$3e^{3x}+C$", r"$e^{3x}+C$", r"$\frac{e^{3x+1}}{3x+1}+C$"], r"$\left(\frac{e^{3x}}{3}\right)'=e^{3x}$."),
  Q(r"$f(x)=3x^2+1$ ning $(1;6)$ nuqtadan o'tuvchi boshlang'ich funksiyasini toping.", r"$x^3+x+4$", [r"$x^3+x+6$", r"$x^3+x-4$", r"$6x$"], r"Boshlang'ich funksiyasi $x^3+x+C$: $1+1+C==6$, $C==4$.", lambda: E(only(o for o in ("x^3+x+4", "x^3+x+6", "x^3+x-4", "6x") if value(o, {'x': F(1)}) == 6 and agree(E(f"({o})'"), E("3x^2+1")))), {'C': 4}),
  Q(r"$F(x)$ — $f(x)=4x-1$ ning boshlang'ich funksiyasi va $F(0)==3$. $F(2)$ ni toping.", r"$9$", [r"$6$", r"$7$", r"$10$"], r"Ko'rinishi $2x^2-x+C$, $C==3$, demak $F(x)=2x^2-x+3$. $F(2)=8-2+3=9$.", lambda: norm(3 + quadr(f_("4x-1"), 0, 2)), {'C': 3}),
  AQ(r"\frac{4}{2x-1}", r"$2\ln|2x-1|+C$", [r"$4\ln|2x-1|+C$", r"$\ln|2x-1|+C$", r"$-\frac{4}{(2x-1)^2}+C$"], r"$(\ln|2x-1|)'=\frac{2}{2x-1}$, demak $2$ ga ko'paytiramiz."),
])

T106 = topic(106, "Integral", [
  H("Aniqmas integral"),
  P("Funksiyaning barcha boshlang'ich funksiyalari to'plami — **aniqmas integral**:"),
  FM(r"\int x^n\,dx=\frac{x^{n+1}}{n+1}+C, \qquad \int\frac{1}{x}\,dx=\ln|x|+C"),
  H("Aniq integral"),
  P(r"$F(x)$ — $f(x)$ ning boshlang'ich funksiyasi bo'lsa (**Nyuton–Leybnis formulasi**):"),
  FM(r"\int_a^b f(x)\,dx==F(b)-F(a)"),
  P(r"Masalan, $\int_1^3 2x\,dx=\left.x^2\right|_1^3=9-1=8$. Aniq integral — **son**, unda $C$ yozilmaydi."),
  H("Xossalari"),
  L([r"Chegaralar almashsa, ishora o'zgaradi: $\int_b^a f(x)\,dx=-\int_a^b f(x)\,dx$.", r"Oraliqni bo'lish mumkin: $\int_a^b f(x)\,dx=\int_a^c f(x)\,dx+\int_c^b f(x)\,dx$.",
     r"Simmetrik kesmada toq funksiyaning integrali nol: $\int_{-2}^{2}x^3\,dx=0$; juft funksiyaniki yarmining ikkilangani: $\int_{-2}^{2}x^2\,dx=2\int_0^2 x^2\,dx$."]),
  H("Modulli integral"),
  P(r"Modul ishorasi almashadigan nuqtada kesmani bo'lamiz: $\int_{-1}^{2}|x|\,dx=\int_{-1}^{0}(-x)\,dx+\int_0^2 x\,dx=\frac{1}{2}+2=2{,}5$."),
  W(r"$F(b)-F(a)$ da pastki chegaradagi qiymat **nol bo'lmasligi** mumkin: $\int_0^1 e^x\,dx=e-1$, $e$ emas."),
], [
  EX(r"Hisoblang: $\int_0^2(3x^2-2x)\,dx$", [r"$\left.(x^3-x^2)\right|_0^2=8-4-0=4$."], r"$4$"),
  EX(r"Hisoblang: $\int_0^{\pi}\sin x\,dx$", [r"$\left.(-\cos x)\right|_0^{\pi}=-\cos\pi+\cos 0=1+1=2$."], r"$2$"),
  EX(r"Hisoblang: $\int_1^4\frac{1}{\sqrt{x}}\,dx$", [r"$\frac{1}{2\sqrt{x}}$ — $\sqrt{x}$ ning hosilasi, demak boshlang'ich funksiya $2\sqrt{x}$.", r"$\left.2\sqrt{x}\right|_1^4=4-2=2$."], r"$2$"),
  EX(r"$\int_0^a 2x\,dx==9$ tenglikdan musbat $a$ ni toping.", [r"$\int_0^a 2x\,dx=a^2$.", r"$a^2==9$, $a==3$."], r"$3$", {'a': 3}),
], [
  EQ7(r"\int_1^2 4x^3\,dx", r"$15$", [r"$16$", r"$36$", r"$12$"], r"$\left.x^4\right|_1^2=16-1=15$."),
  EQ7(r"\int_0^3(x^2+1)\,dx", r"$12$", [r"$9$", r"$10$", r"$30$"], r"$\left.\left(\frac{x^3}{3}+x\right)\right|_0^3=9+3=12$."),
  EQ7(r"\int_0^{\frac{\pi}{2}}\cos x\,dx", r"$1$", [r"$0$", r"$-1$", r"$\frac{\pi}{2}$"], r"$\left.\sin x\right|_0^{\frac{\pi}{2}}=1-0=1$."),
  EQ7(r"\int_1^{e^2}\frac{1}{x}\,dx", r"$2$", [r"$1$", r"$e^2-1$", r"$e$"], r"$\left.\ln x\right|_1^{e^2}=2-0=2$."),
  EQ7(r"\int_{-3}^{3}(x^3+x)\,dx", r"$0$", [r"$9$", r"$45$", r"$18$"], r"Toq funksiya, kesma nolga nisbatan simmetrik."),
  AQ(r"(6x^2+\frac{2}{x})", r"$2x^3+2\ln|x|+C$", [r"$12x-\frac{2}{x^2}+C$", r"$6x^3+2\ln|x|+C$", r"$2x^3+\ln|x|+C$"], r"$\int 6x^2\,dx=2x^3+C$, $\int\frac{2}{x}\,dx=2\ln|x|+C$.", 'Integralni toping: ', None),
  EQ7(r"\int_0^4|x-1|\,dx", r"$5$", [r"$4$", r"$4{,}5$", r"$3$"], r"$\int_0^1(1-x)\,dx+\int_1^4(x-1)\,dx=\frac{1}{2}+\frac{9}{2}=5$."),
  EQ7(r"\int_0^1(2x+1)^2\,dx", r"$\frac{13}{3}$", [r"$\frac{26}{3}$", r"$9$", r"$\frac{27}{6}$"], r"$\left.\frac{(2x+1)^3}{6}\right|_0^1=\frac{27-1}{6}=\frac{13}{3}$."),
  Q(r"$\int_1^a(2x-1)\,dx==6$ bo'lsa, musbat $a$ ni toping.", r"$3$", [r"$2$", r"$4$", r"$6$"], r"$\int_1^a(2x-1)\,dx=a^2-a$, $a^2-a==6$, $a==3$.", lambda: only(a for a in GRID if a > 0 and abs(quadr(f_("2x-1"), 1, a) - 6) < 1e-9), {'a': 3}),
  Q(r"$f(x)$ uchun $\int_0^5 f(x)\,dx==12$ va $\int_0^2 f(x)\,dx==5$. $\int_2^5 f(x)\,dx$ ni toping.", r"$7$", [r"$17$", r"$-7$", r"$60$"], r"$12-5=7$ — oraliqni bo'lish xossasi.", lambda: F(12) - 5),
])

T107 = topic(107, "Yuzalarni integrallar yordamida hisoblash", [
  H("Egri chiziqli trapetsiya"),
  P(r"$[a;b]$ da $f(x)\ge 0$ bo'lsa, grafik, $Ox$ o'qi va $x==a$, $x==b$ chiziqlar bilan chegaralangan shakl yuzi:"),
  FM(r"S==\int_a^b f(x)\,dx"),
  G([r"4-x^2"], (-3, 3), (-1, 5), [(-2, 0), (2, 0), (0, 4)], fill=(-2, 2)),
  P(r"Rasmdagi yuza: $\int_{-2}^{2}(4-x^2)\,dx=\frac{32}{3}$."),
  H("Ikki chiziq orasidagi yuza"),
  P(r"$[a;b]$ da $f(x)$ grafigi $g(x)$ nikidan **yuqorida** bo'lsa:"),
  FM(r"S==\int_a^b(f(x)-g(x))\,dx"),
  G([r"x+2", r"x^2"], (-2, 3), (-1, 5), [(-1, 1), (2, 4)], fill=(-1, 2)),
  P(r"Chegaralar — kesishish nuqtalari: $x^2==x+2$ dan $-1$ va $2$. Yuza: $\int_{-1}^{2}(x+2-x^2)\,dx=4{,}5$."),
  H("Tez formula"),
  P(r"Parabola $ax^2+bx+c$ va $Ox$ (yoki to'g'ri chiziq) orasidagi yuza $\frac{|a|(x_2-x_1)^3}{6}$ ga teng, bu yerda $x_1$, $x_2$ — kesishish abssissalari."),
  W(r"Shakl $Ox$ dan pastda bo'lsa, integral **manfiy** chiqadi, yuza esa uning moduli. Grafik $Ox$ ni kesib o'tsa, bo'laklarni alohida hisoblab, modullarini qo'shing."),
], [
  EX(r"$x^2$ parabola, $Ox$ o'qi va $x==3$ to'g'ri chiziq bilan chegaralangan shakl yuzini toping.", [r"Chegaralar $0$ va $3$.", r"$\int_0^3 x^2\,dx=9$."], r"$9$", {'x': 3}),
  EX(r"$x^2-4x$ parabola va $Ox$ bilan chegaralangan shakl yuzini toping.", [r"$x^2-4x==0$: $x==0$ va $x==4$. Shakl $Ox$ dan pastda.", r"$\int_0^4(x^2-4x)\,dx=-\frac{32}{3}$, yuza — moduli."], r"$\frac{32}{3}$", X(0, 4)),
  EX(r"$2x$ to'g'ri chiziq va $x^2$ parabola orasidagi yuzani toping.", [r"$x^2==2x$: $x==0$ va $x==2$.", r"$[0;2]$ da to'g'ri chiziq yuqorida: $\int_0^2(2x-x^2)\,dx=4-\frac{8}{3}=\frac{4}{3}$."], r"$\frac{4}{3}$", X(0, 2)),
  EX(r"$\sin x$ grafigi va $Ox$ ning $[0;2\pi]$ kesmasi orasidagi yuzani toping.", [r"$[0;\pi]$ da: $\int_0^{\pi}\sin x\,dx=2$.", r"$[\pi;2\pi]$ da: $\int_{\pi}^{2\pi}\sin x\,dx=-2$, moduli $2$.", r"$2+2=4$."], r"$4$"),
], [
  Q(r"$3x^2$ parabola, $Ox$ o'qi, $x==1$ va $x==2$ chiziqlar bilan chegaralangan shakl yuzini toping.", r"$7$", [r"$8$", r"$9$", r"$6$"], r"$\int_1^2 3x^2\,dx=\left.x^3\right|_1^2=8-1=7$.", lambda: area("3x^2", "0", "1", "2"), X(1, 2)),
  Q(r"$9-x^2$ parabola va $Ox$ bilan chegaralangan shakl yuzini toping.", r"$36$", [r"$18$", r"$27$", r"$54$"], r"$\int_{-3}^{3}(9-x^2)\,dx=2\int_0^3(9-x^2)\,dx=2(27-9)=36$.", lambda: area("9-x^2", "0", "-3", "3")),
  Q(r"$x^2$ va $4$ chiziqlari bilan chegaralangan shakl yuzini toping.", r"$\frac{32}{3}$", [r"$\frac{16}{3}$", r"$8$", r"$16$"], r"Kesishish: $-2$ va $2$. $\int_{-2}^{2}(4-x^2)\,dx=16-\frac{16}{3}=\frac{32}{3}$.", lambda: area("4", "x^2", "-2", "2")),
  Q(r"$x$ va $x^2$ grafiklari orasidagi yuzani toping.", r"$\frac{1}{6}$", [r"$\frac{1}{3}$", r"$\frac{1}{2}$", r"$\frac{5}{6}$"], r"Kesishish: $0$ va $1$. $\int_0^1(x-x^2)\,dx=\frac{1}{2}-\frac{1}{3}=\frac{1}{6}$.", lambda: area("x", "x^2", "0", "1")),
  Q(r"$\cos x$ grafigi va $Ox$ ning $\left[-\frac{\pi}{2};\frac{\pi}{2}\right]$ kesmasi orasidagi yuzani toping.", r"$2$", [r"$1$", r"$\pi$", r"$4$"], r"$\left.\sin x\right|_{-\frac{\pi}{2}}^{\frac{\pi}{2}}=1-(-1)=2$.", lambda: area(r"\cos x", "0", r"-\frac{\pi}{2}", r"\frac{\pi}{2}")),
  Q(r"$x^3$ grafigi va $Ox$ ning $[-1;2]$ kesmasi orasidagi yuzani toping.", r"$\frac{17}{4}$", [r"$\frac{15}{4}$", r"$4$", r"$\frac{9}{4}$"], r"$[-1;0]$ da moduli $\frac{1}{4}$, $[0;2]$ da $\int_0^2 x^3\,dx=4$: $4+\frac{1}{4}=\frac{17}{4}$.", lambda: area("x^3", "0", "-1", "2")),
  Q(r"$\frac{1}{x}$ giperbola, $Ox$ o'qi, $x==1$ va $x==e^3$ chiziqlar bilan chegaralangan shakl yuzini toping.", r"$3$", [r"$1$", r"$e^3-1$", r"$\ln 3$"], r"$\int_1^{e^3}\frac{1}{x}\,dx=3$.", lambda: norm(quadr(f_(r"\frac{1}{x}"), 1, math.e**3)), X(1, math.e**3)),
  Q(r"$\sqrt{x}$ grafigi, $Ox$ o'qi va $x==9$ to'g'ri chiziq bilan chegaralangan shakl yuzini toping.", r"$18$", [r"$27$", r"$9$", r"$12$"], r"$\int_0^9\sqrt{x}\,dx=\left.\frac{2}{3}x\sqrt{x}\right|_0^9=18$.", lambda: area(r"\sqrt{x}", "0", "0", "9"), X(9)),
  Q(r"$x^2-2x$ va $x$ grafiklari orasidagi yuzani toping.", r"$4{,}5$", [r"$9$", r"$\frac{4}{3}$", r"$3$"], r"$x^2-2x==x$: $x==0$ va $x==3$. $\int_0^3(3x-x^2)\,dx=13{,}5-9=4{,}5$.", lambda: area("x", "x^2-2x", "0", "3"), X(0, 3)),
  Q(r"$2x$ to'g'ri chiziq, $Ox$ o'qi va $x==a$ ($a>0$) chiziq hosil qilgan shakl yuzi $16$ ga teng. $a$ ni toping.", r"$4$", [r"$8$", r"$2$", r"$16$"], r"$\int_0^a 2x\,dx=a^2$, $a^2==16$, $a==4$.", lambda: only(a for a in GRID if a > 0 and abs(quadr(f_("2x"), 0, a) - 16) < 1e-9), {'a': 4, 'x': 4}),
])

TOPICS = [T104, T105, T106, T107]
