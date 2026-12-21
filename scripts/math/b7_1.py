# 7-bo'lim, 95–100-mavzular: hosila. Yordamchilar — calc.py, yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from calc import *

T95 = topic(95, "Hosila. Darajali funksiyaning hosilasi", [
  H("Hosila nima"),
  P(r"Hosila — funksiyaning **o'zgarish tezligi**. Argument $x$ dan $x+h$ ga o'zgarsa, funksiya $f(x+h)-f(x)$ ga o'zgaradi. $\frac{f(x+h)-f(x)}{h}$ nisbat $h$ nolga yaqinlashganda qaysi songa intilsa, o'sha son $f'(x)$."),
  P(r"Masalan, $x^2$ uchun: $\frac{(x+h)^2-x^2}{h}=2x+h$. $h$ nolga intilsa, $2x$ qoladi, demak $(x^2)'=2x$."),
  H("Darajali funksiya"),
  FM(r"(x^n)'=nx^{n-1}"),
  P("Ko'rsatkich oldinga ko'paytuvchi bo'lib tushadi, o'zi esa bittaga kamayadi. Formula manfiy va kasr ko'rsatkichda ham ishlaydi."),
  H("Ko'p uchraydigan hollar"),
  TB(["Funksiya", "Hosilasi"], [
    [r"$C$ (o'zgarmas son)", r"$(C)'=0$"], [r"$x$", r"$(x)'=1$"], [r"$kx+b$", r"$(kx+b)'=k$"],
    [r"$\sqrt{x}$", r"$(\sqrt{x})'=\frac{1}{2\sqrt{x}}$"], [r"$\frac{1}{x}$", r"$\left(\frac{1}{x}\right)'=-\frac{1}{x^2}$"],
  ]),
  P(r"Ildiz va kasrni avval daraja ko'rinishida yozing: $\sqrt[3]{x}=x^{\frac{1}{3}}$, $\frac{1}{x^4}=x^{-4}$."),
  W(r"Manfiy ko'rsatkichdan $1$ ni ayirganda ko'rsatkich **uzoqlashadi**: $(x^{-2})'=-2x^{-3}$, $x^{-1}$ emas."),
], [
  EX(r"$f(x)=x^7$ bo'lsa, $f'(x)$ ni toping.", [r"Ko'rsatkichni oldinga tushiramiz: $f'(x)=7x^6$."], r"$7x^6$"),
  EX(r"$f(x)=\frac{1}{x^3}$ bo'lsa, $f'(x)$ ni toping.", [r"$\frac{1}{x^3}=x^{-3}$.", r"$f'(x)=-3x^{-4}=-\frac{3}{x^4}$."], r"$-\frac{3}{x^4}$"),
  EX(r"$f(x)=x\sqrt{x}$ bo'lsa, $f'(4)$ ni toping.", [r"$x\sqrt{x}=x^{\frac{3}{2}}$.", r"$f'(x)=\frac{3}{2}\sqrt{x}$.", r"$f'(4)=\frac{3}{2}\cdot 2=3$."], r"$3$"),
  EX(r"$f(x)=x^3$ funksiya uchun $f'(x)==12$ tenglamani yeching.", [r"$f'(x)=3x^2$.", r"$3x^2==12$, $x^2==4$.", r"$x==-2$ yoki $x==2$."], r"$-2$ va $2$", X(-2, 2)),
], [
  DV("x^9", r"$9x^8$", [r"$9x^9$", r"$8x^9$", r"$x^8$"], r"$(x^9)'=9x^8$."),
  DV(r"\sqrt[4]{x^3}", r"$\frac{3}{4\sqrt[4]{x}}$", [r"$\frac{4}{3}\sqrt[3]{x}$", r"$\frac{3}{4}\sqrt[4]{x}$", r"$\frac{3}{4\sqrt[4]{x^3}}$"], r"$\sqrt[4]{x^3}=x^{\frac{3}{4}}$, hosilasi $\frac{3}{4}x^{-\frac{1}{4}}$."),
  DV(r"\frac{1}{x^5}", r"$-\frac{5}{x^6}$", [r"$\frac{5}{x^6}$", r"$-\frac{5}{x^4}$", r"$\frac{1}{5x^4}$"], r"$(x^{-5})'=-5x^{-6}$."),
  DA("x^4", "2", r"$32$", [r"$16$", r"$8$", r"$64$"], r"$f'(x)=4x^3$, $f'(2)=4\cdot 8=32$."),
  DA(r"\sqrt{x}", "9", r"$\frac{1}{6}$", [r"$\frac{1}{3}$", r"$\frac{1}{9}$", r"$\frac{1}{18}$"], r"$f'(x)=\frac{1}{2\sqrt{x}}$, $f'(9)=\frac{1}{2\cdot 3}=\frac{1}{6}$."),
  DA("7", "3", r"$0$", [r"$7$", r"$1$", r"$3$"], r"O'zgarmas sonning hosilasi nol: $f'(x)=0$."),
  DA(r"x^2\cdot x^3", "-1", r"$5$", [r"$-5$", r"$6$", r"$-6$"], r"$x^2\cdot x^3=x^5$, $f'(x)=5x^4$, $f'(-1)=5$."),
  DV(r"\frac{x^8}{x^2}", r"$6x^5$", [r"$4x^7$", r"$8x^7$", r"$6x^7$"], r"$\frac{x^8}{x^2}=x^6$, hosilasi $6x^5$."),
  Q(r"$f(x)=x^3$ bo'lsa, $f'(x)==27$ tenglamaning musbat ildizini toping.", r"$3$", [r"$9$", r"$\sqrt{3}$", r"$1$"], r"$3x^2==27$, $x^2==9$, musbat ildizi $3$.", lambda: only(x for x in GRID if x > 0 and dv("x^3", x) == 27), X(3)),
  Q(r"$f(x)=x^n$ va $f'(1)==5$ bo'lsa, $n$ ni toping.", r"$5$", [r"$4$", r"$6$", r"$1$"], r"$f'(x)=nx^{n-1}$, $f'(1)=n$, demak $n==5$.", lambda: F(only(n for n in range(1, 20) if dv(f"x^{{{n}}}", 1) == 5)), {'n': 5}),
])

T96 = topic(96, "Differensiallash qoidalari", [
  H("Yig'indi va o'zgarmas ko'paytuvchi"),
  FM(r"(u+v)'=u'+v', \qquad (u-v)'=u'-v'"),
  FM(r"(Cu)'=Cu'"),
  P("Ko'phadning har bir hadini alohida differensiallaymiz, sonli ko'paytuvchi joyida qoladi, ozod had yo'qoladi."),
  H("Ko'paytma"),
  FM(r"(uv)'=u'v+uv'"),
  H("Bo'linma"),
  FM(r"\left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2}"),
  P(r"Chiziqli funksiyalar nisbati uchun tayyor formula: $\left(\frac{ax+b}{cx+d}\right)'=\frac{ad-bc}{(cx+d)^2}$."),
  H("Avval soddalashtiring"),
  L([r"$\frac{x^3+x}{x}$ da oldin bo'ling: $x^2+1$, hosilasi $2x$.", r"$(x-1)(x+1)$ da oldin ko'paytiring: $x^2-1$."]),
  W(r"Ko'paytmaning hosilasi hosilalar ko'paytmasi **emas**: $(x\cdot x)'=2x$, $x'\cdot x'$ esa $1$ ga teng. Bo'linmada ham suratdagi **ayirish tartibi** muhim."),
], [
  EX(r"$f(x)=2x^3-5x^2+4x-7$ bo'lsa, $f'(x)$ ni toping.", [r"Hadma-had: $(2x^3)'=6x^2$, $(5x^2)'=10x$, $(4x)'=4$, $(7)'=0$.", r"$f'(x)=6x^2-10x+4$."], r"$6x^2-10x+4$"),
  EX(r"$f(x)=(x^2+1)(x-3)$ bo'lsa, $f'(1)$ ni toping.", [r"$f'(x)=2x(x-3)+(x^2+1)\cdot 1$.", r"$f'(1)=2\cdot(-2)+2=-2$."], r"$-2$"),
  EX(r"$f(x)=\frac{x^2}{x+1}$ bo'lsa, $f'(x)$ ni toping.", [r"$f'(x)=\frac{2x(x+1)-x^2\cdot 1}{(x+1)^2}$.", r"$f'(x)=\frac{x^2+2x}{(x+1)^2}$."], r"$\frac{x^2+2x}{(x+1)^2}$"),
  EX(r"$f(x)=\frac{3x-2}{x+4}$ bo'lsa, $f'(-3)$ ni toping.", [r"$ad-bc$ ni hisoblaymiz: $3\cdot 4-(-2)\cdot 1=14$.", r"$f'(x)=\frac{14}{(x+4)^2}$, $f'(-3)=14$."], r"$14$"),
], [
  DV("3x^4-2x^2+5", r"$12x^3-4x$", [r"$12x^3-4x+5$", r"$12x^4-4x^2$", r"$7x^3-4x$"], r"$(3x^4)'=12x^3$, $(2x^2)'=4x$, $(5)'=0$."),
  DA("x^3-6x+1", "2", r"$6$", [r"$-3$", r"$12$", r"$7$"], r"$f'(x)=3x^2-6$, $f'(2)=12-6=6$."),
  DV("(2x+1)(x-3)", r"$4x-5$", [r"$2$", r"$4x-3$", r"$4x-7$"], r"$(2x+1)(x-3)=2x^2-5x-3$, hosilasi $4x-5$."),
  DV(r"\frac{x}{x-2}", r"$-\frac{2}{(x-2)^2}$", [r"$\frac{2}{(x-2)^2}$", r"$\frac{1}{(x-2)^2}$", r"$-\frac{2x}{(x-2)^2}$"], r"$\frac{1\cdot(x-2)-x\cdot 1}{(x-2)^2}=-\frac{2}{(x-2)^2}$."),
  DA(r"\frac{2x+3}{x+1}", "0", r"$-1$", [r"$1$", r"$2$", r"$-5$"], r"$f'(x)=\frac{2\cdot 1-3\cdot 1}{(x+1)^2}=-\frac{1}{(x+1)^2}$, $f'(0)=-1$."),
  DV(r"\frac{x^3-4x}{x}", r"$2x$", [r"$3x^2-4$", r"$2x-4$", r"$x^2-4$"], r"$\frac{x^3-4x}{x}=x^2-4$, hosilasi $2x$."),
  DA(r"4\sqrt{x}+\frac{8}{x}", "4", r"$\frac{1}{2}$", [r"$\frac{3}{2}$", r"$1$", r"$-\frac{1}{2}$"], r"$f'(x)=\frac{2}{\sqrt{x}}-\frac{8}{x^2}$, $f'(4)=1-\frac{1}{2}=\frac{1}{2}$."),
  Q(r"$f(x)=x^2-8x+3$ bo'lsa, $f'(x)==0$ tenglamani yeching.", r"$4$", [r"$8$", r"$-4$", r"$2$"], r"$f'(x)=2x-8$, $2x-8==0$, $x==4$.", lambda: only(x for x in GRID if dv("x^2-8x+3", x) == 0), X(4)),
  DV(r"x^2(x^3+2)", r"$5x^4+4x$", [r"$6x^3$", r"$5x^4+2$", r"$3x^4+4x$"], r"$x^2(x^3+2)=x^5+2x^2$, hosilasi $5x^4+4x$."),
  Q(r"$f(x)=ax^2+3x$ va $f'(2)==11$ bo'lsa, $a$ ni toping.", r"$2$", [r"$4$", r"$1$", r"$\frac{5}{4}$"], r"$f'(x)=2ax+3$, $f'(2)=4a+3$, $4a+3==11$, $a==2$.", lambda: only(F(a, 4) for a in range(-80, 80) if dv(f"({a}):4\\cdot x^2+3x", 2) == 11), {'a': 2}),
])

T97 = topic(97, "Ba'zi elementar funksiyalarning hosilalari", [
  H("Ko'rsatkichli va logarifmik"),
  FM(r"(e^x)'=e^x, \qquad (a^x)'=a^x\ln a"),
  FM(r"(\ln x)'=\frac{1}{x}, \qquad (\log_a x)'=\frac{1}{x\ln a}"),
  P(r"$e$ — taxminan $2{,}718$ ga teng son, $\ln x$ — uning asosidagi logarifm. $e^x$ — hosilasi o'ziga teng funksiya."),
  H("Trigonometrik"),
  FM(r"(\sin x)'=\cos x, \qquad (\cos x)'=-\sin x"),
  FM(r"(\tg x)'=\frac{1}{\cos^2 x}, \qquad (\ctg x)'=-\frac{1}{\sin^2 x}"),
  H("Teskari trigonometrik"),
  FM(r"(\arcsin x)'=\frac{1}{\sqrt{1-x^2}}, \qquad (\arccos x)'=-\frac{1}{\sqrt{1-x^2}}"),
  FM(r"(\arctg x)'=\frac{1}{1+x^2}, \qquad (\arcctg x)'=-\frac{1}{1+x^2}"),
  P("Eslab qolish: nomi «ko» bilan boshlanadiganlarning (kosinus, kotangens, arkkosinus, arkkotangens) hosilasida **minus** bor."),
  W(r"$2^x$ — ko'rsatkichli, $x^2$ — darajali funksiya: $(2^x)'=2^x\ln 2$, $(x^2)'=2x$. $(2^x)'$ ni $x\cdot 2^{x-1}$ deb yozish — xato."),
], [
  EX(r"$f(x)=3e^x-\ln x$ bo'lsa, $f'(1)$ ni toping.", [r"$f'(x)=3e^x-\frac{1}{x}$.", r"$f'(1)=3e-1$."], r"$3e-1$"),
  EX(r"$f(x)=x\sin x$ bo'lsa, $f'(x)$ ni toping.", [r"Ko'paytma qoidasi: $f'(x)=1\cdot\sin x+x\cos x$."], r"$\sin x+x\cos x$"),
  EX(r"$f(x)=5\cos x+2x$ bo'lsa, $f'\left(\frac{\pi}{2}\right)$ ni toping.", [r"$f'(x)=-5\sin x+2$.", r"$f'\left(\frac{\pi}{2}\right)=-5+2=-3$."], r"$-3$"),
  EX(r"$f(x)=\frac{\ln x}{x}$ bo'lsa, $f'(x)$ ni toping.", [r"$f'(x)=\frac{\frac{1}{x}\cdot x-\ln x}{x^2}=\frac{1-\ln x}{x^2}$."], r"$\frac{1-\ln x}{x^2}$"),
], [
  DV(r"4\sin x-3\cos x", r"$4\cos x+3\sin x$", [r"$4\cos x-3\sin x$", r"$-4\cos x+3\sin x$", r"$4\sin x+3\cos x$"], r"$(\cos x)'=-\sin x$, shuning uchun $-3\cos x$ ning hosilasi $3\sin x$."),
  DV("5^x", r"$5^x\ln 5$", [r"$x\cdot 5^{x-1}$", r"$5^x$", r"$\frac{5^x}{\ln 5}$"], r"$(a^x)'=a^x\ln a$."),
  DA("e^x+x^2", "0", r"$1$", [r"$0$", r"$2$", r"$e$"], r"$f'(x)=e^x+2x$, $f'(0)=1+0=1$."),
  DA(r"6\ln x", "3", r"$2$", [r"$6\ln 3$", r"$18$", r"$\frac{1}{2}$"], r"$f'(x)=\frac{6}{x}$, $f'(3)=2$."),
  DA(r"\tg x", r"\frac{\pi}{4}", r"$2$", [r"$1$", r"$\frac{1}{2}$", r"$\sqrt{2}$"], r"$f'(x)=\frac{1}{\cos^2 x}$, $\cos^2\frac{\pi}{4}=\frac{1}{2}$, javob $2$."),
  DV(r"xe^x", r"$(x+1)e^x$", [r"$e^x$", r"$xe^x$", r"$(x-1)e^x$"], r"$1\cdot e^x+xe^x=(x+1)e^x$."),
  DV(r"\log_2 x", r"$\frac{1}{x\ln 2}$", [r"$\frac{1}{x}$", r"$\frac{\ln 2}{x}$", r"$\frac{2}{x}$"], r"$(\log_a x)'=\frac{1}{x\ln a}$."),
  DA(r"\sin x+\cos x", r"\pi", r"$-1$", [r"$0$", r"$1$", r"$-2$"], r"$f'(x)=\cos x-\sin x$, $f'(\pi)=-1-0=-1$."),
  DA(r"2\arctg x", "1", r"$1$", [r"$2$", r"$\frac{1}{2}$", r"$\frac{\pi}{2}$"], r"$f'(x)=\frac{2}{1+x^2}$, $f'(1)=1$."),
  DV(r"\frac{\sin x}{x}", r"$\frac{x\cos x-\sin x}{x^2}$", [r"$\cos x$", r"$\frac{x\cos x+\sin x}{x^2}$", r"$\frac{\sin x-x\cos x}{x^2}$"], r"Bo'linma qoidasi: $\frac{\cos x\cdot x-\sin x\cdot 1}{x^2}$."),
])

T98 = topic(98, "Hosilaning fizik ma'nosi", [
  H("Tezlik va tezlanish"),
  P(r"Nuqta to'g'ri chiziq bo'ylab $S(t)$ qonun bilan harakatlansa:"),
  L([r"tezlik — yo'lning hosilasi: $v(t)==S'(t)$;", r"tezlanish — tezlikning hosilasi: $a(t)==v'(t)$, ya'ni $a(t)==S''(t)$."]),
  P(r"Tekis tezlanuvchan harakatda $S(t)=v_0t+\frac{at^2}{2}$ ni differensiallasak, $S'(t)=v_0+at$ va $S''(t)=a$ chiqadi."),
  H("Ikkinchi tartibli hosila"),
  P(r"$f''(x)$ — hosilaning hosilasi. Masalan, $(x^3)''=6x$."),
  H("Tipik savollar"),
  TB(["Savol", "Nima qilamiz"], [
    ["qachon to'xtaydi", r"$v(t)==0$ ni yechamiz"], ["boshlang'ich tezlik", r"$t==0$ ni qo'yamiz"],
    ["eng katta tezlik qachon", r"$a(t)==0$ ni yechamiz"], ["oniy tezlik", r"$S'(t)$ ga vaqtni qo'yamiz"],
  ]),
  P("Boshqa kattaliklarda ham shunday: zaryadning hosilasi — tok kuchi, ishning vaqt bo'yicha hosilasi — quvvat."),
  W("O'rtacha tezlik bilan oniy tezlikni adashtirmang. O'rtacha tezlik — yo'lning vaqtga **nisbati**, oniy tezlik — **hosila**."),
], [
  EX(r"$S(t)=t^3-2t^2+5$ (m). $t==3$ s dagi tezlikni toping.", [r"$S'(t)=3t^2-4t$.", r"$S'(3)=27-12=15$."], r"$15$ m/s", {'t': 3}),
  EX(r"$S(t)=2t^3-t$ (m). $t==2$ s dagi tezlanishni toping.", [r"$S'(t)=6t^2-1$, $S''(t)=12t$.", r"$S''(2)=24$."], r"$24$ m/s$^2$", {'t': 2}),
  EX(r"$S(t)=12t-t^2$ (m). Jism qachon to'xtaydi?", [r"$S'(t)=12-2t$.", r"$12-2t==0$, $t==6$."], r"$6$ s", {'t': 6}),
  EX(r"$S(t)=t^2+3t$ (m). Birinchi $4$ sekunddagi o'rtacha tezlikni va $4$-sekund oxiridagi oniy tezlikni toping.", [r"O'rtacha: $\frac{S(4)-S(0)}{4}=\frac{28}{4}=7$.", r"Oniy: $S'(t)=2t+3$, $S'(4)=11$."], r"$7$ m/s va $11$ m/s"),
], [
  Q(r"$S(t)=5t^2+2t$ (m). $t==2$ s dagi tezlikni toping (m/s).", r"$22$", [r"$12$", r"$24$", r"$20$"], r"$S'(t)=10t+2$, $S'(2)=22$.", lambda: dv("5t^2+2t", 2, v='t'), {'t': 2}),
  Q(r"$S(t)=t^3+4t$ (m). $t==3$ s dagi tezlanishni toping (m/s$^2$).", r"$18$", [r"$31$", r"$6$", r"$27$"], r"$S''(t)=6t$, $S''(3)=18$.", lambda: dv("t^3+4t", 3, 2, 't'), {'t': 3}),
  Q(r"$S(t)=20t-2t^2$ (m). Jism necha sekunddan keyin to'xtaydi?", r"$5$", [r"$10$", r"$4$", r"$20$"], r"$S'(t)=20-4t$, $20-4t==0$, $t==5$.", lambda: only(t for t in GRID if dv("20t-2t^2", t, v='t') == 0), {'t': 5}),
  Q(r"$S(t)=3t^2-4t+7$ (m). Boshlang'ich tezlikning modulini toping (m/s).", r"$4$", [r"$7$", r"$3$", r"$6$"], r"$S'(t)=6t-4$, $S'(0)=-4$, moduli $4$.", lambda: abs(dv("3t^2-4t+7", 0, v='t'))),
  Q(r"$S(t)=t^3-3t^2$ (m) qonun bilan harakatlangan nuqtaning tezlanishi qachon nolga teng (s)?", r"$1$", [r"$2$", r"$3$", r"$6$"], r"$S''(t)=6t-6$, $6t-6==0$, $t==1$.", lambda: only(t for t in GRID if dv("t^3-3t^2", t, 2, 't') == 0), {'t': 1}),
  Q(r"$S(t)=t^2+t$ (m). Tezlik $9$ m/s bo'lgan paytni toping (s).", r"$4$", [r"$5$", r"$9$", r"$2$"], r"$S'(t)=2t+1$, $2t+1==9$, $t==4$.", lambda: only(t for t in GRID if dv("t^2+t", t, v='t') == 9), {'t': 4}),
  Q(r"Tosh yuqoriga otildi, balandligi $h(t)=30t-5t^2$ (m). U ko'tarilgan eng katta balandlikni toping (m).", r"$45$", [r"$30$", r"$90$", r"$25$"], r"$h'(t)=30-10t$, $30-10t==0$, $t==3$. $h(3)=90-45=45$.", lambda: max(value("30t-5t^2", {'t': t}) for t in GRID), {'t': 3}),
  Q(r"Zaryad $q(t)=2t^2+3t$ (Kl) qonun bilan o'zgaradi. $t==5$ s dagi tok kuchini toping (A).", r"$23$", [r"$65$", r"$13$", r"$20$"], r"$q'(t)=4t+3$, $q'(5)=23$.", lambda: dv("2t^2+3t", 5, v='t'), {'t': 5}),
  Q(r"$S(t)=\frac{t^3}{3}-2t^2+10t$ (m). Tezlikning eng kichik qiymatini toping (m/s).", r"$6$", [r"$10$", r"$2$", r"$4$"], r"$S'(t)=t^2-4t+10=(t-2)^2+6$, eng kichigi $6$.", lambda: min(dv(r"\frac{t^3}{3}-2t^2+10t", t, v='t') for t in GRID)),
  Q(r"Ikki nuqta $S(t)=t^2+5t$ va $P(t)=9t-t^2$ qonunlar bilan harakatlanyapti. Ularning tezliklari qachon teng bo'ladi (s)?", r"$1$", [r"$2$", r"$4$", r"$0{,}5$"], r"$S'(t)=2t+5$, $P'(t)=9-2t$. $2t+5==9-2t$, $t==1$.", lambda: only(t for t in GRID if dv("t^2+5t", t, v='t') == dv("9t-t^2", t, v='t')), {'t': 1}),
])

T99 = topic(99, "Murakkab funksiyaning hosilasi", [
  H("Zanjir qoidasi"),
  P(r"Murakkab funksiya — funksiya ichidagi funksiya: $\sin 3x$ da ichki funksiya $3x$, tashqisi — sinus."),
  FM(r"(f(g(x)))'=f'(g(x))\cdot g'(x)"),
  P("Ya'ni tashqi funksiyaning hosilasini (ichini **o'zgartirmasdan**) ichki funksiyaning hosilasiga ko'paytiramiz."),
  H("Ko'p ishlatiladigan shakllar"),
  TB(["Funksiya", "Hosilasi"], [
    [r"$u^n$", r"$nu^{n-1}\cdot u'$"], [r"$\sqrt{u}$", r"$\frac{u'}{2\sqrt{u}}$"], [r"$e^u$", r"$e^u\cdot u'$"],
    [r"$\ln u$", r"$\frac{u'}{u}$"], [r"$\sin u$", r"$\cos u\cdot u'$"], [r"$\cos u$", r"$-\sin u\cdot u'$"],
  ]),
  P(r"Chiziqli ichki funksiya uchun: $((kx+b)^n)'=kn(kx+b)^{n-1}$, $(e^{kx+b})'=ke^{kx+b}$."),
  H("Uch qavatli funksiya"),
  P(r"$\sin^2 5x$ da tashqarida kvadrat, o'rtada sinus, ichida $5x$: $(\sin^2 5x)'=2\sin 5x\cdot\cos 5x\cdot 5=5\sin 10x$."),
  W(r"$(\cos 4x)'$ ni $-\sin 4x$ deb qoldirmang — $4$ ko'paytuvchini unutish eng ko'p uchraydigan xato. To'g'risi $-4\sin 4x$."),
], [
  EX(r"$f(x)=(3x-1)^5$ bo'lsa, $f'(x)$ ni toping.", [r"$f'(x)=5(3x-1)^4\cdot 3=15(3x-1)^4$."], r"$15(3x-1)^4$"),
  EX(r"$f(x)=\sqrt{x^2+9}$ bo'lsa, $f'(4)$ ni toping.", [r"$f'(x)=\frac{2x}{2\sqrt{x^2+9}}=\frac{x}{\sqrt{x^2+9}}$.", r"$f'(4)=\frac{4}{5}$."], r"$\frac{4}{5}$"),
  EX(r"$f(x)=\ln(x^2+1)$ bo'lsa, $f'(x)$ ni toping.", [r"$f'(x)=\frac{(x^2+1)'}{x^2+1}=\frac{2x}{x^2+1}$."], r"$\frac{2x}{x^2+1}$"),
  EX(r"$f(x)=\cos^3 x$ bo'lsa, $f'(x)$ ni toping.", [r"$f'(x)=3\cos^2 x\cdot(-\sin x)$."], r"$-3\cos^2 x\sin x$"),
], [
  DV(r"\sin 6x", r"$6\cos 6x$", [r"$\cos 6x$", r"$-6\cos 6x$", r"$6\cos x$"], r"Ichki funksiya $6x$, hosilasi $6$."),
  DV("(2x+7)^4", r"$8(2x+7)^3$", [r"$4(2x+7)^3$", r"$2(2x+7)^3$", r"$8(2x+7)^4$"], r"$4(2x+7)^3\cdot 2=8(2x+7)^3$."),
  DV("e^{-3x}", r"$-3e^{-3x}$", [r"$e^{-3x}$", r"$3e^{-3x}$", r"$-3e^{3x}$"], r"$(-3x)'=-3$."),
  DA(r"\sqrt{4x+1}", "2", r"$\frac{2}{3}$", [r"$\frac{1}{6}$", r"$\frac{1}{3}$", r"$\frac{4}{3}$"], r"$f'(x)=\frac{4}{2\sqrt{4x+1}}=\frac{2}{\sqrt{4x+1}}$, $f'(2)=\frac{2}{3}$."),
  DV(r"\ln(5x-2)", r"$\frac{5}{5x-2}$", [r"$\frac{1}{5x-2}$", r"$\frac{5}{x-2}$", r"$\frac{1}{x}$"], r"$\frac{(5x-2)'}{5x-2}=\frac{5}{5x-2}$."),
  DA(r"\cos^2 x", r"\frac{\pi}{4}", r"$-1$", [r"$1$", r"$0$", r"$-\frac{1}{2}$"], r"$f'(x)=-2\cos x\sin x=-\sin 2x$, $f'\left(\frac{\pi}{4}\right)=-1$."),
  DA("(x^2-3)^3", "2", r"$12$", [r"$3$", r"$6$", r"$24$"], r"$f'(x)=3(x^2-3)^2\cdot 2x$, $f'(2)=3\cdot 1\cdot 4=12$."),
  DV("e^{x^2}", r"$2xe^{x^2}$", [r"$e^{x^2}$", r"$x^2e^{x^2-1}$", r"$2e^{x^2}$"], r"$(x^2)'=2x$."),
  DV(r"\frac{1}{(3x+2)^2}", r"$-\frac{6}{(3x+2)^3}$", [r"$-\frac{2}{(3x+2)^3}$", r"$\frac{6}{(3x+2)^3}$", r"$-\frac{6}{3x+2}$"], r"$((3x+2)^{-2})'=-2(3x+2)^{-3}\cdot 3$."),
  DA(r"\ln(\cos x)", r"\frac{\pi}{3}", r"$-\sqrt{3}$", [r"$\sqrt{3}$", r"$2$", r"$-\frac{\sqrt{3}}{3}$"], r"$f'(x)=\frac{-\sin x}{\cos x}=-\tg x$, $f'\left(\frac{\pi}{3}\right)=-\sqrt{3}$."),
])

T100 = topic(100, "Hosilaning geometrik ma'nosi", [
  H("Urinmaning burchak koeffitsiyenti"),
  P(r"$f'(x_0)$ — $f(x)$ grafigiga abssissasi $x_0$ bo'lgan nuqtada o'tkazilgan **urinmaning burchak koeffitsiyenti**. Agar urinma $Ox$ o'qining musbat yo'nalishi bilan $\alpha$ burchak hosil qilsa:"),
  FM(r"k==f'(x_0)==\tg\alpha"),
  H("Urinma tenglamasi"),
  FM(r"y==f(x_0)+f'(x_0)(x-x_0)"),
  G([r"\frac{x^2}{2}", r"x-\frac{1}{2}"], (-3, 4), (-2, 5), [(1, F(1, 2))]),
  P(r"Rasmda $\frac{x^2}{2}$ paraboliga abssissasi $1$ bo'lgan nuqtada urinma o'tkazilgan: hosila $x$ ga teng, demak burchak koeffitsiyenti $1$."),
  H("Urinma vaziyatlari"),
  L([r"$f'(x_0)==0$ — urinma $Ox$ ga parallel.", r"$f'(x_0)>0$ — burchak o'tkir, $f'(x_0)<0$ — o'tmas.",
     r"Urinma $y==kx+b$ ga parallel bo'lsa: $f'(x_0)==k$.", r"Unga perpendikular bo'lsa: $f'(x_0)\cdot k==-1$."]),
  W(r"Urinma tenglamasiga $f'(x)$ ni emas, uning $x_0$ nuqtadagi **son qiymatini** qo'ying — urinma to'g'ri chiziq, unda $x^2$ bo'lmaydi."),
], [
  EX(r"$f(x)=x^2-3x$ ga abssissasi $2$ bo'lgan nuqtada o'tkazilgan urinma tenglamasini tuzing.", [r"$f(2)=-2$, $f'(x)=2x-3$, $f'(2)=1$.", r"$y$ uchun: $-2+1\cdot(x-2)=x-4$."], r"$y==x-4$"),
  EX(r"$f(x)=x^3$ ga $1$ nuqtada o'tkazilgan urinmaning burchak koeffitsiyentini toping.", [r"$f'(x)=3x^2$, $f'(1)=3$."], r"$3$"),
  EX(r"$f(x)=x^2+x$ grafigining qaysi nuqtasidagi urinma $y==5x-1$ to'g'ri chiziqqa parallel?", [r"$f'(x)=2x+1$.", r"$2x+1==5$, $x==2$.", r"$f(2)=6$."], r"$(2;6)$", {'x': 2, 'y': 9}),
  EX(r"$f(x)=\frac{\sqrt{3}}{2}x^2$ ga abssissasi $1$ bo'lgan nuqtadagi urinma $Ox$ o'qi bilan qanday burchak hosil qiladi?", [r"$f'(x)=\sqrt{3}x$, $f'(1)=\sqrt{3}$.", r"$\tg 60^\circ=\sqrt{3}$."], r"$60^\circ$"),
], [
  Q(r"$f(x)=2x^2-x$ ga abssissasi $3$ bo'lgan nuqtada o'tkazilgan urinmaning burchak koeffitsiyentini toping.", r"$11$", [r"$15$", r"$12$", r"$5$"], r"$f'(x)=4x-1$, $f'(3)=11$.", lambda: dv("2x^2-x", 3)),
  LINE(r"$f(x)=x^2$ ga abssissasi $1$ bo'lgan nuqtada o'tkazilgan urinma tenglamasini toping.", r"$y==2x-1$", [r"$y==2x+1$", r"$y==x$", r"$y==2x$"], r"$f(1)=1$, $f'(1)=2$: $1+2(x-1)=2x-1$.", lambda: tangent("x^2", 1)),
  LINE(r"$f(x)=x^3-2x$ ga abssissasi $-1$ bo'lgan nuqtada o'tkazilgan urinma tenglamasini toping.", r"$y==x+2$", [r"$y==x$", r"$y==-x+2$", r"$y==5x+6$"], r"$f(-1)=1$, $f'(-1)=3-2=1$: $1+1\cdot(x+1)=x+2$.", lambda: tangent("x^3-2x", -1)),
  Q(r"$f(x)=x^2-6x+5$ grafigiga abssissasi qanday nuqtada o'tkazilgan urinma $Ox$ o'qiga parallel bo'ladi?", r"$3$", [r"$1$", r"$5$", r"$6$"], r"$f'(x)=2x-6$, $2x-6==0$, $x==3$.", lambda: only(x for x in GRID if dv("x^2-6x+5", x) == 0), X(3)),
  Q(r"$f(x)=\frac{x^2}{2}$ ga abssissasi $1$ bo'lgan nuqtadagi urinma $Ox$ o'qi bilan qanday burchak hosil qiladi?", r"$45^\circ$", [r"$30^\circ$", r"$60^\circ$", r"$135^\circ$"], r"$f'(x)=x$, $f'(1)=1$, $\tg 45^\circ=1$.", lambda: norm(math.atan(dv(r"\frac{x^2}{2}", 1)))),
  Q(r"$f(x)=x^2+3x$ grafigining qaysi nuqtasidagi urinma $y==7x+2$ ga parallel? Nuqta abssissasini toping.", r"$2$", [r"$5$", r"$7$", r"$\frac{7}{2}$"], r"$f'(x)=2x+3$, $2x+3==7$, $x==2$.", lambda: only(x for x in GRID if dv("x^2+3x", x) == 7), {'x': 2, 'y': 16}),
  Q(r"$f(x)=\ln x$ ga abssissasi $e$ bo'lgan nuqtada o'tkazilgan urinma qaysi nuqtadan o'tadi?", r"$(0;0)$", [r"$(0;1)$", r"$(1;0)$", r"$(e;0)$"], r"$f'(e)=\frac{1}{e}$: $1+\frac{1}{e}(x-e)=\frac{x}{e}$ — koordinata boshidan o'tadi.",
    lambda: only(o for o, (a, b) in {'$(0;0)$': (0, 0), '$(0;1)$': (0, 1), '$(1;0)$': (1, 0), '$(e;0)$': (math.e, 0)}.items() if abs(1 + (a - math.e) / math.e - b) < 1e-9)),
  Q(r"$f(x)=x^2+ax$ ga abssissasi $1$ bo'lgan nuqtadagi urinma $y==5x+3$ ga parallel. $a$ ni toping.", r"$3$", [r"$5$", r"$2$", r"$4$"], r"$f'(x)=2x+a$, $f'(1)=2+a$, $2+a==5$, $a==3$.", lambda: only(F(a) for a in range(-20, 20) if dv(f"x^2+({a})x", 1) == 5), {'a': 3, 'x': 1, 'y': 8}),
  Q(r"$f(x)=\frac{1}{x}$ ga abssissasi $1$ bo'lgan nuqtadagi urinma koordinata o'qlari bilan hosil qilgan uchburchak yuzini toping.", r"$2$", [r"$1$", r"$4$", r"$\frac{1}{2}$"], r"$f(1)=1$, $f'(1)=-1$: urinma $1-(x-1)=2-x$. O'qlarni $2$ va $2$ da kesadi, yuzi $\frac{2\cdot 2}{2}=2$.", lambda: (lambda k, b: abs(b * (-b / k)) / 2)(*tangent(r"\frac{1}{x}", 1))),
  Q(r"$f(x)=x^3-3x^2$ grafigida urinmasi $Ox$ o'qiga parallel bo'lgan nechta nuqta bor?", r"$2$", [r"$0$", r"$1$", r"$3$"], r"$f'(x)=3x^2-6x=3x(x-2)$; $3x(x-2)==0$ ning ildizlari $0$ va $2$.", lambda: F(sum(dv("x^3-3x^2", x) == 0 for x in GRID)), X(0, 2)),
])

TOPICS = [T95, T96, T97, T98, T99, T100]
