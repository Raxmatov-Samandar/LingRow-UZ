# 4-bo'lim, 58–62-mavzular: ko'rsatkichli funksiya, logarifm. Yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from mathlib import *

def R(*xs): return [{'x': F(x)} for x in xs]
def T(f, *xs): return [{'x': F(x), 't': norm(value(f, {'x': F(x)}))} for x in xs]   # almashtirish: t = f(x)
def fx(o): return o.strip('$').split('==')[1]

def nroots(l, r, lo=-12, hi=12):
    """Ildizlar soni: ayirma ishorasi necha marta almashadi (nuqtalar ildizga tushmasligi uchun siljitilgan)."""
    xs = [lo + F(1, 97) + F(k, 40) for k in range((hi - lo) * 40)]
    s = [value(l, {'x': x}) > value(r, {'x': x}) for x in xs]
    return F(sum(a != b for a, b in zip(s, s[1:])))

T58 = topic(58, "Ko'rsatkichli funksiya", [
  H("Ta'rif"),
  P(r"$y==a^x$ ($a>0$, $a\ne 1$) — **ko'rsatkichli funksiya**. Asos o'zgarmas, o'zgaruvchi ko'rsatkichda turadi."),
  G(["2^x", r"\left(\frac{1}{2}\right)^x"], (-4, 4), (-1, 6), [(0, 1), (1, 2), (2, 4), (-1, 2), (-2, 4)]),
  H("Xossalari"),
  TB(["Xossa", r"$a>1$", r"$0<a<1$"], [
    ["Aniqlanish sohasi", "hamma sonlar", "hamma sonlar"],
    ["Qiymatlar to'plami", r"$(0;+\infty)$", r"$(0;+\infty)$"],
    ["O'zgarishi", "o'sadi", "kamayadi"],
    ["Umumiy nuqta", r"$(0;1)$", r"$(0;1)$"],
  ]),
  P(r"Grafik $Ox$ o'qiga cheksiz yaqinlashadi, lekin uni kesmaydi: $a^x>0$ doim."),
  P(r"$\left(\frac{1}{a}\right)^x=a^{-x}$, shuning uchun $y==2^x$ va $y==\left(\frac{1}{2}\right)^x$ grafiklari $Oy$ o'qiga nisbatan simmetrik."),
  H("Taqqoslash"),
  L([r"$a>1$: ko'rsatkichi katta bo'lgan daraja **katta**.", r"$0<a<1$: ko'rsatkichi katta bo'lgan daraja **kichik**."]),
  W(r"$x^2$ va $2^x$ — boshqa-boshqa funksiyalar. Birinchisi darajali, ikkinchisi ko'rsatkichli."),
], [
  EX(r"Taqqoslang: $0{,}7^{1{,}5}$ va $0{,}7^2$", [r"Asos $0{,}7<1$ — funksiya kamayadi.", r"$1{,}5<2$, demak $0{,}7^{1{,}5}>0{,}7^2$."], r"Birinchisi katta"),
  EX(r"$y==3^x-4$ funksiyaning qiymatlar to'plamini toping.", [r"$3^x>0$.", r"Ikkala tomondan $4$ ni ayiramiz: $3^x-4>-4$."], r"$(-4;+\infty)$"),
  EX(r"$y==a^x$ grafigi $(2;25)$ nuqtadan o'tadi. $a$ ni toping.", [r"$a^2==25$, $a>0$, demak $a==5$."], r"$5$", {'a': 5, 'x': 2, 'y': 25}),
  EX(r"$y==2^x$ funksiyaning $[-1;3]$ kesmadagi eng katta va eng kichik qiymatini toping.", [r"Funksiya o'sadi, qiymatlar kesma uchlarida: $2^{-1}=0{,}5$ va $2^3=8$."], r"$8$ va $0{,}5$"),
], [
  Q("Qaysi funksiya o'suvchi?", r"$y==\left(\frac{5}{3}\right)^x$", [r"$y==0{,}4^x$", r"$y==\left(\frac{1}{2}\right)^x$", r"$y==3^{-x}$"], r"$\frac{5}{3}>1$. Qolganlarida asos $1$ dan kichik ($3^{-x}=\left(\frac{1}{3}\right)^x$).",
    lambda: only(o for o in (r"$y==\left(\frac{5}{3}\right)^x$", r"$y==0{,}4^x$", r"$y==\left(\frac{1}{2}\right)^x$", r"$y==3^{-x}$") if value(fx(o), {'x': F(2)}) > value(fx(o), {'x': F(1)}))),
  Q(r"$y==4^x$ funksiyaning $x==1{,}5$ dagi qiymatini toping.", r"$8$", [r"$6$", r"$16$", r"$32$"], r"$4^{1{,}5}=(\sqrt{4})^3=8$.", lambda: norm(4**1.5), {'x': F(3, 2), 'y': 8}),
  Q(r"$y==2^x+3$ funksiyaning qiymatlar to'plamini toping.", r"$(3;+\infty)$", [r"$[3;+\infty)$", r"$(0;+\infty)$", r"$[4;+\infty)$"], r"$2^x>0$, demak $2^x+3>3$. $3$ ning o'zi qiymat bo'lmaydi.",
    lambda: "$({};+\\infty)$".format(only({round(float(value("2^x+3", {'x': F(-60)})))})) if value("2^x+3", {'x': F(-60)}) > 3 else None),
  Q(r"$y==a^x$ grafigi $(-2;9)$ nuqtadan o'tadi. $a$ ni toping.", r"$\frac{1}{3}$", [r"$-3$", r"$3$", r"$\frac{1}{9}$"], r"$a^{-2}==9$, $a^2==\frac{1}{9}$, $a==\frac{1}{3}$.", lambda: only(a for a in (F(1, 3), F(3), F(1, 9), F(1, 81)) if a**-2 == 9), {'a': F(1, 3), 'x': -2, 'y': 9}),
  Q("Eng katta sonni toping.", r"$2^{0{,}5}$", [r"$2^{-1}$", r"$2^0$", r"$2^{\frac{1}{3}}$"], r"Asos $2>1$, ko'rsatkichi eng kattasi katta: $\frac{1}{3}<0{,}5$.", lambda: norm(max(2**.5, .5, 1, 2**(1/3)))),
  Q(r"$y==\left(\frac{1}{3}\right)^x$ funksiyaning $[-2;1]$ kesmadagi eng katta qiymatini toping.", r"$9$", [r"$\frac{1}{3}$", r"$1$", r"$3$"], r"Funksiya kamayadi, eng katta qiymat chap uchida: $\left(\frac{1}{3}\right)^{-2}=9$.", lambda: norm(max(value(r"\left(\frac{1}{3}\right)^x", {'x': F(k, 6)}) for k in range(-12, 7)))),
  Q(r"$y==5^{x+1}-2$ grafigi $Oy$ o'qini qaysi nuqtada kesadi?", r"$(0;3)$", [r"$(0;-1)$", r"$(0;5)$", r"$(3;0)$"], r"$x==0$ da $5^1-2=3$.", lambda: pt(0, value("5^{x+1}-2", {'x': F(0)})), {'x': 0, 'y': 3}),
  Q(r"$a^{0{,}6}>a^{0{,}8}$ bo'lsa, $a$ haqida nima deyish mumkin?", r"$0<a<1$", [r"$a>1$", r"$a==1$", r"$a<0$"], r"Kichik ko'rsatkichli daraja katta — funksiya kamayuvchi, demak asos $0$ va $1$ orasida.",
    lambda: "$0<a<1$" if all((a**.6 > a**.8) == (a < 1) for a in (.1, .5, .9, 1.1, 2, 7)) else None),
  Q(r"$y==2^{4x-x^2}$ funksiyaning eng katta qiymatini toping.", r"$16$", [r"$4$", r"$8$", r"$32$"], r"$4x-x^2$ ning eng katta qiymati $x==2$ da: $8-4=4$. Asos $1$ dan katta, demak $2^4=16$.", lambda: norm(max(value("2^{4x-x^2}", {'x': F(k, 4)}) for k in range(-20, 21))), {'x': 2, 'y': 16}),
  Q(r"$x$ qiymati $3$ ga ortsa, $y==2^x$ funksiya qiymati necha marta ortadi?", r"$8$", [r"$3$", r"$6$", r"$9$"], r"$\frac{2^{x+3}}{2^x}=2^3=8$.", lambda: only({norm(value(r"\frac{2^{x+3}}{2^x}", {'x': F(k)})) for k in range(-5, 6)})),
])

T59 = topic(59, "Ko'rsatkichli tenglamalar", [
  H("1-usul. Bir xil asosga keltirish"),
  P(r"$a>0$, $a\ne 1$ bo'lsa, $a^{f(x)}==a^{g(x)}$ dan $f(x)==g(x)$ kelib chiqadi."),
  TB(["Son", "Daraja ko'rinishi"], [
    [r"$4$, $8$, $16$, $32$", r"$2^2$, $2^3$, $2^4$, $2^5$"], [r"$9$, $27$, $81$", r"$3^2$, $3^3$, $3^4$"],
    [r"$0{,}5$ va $0{,}125$", r"$2^{-1}$ va $2^{-3}$"], [r"$\sqrt{a}$", r"$a^{\frac{1}{2}}$"], [r"$1$", r"$a^0$"],
  ]),
  H("2-usul. Qavsdan chiqarish"),
  P(r"$3^{x+2}-3^x$ kabi ifodada kichik darajani qavsdan chiqaramiz: $3^{x+2}-3^x=3^x(3^2-1)=8\cdot 3^x$."),
  H("3-usul. Yangi o'zgaruvchi"),
  P(r"$4^x=(2^x)^2$ bo'lgani uchun $4^x-6\cdot 2^x+8==0$ da $t==2^x$ desak, kvadrat tenglama chiqadi. Bunda $t>0$."),
  W(r"$t$ manfiy yoki nol chiqsa, u ildiz bermaydi: $2^x==-3$ tenglamaning yechimi yo'q."),
  H("4-usul. Bo'lish"),
  P(r"$a^{f(x)}==b^{f(x)}$ ($a\ne b$) da ikkala tomonni $b^{f(x)}$ ga bo'lsak, $\left(\frac{a}{b}\right)^{f(x)}==1$ qoladi, demak $f(x)==0$."),
], [
  EX(r"Tenglamani yeching: $2^{3x-1}==32$", [r"$32=2^5$, demak $3x-1==5$.", r"$x==2$."], r"$2$", R(2)),
  EX(r"Tenglamani yeching: $3^{x+2}-3^x==72$", [r"$3^x(9-1)==72$, $3^x==9$.", r"$x==2$."], r"$2$", R(2)),
  EX(r"Tenglamani yeching: $4^x-6\cdot 2^x+8==0$", [r"$t==2^x$: $t^2-6t+8==0$, $t==2$ yoki $t==4$.", r"$2^x==2$ dan $x==1$; $2^x==4$ dan $x==2$."], r"$1$ va $2$", T("2^x", 1, 2)),
  EX(r"Tenglamani yeching: $3^{x+1}==2^{x+1}$", [r"$\left(\frac{3}{2}\right)^{x+1}==1$.", r"$x+1==0$, $x==-1$."], r"$-1$", R(-1)),
], [
  Q(r"Tenglamani yeching: $5^{2x-1}==125$", r"$2$", [r"$1$", r"$3$", r"$13$"], r"$2x-1==3$, $x==2$.", lambda: only(rts("5^{2x-1}==125")), R(2)),
  Q(r"Tenglamani yeching: $\left(\frac{1}{3}\right)^x==81$", r"$-4$", [r"$-3$", r"$4$", r"$27$"], r"$3^{-x}==3^4$, $x==-4$.", lambda: only(rts(r"\left(\frac{1}{3}\right)^x==81")), R(-4)),
  Q(r"Tenglamani yeching: $2^{x^2-3x}==16$", r"$-1$ va $4$", [r"$-4$ va $1$", r"$0$ va $3$", r"Faqat $4$"], r"$x^2-3x==4$, $x^2-3x-4==0$: $x==4$ yoki $x==-1$.", lambda: va(rts("2^{x^2-3x}==16")), R(4, -1)),
  Q(r"Tenglamani yeching: $2^{x+3}+2^x==36$", r"$2$", [r"$1$", r"$3$", r"$4$"], r"$2^x(8+1)==36$, $2^x==4$, $x==2$.", lambda: only(rts("2^{x+3}+2^x==36")), R(2)),
  Q(r"Tenglamani yeching: $9^x-4\cdot 3^x+3==0$", r"$0$ va $1$", [r"$1$ va $3$", r"Faqat $1$", r"$-1$ va $0$"], r"$t==3^x$: $t^2-4t+3==0$, $t==1$ yoki $t==3$. Demak $x==0$ yoki $x==1$.", lambda: va(rts(r"9^x-4\cdot 3^x+3==0")), T("3^x", 0, 1)),
  Q(r"Tenglamani yeching: $4^{x+1}==8^{x-1}$", r"$5$", [r"$1$", r"$2$", r"$3$"], r"$2(x+1)==3(x-1)$, $2x+2==3x-3$, $x==5$.", lambda: only(rts("4^{x+1}==8^{x-1}")), R(5)),
  Q(r"Tenglamani yeching: $7^{x-2}==3^{x-2}$", r"$2$", [r"$0$", r"$1$", "Ildizi yo'q"], r"Asoslar har xil, darajalar teng — ko'rsatkich nol: $x-2==0$, $x==2$.", lambda: only(rts("7^{x-2}==3^{x-2}")), R(2)),
  Q(r"Tenglamani yeching: $25^x-4\cdot 5^x-5==0$", r"$1$", [r"$0$ va $1$", r"$-1$ va $5$", r"$5$"], r"$t==5^x$: $t^2-4t-5==0$, $t==5$ yoki $t==-1$. Manfiysi mos emas, $5^x==5$, $x==1$.", lambda: only(rts(r"25^x-4\cdot 5^x-5==0")), [*T("5^x", 1), {'t': -1}]),
  Q(r"Tenglamani yeching: $\sqrt{2^x}==8$", r"$6$", [r"$3$", r"$4$", r"$1{,}5$"], r"$2^{\frac{x}{2}}==2^3$, $\frac{x}{2}==3$, $x==6$.", lambda: only(rts(r"\sqrt{2^x}==8")), R(6)),
  Q(r"Tenglamani yeching: $\left(\frac{2}{3}\right)^x\cdot\left(\frac{9}{8}\right)^x==\frac{27}{64}$", r"$3$", [r"$-3$", r"$2$", r"$4$"], r"$\frac{2}{3}\cdot\frac{9}{8}=\frac{3}{4}$, demak $\left(\frac{3}{4}\right)^x==\left(\frac{3}{4}\right)^3$, $x==3$.", lambda: only(rts(r"\left(\frac{2}{3}\right)^x\cdot\left(\frac{9}{8}\right)^x==\frac{27}{64}")), R(3)),
])

T60 = topic(60, "Ko'rsatkichli tengsizliklar", [
  H("Asosiy qoida"),
  P(r"Ikkala tomonni bir xil asosga keltiramiz va $a^{f(x)}>a^{g(x)}$ dan ko'rsatkichlar tengsizligiga o'tamiz:"),
  TB(["Asos", "Natija"], [
    [r"$a>1$", r"$f(x)>g(x)$ (belgi saqlanadi)"], [r"$0<a<1$", r"$f(x)<g(x)$ (belgi almashadi)"],
  ]),
  W(r"Asos $1$ dan kichik bo'lsa, belgini almashtirishni unutmang — bu mavzudagi eng ko'p xato."),
  P(r"Xavotir bo'lmasin desangiz, asosni $1$ dan katta qilib oling: $\left(\frac{1}{3}\right)^{2x-1}=3^{1-2x}$."),
  H(r"O'ng tomon manfiy yoki nol bo'lsa"),
  L([r"$a^x>-3$ — istalgan son, chunki daraja doim musbat.", r"$a^x<0$ — yechimi yo'q."]),
  H("Kvadrat tengsizlikka keltirish"),
  P(r"$t==a^x$ deb belgilab, $t$ ga nisbatan kvadrat tengsizlikni yechamiz. $t$ ning oralig'idan $x$ ga **qaytamiz**: $1<2^x<4$ bo'lsa, $1=2^0$ va $4=2^2$, demak $0<x<2$."),
], [
  EX(r"Tengsizlikni yeching: $2^x>16$", [r"$16=2^4$, asos $1$ dan katta.", r"$x>4$."], r"$(4;+\infty)$", sol=["$x>4$"], sys=True),
  EX(r"Tengsizlikni yeching: $\left(\frac{1}{3}\right)^{2x-1}\ge\frac{1}{27}$", [r"$\frac{1}{27}=\left(\frac{1}{3}\right)^3$, asos $1$ dan kichik — belgi almashadi.", r"$2x-1\le 3$, $x\le 2$."], r"$(-\infty;2]$", sol=[r"$x\le 2$"], sys=True),
  EX(r"Tengsizlikni yeching: $4^x-5\cdot 2^x+4<0$", [r"$t==2^x$: $t^2-5t+4<0$, demak $1<t<4$.", r"$1<2^x<4$, ya'ni $0<x<2$."], r"$(0;2)$", sol=["$0<x<2$"], sys=True),
  EX(r"Tengsizlikni yeching: $0{,}5^{x^2-2x}>0{,}125$", [r"$0{,}125=0{,}5^3$, belgi almashadi: $x^2-2x<3$.", r"$x^2-2x-3<0$, ildizlar $-1$ va $3$: $-1<x<3$."], r"$(-1;3)$", sol=["$-1<x<3$"], sys=True),
], [
  IQ(r"Tengsizlikni yeching: $3^x<27$", r"$(-\infty;3)$", [r"$(0;3)$", r"$(3;+\infty)$", r"$(-\infty;9)$"], r"$27=3^3$, asos $1$ dan katta: $x<3$.", "$3^x<27$"),
  IQ(r"Tengsizlikni yeching: $\left(\frac{1}{2}\right)^x\le 8$", r"$[-3;+\infty)$", [r"$(-\infty;-3]$", r"$(-\infty;3]$", r"$[3;+\infty)$"], r"$2^{-x}\le 2^3$, $-x\le 3$, $x\ge -3$.", r"$\left(\frac{1}{2}\right)^x\le 8$"),
  IQ(r"Tengsizlikni yeching: $5^{2x-3}>5$", r"$(2;+\infty)$", [r"$(-\infty;2)$", r"$(1;+\infty)$", r"$(4;+\infty)$"], r"$2x-3>1$, $2x>4$, $x>2$.", "$5^{2x-3}>5$"),
  IQ(r"Tengsizlikni yeching: $0{,}2^{x+1}<0{,}04$", r"$(1;+\infty)$", [r"$(-\infty;1)$", r"$(2;+\infty)$", r"$(-\infty;2)$"], r"$0{,}04=0{,}2^2$, asos $1$ dan kichik: $x+1>2$, $x>1$.", "$0{,}2^{x+1}<0{,}04$"),
  IQ(r"Tengsizlikni yeching: $2^x>-3$", "Istalgan son", ["Yechimi yo'q", r"$(-3;+\infty)$", r"$(0;+\infty)$"], r"Daraja doim musbat, har qanday manfiy sondan katta.", "$2^x>-3$"),
  IQ(r"Tengsizlikni yeching: $7^x<0$", "Yechimi yo'q", ["Istalgan son", r"$(-\infty;0)$", r"$(-\infty;1)$"], r"Musbat sonning darajasi manfiy ham, nol ham bo'lmaydi.", "$7^x<0$"),
  IQ(r"Tengsizlikni yeching: $2^{x^2-1}<8$", r"$(-2;2)$", [r"$(-\infty;2)$", r"$(-3;3)$", r"$(-\infty;-2)\cup(2;+\infty)$"], r"$x^2-1<3$, $x^2<4$, $-2<x<2$.", "$2^{x^2-1}<8$"),
  IQ(r"Tengsizlikni yeching: $9^x-10\cdot 3^x+9\le 0$", r"$[0;2]$", [r"$[1;9]$", r"$[0;9]$", r"$(-\infty;0]\cup[2;+\infty)$"], r"$t==3^x$: $t^2-10t+9\le 0$, $1\le t\le 9$. $1\le 3^x\le 9$, demak $0\le x\le 2$.", r"$9^x-10\cdot 3^x+9\le 0$"),
  Q(r"$\frac{1}{4}\le 2^x<32$ tengsizlikning nechta butun yechimi bor?", r"$7$", [r"$5$", r"$6$", r"$8$"], r"$-2\le x<5$: $-2$, $-1$, $0$, $1$, $2$, $3$, $4$.", lambda: F(sum(F(1, 4) <= F(2)**x < 32 for x in range(-50, 50))), sol=[r"$-2\le x<5$"]),
  IQ(r"Tengsizlikni yeching: $3^{x+1}+3^x\ge 36$", r"$[2;+\infty)$", [r"$(-\infty;2]$", r"$[3;+\infty)$", r"$[1;+\infty)$"], r"$3^x(3+1)\ge 36$, $3^x\ge 9$, $x\ge 2$.", r"$3^{x+1}+3^x\ge 36$"),
])

T61 = topic(61, "Ko'rsatkichli tenglama va tengsizliklarni grafik usulda yechish", [
  H("Usulning mohiyati"),
  P(r"$2^x==3-x$ kabi tenglamani bir asosga keltirib bo'lmaydi. Ikkala tomonni alohida funksiya deb, grafiklarini bitta chizmada chizamiz. **Kesishish nuqtalarining abssissalari** — tenglama ildizlari."),
  G(["2^x", "3-x"], (-3, 5), (-2, 6), [(1, 2)]),
  P(r"Grafiklar $(1;2)$ nuqtada kesishadi, demak $2^x==3-x$ tenglamaning ildizi $x==1$."),
  H("Ildiz yagona ekanini isbotlash"),
  P("Bir tomon **o'suvchi**, ikkinchisi **kamayuvchi** (yoki o'zgarmas) bo'lsa, ildiz ko'pi bilan bitta. Uni tanlab topsangiz, yechish tugadi — boshqasi yo'q."),
  H("Tengsizliklar"),
  P(r"$2^x>3-x$ uchun birinchi grafik ikkinchisidan **yuqorida** yotgan joyni olamiz: $x>1$."),
  H("Ildizlar bir nechta bo'lishi mumkin"),
  G(["2^x", "x+1"], (-3, 4), (-2, 6), [(0, 1), (1, 2)]),
  P(r"Ikkala tomon ham o'suvchi bo'lsa, ildiz bitta deb bo'lmaydi: $2^x==x+1$ ning ikkita ildizi bor — $0$ va $1$."),
  W("Chizma faqat **taxminiy** qiymat beradi. Topilgan butun ildizni tenglamaga qo'yib tekshiring."),
], [
  EX(r"Tenglamani yeching: $\left(\frac{1}{2}\right)^x==x+3$", [r"Chap tomon kamayadi, o'ng tomon o'sadi — ildiz ko'pi bilan bitta.", r"$x==-1$ da: $\left(\frac{1}{2}\right)^{-1}=2$ va $-1+3=2$."], r"$-1$", R(-1)),
  EX(r"Tengsizlikni yeching: $3^x>4-x$", [r"Tanlaymiz: $x$ ning $1$ qiymatida ikkala tomon ham $3$ ga teng.", r"$3^x$ o'sadi, $4-x$ kamayadi: $1$ dan o'ngda chap tomon katta, ya'ni $x>1$."], r"$(1;+\infty)$", sol=["$x>1$"], sys=True),
  EX(r"$2^x==x^2$ tenglamaning nechta ildizi bor?", [r"$x==2$ va $x==4$ mos: $2^2=2^2$ va $2^4=4^2$.", r"$x<0$ da $x^2$ kamayib $0$ ga tushadi, $2^x$ esa $1$ ga ko'tariladi — yana bitta ildiz ($-1$ va $0$ orasida)."], r"$3$ ta", R(2, 4)),
  EX(r"Tenglamani yeching: $3^x+4^x==5^x$", [r"$5^x$ ga bo'lamiz: $\left(\frac{3}{5}\right)^x+\left(\frac{4}{5}\right)^x==1$.", r"Chap tomon kamayuvchi, demak ildiz bitta. $x==2$ mos: $9+16=25$."], r"$2$", R(2)),
], [
  Q(r"Tenglamani yeching: $2^x==6-x$", r"$2$", [r"$1$", r"$3$", r"$4$"], r"Chap tomon o'sadi, o'ng tomon kamayadi. $x==2$ mos: $2^2=6-2$.", lambda: only(rts("2^x==6-x")), R(2)),
  Q(r"Tenglamani yeching: $3^x==5-2x$", r"$1$", [r"$0$", r"$2$", "Ildizi yo'q"], r"$x==1$ da ikkala tomon ham $3$ ga teng. Chap tomon o'sadi, o'ng tomon kamayadi — boshqa ildiz yo'q.", lambda: only(rts("3^x==5-2x")), R(1)),
  Q(r"Tenglamani yeching: $\left(\frac{1}{3}\right)^x==x+4$", r"$-1$", [r"$-3$", r"$0$", r"$1$"], r"$x==-1$ da: $\left(\frac{1}{3}\right)^{-1}=3$ va $-1+4=3$.", lambda: only(rts(r"\left(\frac{1}{3}\right)^x==x+4")), R(-1)),
  Q(r"$2^x==1-x^2$ tenglamaning nechta ildizi bor?", r"$2$", [r"$0$", r"$1$", r"$3$"], r"$x==0$ mos. $x==-1$ da chap tomon $0{,}5$, o'ng tomon $0$; $x==-0{,}5$ da esa parabola yuqoriroq ($0{,}75$) — orada yana bitta ildiz bor. Musbat $x$ da ildiz yo'q.", lambda: nroots("2^x", "1-x^2")),
  Q(r"$3^x==-2-x^2$ tenglamaning nechta ildizi bor?", r"$0$", [r"$1$", r"$2$", r"$3$"], r"Chap tomon doim musbat, o'ng tomon doim manfiy — grafiklar kesishmaydi.", lambda: nroots("3^x", "-2-x^2")),
  IQ(r"Tengsizlikni yeching: $2^x<3-x$", r"$(-\infty;1)$", [r"$(1;+\infty)$", r"$(0;1)$", r"$(-\infty;2)$"], r"Grafiklar $x==1$ da kesishadi. Undan chapda o'suvchi chap tomon pastda: $x<1$.", "$2^x<3-x$"),
  IQ(r"Tengsizlikni yeching: $\left(\frac{1}{2}\right)^x\ge x+3$", r"$(-\infty;-1]$", [r"$[-1;+\infty)$", r"$(-\infty;1]$", r"$[-3;-1]$"], r"Tenglik $x==-1$ da. Chap tomon kamayuvchi, demak undan chapda u katta: $x\le -1$.", r"$\left(\frac{1}{2}\right)^x\ge x+3$"),
  Q(r"$2^x==x+1$ tenglamaning ildizlarini toping.", r"$0$ va $1$", [r"Faqat $0$", r"Faqat $1$", r"$1$ va $2$"], r"$x==0$: $2^0=0+1$. $x==1$: $2^1=1+1$. To'g'ri chiziq ko'rsatkichli egri chiziqni ko'pi bilan ikki nuqtada kesadi.", lambda: va(rts("2^x==x+1")), R(0, 1)),
  Q(r"$\left(\frac{1}{2}\right)^x==x^2$ tenglamaning nechta ildizi bor?", r"$3$", [r"$1$", r"$2$", r"$4$"], r"$2^x==x^2$ ning ildizlari ($2$, $4$ va bitta manfiy) ishorasi almashadi: $-2$, $-4$ va bitta musbat ildiz.", lambda: nroots(r"\left(\frac{1}{2}\right)^x", "x^2"), R(2, 4, -2, -4)),
  Q(r"Tenglamani yeching: $5^x+12^x==13^x$", r"$2$", [r"$1$", r"$3$", "Ildizi yo'q"], r"$13^x$ ga bo'lsak, chap tomon kamayuvchi — ildiz bitta. $x==2$ mos: $25+144=169$.", lambda: only(rts("5^x+12^x==13^x")), R(2)),
])

T62 = topic(62, "Logarifm va uning xossalari", [
  H("Ta'rif"),
  P(r"$\log_a b$ — $b$ ni hosil qilish uchun $a$ ni ko'tarish kerak bo'lgan **ko'rsatkich**. $\log_2 8=3$, chunki $2^3=8$. Shartlar: $a>0$, $a\ne 1$, $b>0$."),
  FM(r"a^{\log_a b}=b, \qquad \log_a a=1, \qquad \log_a 1=0"),
  P(r"Asosi $10$ bo'lsa, **o'nli logarifm**: $\lg 1000=3$. Asosi $e\approx 2{,}718$ bo'lsa, natural logarifm $\ln b$."),
  H("Xossalari"),
  FM(r"\log_a(xy)=\log_a x+\log_a y"),
  FM(r"\log_a\frac{x}{y}=\log_a x-\log_a y"),
  FM(r"\log_a x^k=k\log_a x"),
  H("Boshqa asosga o'tish"),
  FM(r"\log_a b=\frac{\log_c b}{\log_c a}, \qquad \log_a b=\frac{1}{\log_b a}"),
  FM(r"\log_{a^k}b=\frac{1}{k}\log_a b"),
  W(r"$\log_a(x+y)$ ni ajratib bo'lmaydi. Yig'indi logarifmi — logarifmlar yig'indisi **emas**: $\log_2(4+4)=3$, $\log_2 4+\log_2 4=4$."),
  P(r"Asoslari **bir xil** logarifmlarnigina qo'shib-ayirish mumkin. Har xil bo'lsa, avval bir asosga keltiring."),
], [
  EX(r"Hisoblang: $\log_2 32+\log_3\frac{1}{9}$", [r"$\log_2 32=5$, chunki $2^5=32$.", r"$\log_3\frac{1}{9}=-2$, chunki $3^{-2}=\frac{1}{9}$.", r"$5-2=3$."], r"$3$"),
  EX(r"Hisoblang: $\log_6 4+\log_6 9$", [r"$\log_6(4\cdot 9)=\log_6 36$.", r"$\log_6 36=2$."], r"$2$"),
  EX(r"Hisoblang: $\log_4 8$", [r"$2$ asosiga o'tamiz: $\log_4 8=\frac{\log_2 8}{\log_2 4}$.", r"$\frac{\log_2 8}{\log_2 4}=\frac{3}{2}$."], r"$1{,}5$"),
  EX(r"Hisoblang: $5^{2\log_5 3}$", [r"$2\log_5 3=\log_5 9$.", r"$5^{\log_5 9}=9$."], r"$9$"),
], [
  Q(r"Hisoblang: $\log_5 125$", r"$3$", [r"$2$", r"$5$", r"$25$"], r"$5^3=125$.", lambda: E(r"\log_5 125")),
  Q(r"Hisoblang: $\log_{\frac{1}{2}}16$", r"$-4$", [r"$-8$", r"$4$", r"$\frac{1}{4}$"], r"$\left(\frac{1}{2}\right)^{-4}=16$.", lambda: only(F(k) for k in range(-20, 20) if F(1, 2)**k == 16)),
  Q(r"Hisoblang: $\lg 0{,}001$", r"$-3$", [r"$-2$", r"$0{,}01$", r"$3$"], r"$10^{-3}=0{,}001$.", lambda: only(F(k) for k in range(-20, 20) if F(10)**k == F(1, 1000))),
  Q(r"Hisoblang: $3^{\log_3 7}$", r"$7$", [r"$3$", r"$21$", r"$\log_3 7$"], r"Asosiy ayniyat: $a^{\log_a b}=b$.", lambda: norm(3**math.log(7, 3))),
  Q(r"Hisoblang: $\log_2 12-\log_2 3$", r"$2$", [r"$4$", r"$9$", r"$\log_2 9$"], r"$\log_2\frac{12}{3}=\log_2 4=2$.", lambda: norm(math.log2(12)-math.log2(3))),
  Q(r"Hisoblang: $\log_{12}2+\log_{12}72$", r"$2$", [r"$1$", r"$12$", r"$\log_{12}74$"], r"$\log_{12}(2\cdot 72)=\log_{12}144=2$.", lambda: norm(math.log(2, 12)+math.log(72, 12))),
  Q(r"Hisoblang: $\log_9 27$", r"$1{,}5$", [r"$\frac{2}{3}$", r"$2$", r"$3$"], r"$\frac{\log_3 27}{\log_3 9}=\frac{3}{2}=1{,}5$.", lambda: norm(math.log(27, 9))),
  Q(r"Hisoblang: $\log_2 3\cdot\log_3 8$", r"$3$", [r"$2$", r"$8$", r"$\log_2 11$"], r"$\log_2 3\cdot\frac{\log_2 8}{\log_2 3}=\log_2 8=3$.", lambda: norm(math.log2(3)*math.log(8, 3))),
  Q(r"$\log_x 49==2$ bo'lsa, $x$ ni toping.", r"$7$", [r"$-7$", r"$24{,}5$", r"$\sqrt{7}$"], r"$x^2==49$, asos musbat: $x==7$.", lambda: only(rts(r"\log_x 49==2")), R(7)),
  Q(r"Hisoblang: $4^{\log_2 5}$", r"$25$", [r"$5$", r"$10$", r"$20$"], r"$4^{\log_2 5}=(2^{\log_2 5})^2=5^2=25$.", lambda: norm(4**math.log2(5))),
])

TOPICS = [T58, T59, T60, T61, T62]
