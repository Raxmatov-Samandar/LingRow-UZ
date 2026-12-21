# 2-bo'lim, 36–39-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

def R(*xs): return [{'x': F(x)} for x in xs]

def pairs(*eqs, n=40):
    """Butun yechimli sistema: |x|, |y| <= n dagi hamma juftliklar, "$(a;b)$ va $(c;d)$" ko'rinishida."""
    sides = [e.split('==') for e in eqs]
    found = [(x, y) for x in range(-n, n + 1) for y in range(-n, n + 1)
             if all(value(l, {'x': F(x), 'y': F(y)}) == value(r, {'x': F(x), 'y': F(y)}) for l, r in sides)]
    return " va ".join(pt(*q) for q in found)

T36 = topic(36, "Viyet teoremasi. Kvadrat uchhadni ko'paytuvchilarga ajratish", [
  H("Viyet teoremasi"),
  P(r"$ax^2+bx+c==0$ tenglamaning ildizlari $x_1$ va $x_2$ bo'lsa:"),
  FM(r"x_1+x_2==-\frac{b}{a}, \qquad x_1\cdot x_2==\frac{c}{a}"),
  P(r"$x^2+px+q==0$ ko'rinishida yanada sodda: ildizlar yig'indisi $-p$, ko'paytmasi $q$."),
  P(r"**Og'zaki yechish:** $x^2-7x+12==0$ uchun yig'indisi $7$, ko'paytmasi $12$ bo'lgan ikki son izlaymiz — $3$ va $4$."),
  W(r"Teoremani qo'llashdan oldin diskriminant manfiy emasligini tekshiring. $x^2-2x+5==0$ ning haqiqiy ildizlari yo'q, ularning yig'indisi haqida gapirib bo'lmaydi."),
  H("Ildizlarni topmasdan hisoblash"),
  FM(r"x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2"),
  FM(r"\frac{1}{x_1}+\frac{1}{x_2}=\frac{x_1+x_2}{x_1x_2}"),
  FM(r"(x_1-x_2)^2=(x_1+x_2)^2-4x_1x_2"),
  H("Ko'paytuvchilarga ajratish"),
  P(r"Ildizlari $x_1$ va $x_2$ bo'lgan kvadrat uchhad quyidagicha ajraladi:"),
  FM(r"ax^2+bx+c==a(x-x_1)(x-x_2)"),
  W(r"Qavslar oldidagi $a$ koeffitsiyentni unutmang: $2x^2-3x-5=2(x+1)(x-2{,}5)=(x+1)(2x-5)$."),
  H("Ildizlariga ko'ra tenglama tuzish"),
  P(r"Ildizlari $2$ va $-5$ bo'lgan tenglama: yig'indi $-3$, ko'paytma $-10$, demak $x^2+3x-10==0$."),
], [
  EX(r"$x^2-9x+4==0$ tenglama ildizlari kvadratlarining yig'indisini toping.", [r"$x_1+x_2==9$, $x_1x_2==4$.", r"$x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2$, demak $81-8=73$."], r"$73$", {'x_1': (9+65**.5)/2, 'x_2': (9-65**.5)/2, 'x': (9+65**.5)/2}),
  EX(r"Ko'paytuvchilarga ajrating: $3x^2-10x+3$", [r"$3x^2-10x+3==0$ ning ildizlari: $\frac{10+8}{6}=3$ va $\frac{10-8}{6}=\frac{1}{3}$.", r"$3(x-3)\left(x-\frac{1}{3}\right)=(x-3)(3x-1)$."], r"$(x-3)(3x-1)$", R(3)),
  EX(r"Kasrni qisqartiring: $\frac{x^2-5x+6}{x^2-4}$", [r"$x^2-5x+6=(x-2)(x-3)$ va $x^2-4=(x-2)(x+2)$.", r"$\frac{(x-2)(x-3)}{(x-2)(x+2)}=\frac{x-3}{x+2}$."], r"$\frac{x-3}{x+2}$"),
  EX(r"$x^2+px-12==0$ tenglamaning bitta ildizi $3$. $p$ ni va ikkinchi ildizni toping.", [r"Ko'paytma $-12$: $3x_2==-12$, $x_2==-4$.", r"Yig'indi: $3+(-4)=-1$, demak $p==1$."], r"$p==1$, ikkinchi ildiz $-4$", {'x': 3, 'p': 1, 'x_2': -4}),
], [
  Q(r"$x^2-8x+3==0$ tenglama ildizlarining yig'indisini toping.", r"$8$", [r"$-8$", r"$-3$", r"$3$"], r"$x_1+x_2==-p$, bunda $p==-8$, demak yig'indi $8$.", lambda: sum(quad("x^2-8x+3==0")), {'x_1': 4+13**.5, 'x_2': 4-13**.5, 'p': -8, 'x': 4+13**.5}),
  Q(r"$2x^2+7x-10==0$ tenglama ildizlarining ko'paytmasini toping.", r"$-5$", [r"$-10$", r"$-3{,}5$", r"$5$"], r"$\frac{c}{a}$: $-10:2=-5$.", lambda: (lambda r: r[0]*r[1])(quad("2x^2+7x-10==0"))),
  Q(r"$x_1$ va $x_2$ — $x^2-6x+2==0$ tenglamaning ildizlari. $x_1^2+x_2^2$ ni toping.", r"$32$", [r"$28$", r"$34$", r"$36$"], r"$(x_1+x_2)^2-2x_1x_2$ da yig'indi $6$, ko'paytma $2$: $36-4=32$.", lambda: sum(r**2 for r in quad("x^2-6x+2==0"))),
  Q(r"$x_1$ va $x_2$ — $x^2-5x+3==0$ tenglamaning ildizlari. $\frac{1}{x_1}+\frac{1}{x_2}$ ni toping.", r"$\frac{5}{3}$", [r"$-\frac{5}{3}$", r"$\frac{3}{5}$", r"$\frac{1}{3}$"], r"$\frac{x_1+x_2}{x_1x_2}$ da yig'indi $5$, ko'paytma $3$.", lambda: sum(1/r for r in quad("x^2-5x+3==0"))),
  Q(r"Ko'paytuvchilarga ajrating: $x^2+3x-18$", r"$(x-3)(x+6)$", [r"$(x+3)(x-6)$", r"$(x-2)(x+9)$", r"$(x+3)(x+6)$"], r"Ildizlar yig'indisi $-3$, ko'paytmasi $-18$: $3$ va $-6$.", lambda: E("x^2+3x-18")),
  Q(r"Ko'paytuvchilarga ajrating: $2x^2-5x+2$", r"$(x-2)(2x-1)$", [r"$(x-1)(2x-2)$", r"$(x+2)(2x+1)$", r"$(x-2)(x-0{,}5)$"], r"Ildizlar $2$ va $0{,}5$: $2(x-2)(x-0{,}5)=(x-2)(2x-1)$.", lambda: E("2x^2-5x+2")),
  Q(r"Ildizlari $-3$ va $7$ bo'lgan kvadrat tenglamani toping.", r"$x^2-4x-21==0$", [r"$x^2+4x-21==0$", r"$x^2-4x+21==0$", r"$x^2-21x-4==0$"], r"Yig'indi $4$, ko'paytma $-21$, demak $x^2-4x-21==0$.", lambda: "$"+only(q for q in ("x^2-4x-21==0", "x^2+4x-21==0", "x^2-4x+21==0", "x^2-21x-4==0") if quad(q) == [-3, 7])+"$", R(-3, 7)),
  Q(r"$x^2+qx+20==0$ tenglamaning bitta ildizi $-4$. $q$ ni toping.", r"$9$", [r"$-9$", r"$5$", r"$-5$"], r"Ikkinchi ildiz: $20:(-4)=-5$. Yig'indi $-9$, demak $q==9$.", lambda: solve(r"16-4x+20==0"), {'q': 9, 'x': -4}),
  Q(r"Kasrni qisqartiring: $\frac{x^2+2x-8}{x^2-2x}$", r"$\frac{x+4}{x}$", [r"$\frac{x-4}{x}$", r"$\frac{x+4}{x-2}$", r"$-\frac{4}{x}$"], r"$\frac{(x-2)(x+4)}{x(x-2)}=\frac{x+4}{x}$.", lambda: E(r"\frac{x^2+2x-8}{x^2-2x}")),
  Q(r"$x^2-7x+c==0$ tenglama ildizlarining ayirmasi $3$ ga teng. $c$ ni toping.", r"$10$", [r"$4$", r"$12$", r"$40$"], r"$x_1+x_2==7$, $x_1-x_2==3$: $x_1==5$, $x_2==2$. $5\cdot 2=10$.", lambda: F(only(a*b for a in range(-30, 31) for b in range(-30, 31) if a+b == 7 and a-b == 3)), {'x_1': 5, 'x_2': 2, 'x': 5, 'c': 10}),
])

T37 = topic(37, "Bikvadrat va kvadrat tenglamaga keltiriladigan tenglamalar", [
  H("Bikvadrat tenglama"),
  P(r"$ax^4+bx^2+c==0$ ko'rinishidagi tenglamada $x^2$ ni yangi harf bilan belgilaymiz: $t==x^2$, bunda $t\ge 0$. Shunda oddiy kvadrat tenglama chiqadi: $at^2+bt+c==0$."),
  L([r"$t$ musbat chiqsa, $x^2==t$ dan **ikkita** ildiz olamiz.", r"$t==0$ bo'lsa, bitta ildiz: $x==0$.", r"$t$ manfiy bo'lsa, u ildiz bermaydi."]),
  W(r"Topilgan $t$ — hali javob emas! $x$ ga qaytishni unutmang."),
  H("Yangi o'zgaruvchi kiritish"),
  P(r"Tenglamada bir xil ifoda takrorlansa, uni $t$ bilan belgilaymiz. $(x^2-x)^2-8(x^2-x)+12==0$ da $t==x^2-x$."),
  H("Kasr-ratsional tenglamalar"),
  L(["Maxrajlar nolga teng bo'lmaydigan shartni yozing.", "Umumiy maxrajga ko'paytiring va hosil bo'lgan tenglamani yeching.", "Maxrajni nolga aylantiradigan **chet ildizlarni** tashlang."]),
  P(r"Masalan, $\frac{x^2-9}{x-3}==0$ da suratning ildizlari $3$ va $-3$, lekin $x==3$ da maxraj nolga teng. Javob: faqat $-3$."),
], [
  EX(r"Tenglamani yeching: $x^4-13x^2+36==0$", [r"$t==x^2$ deymiz: $t^2-13t+36==0$, ildizlari $4$ va $9$.", r"$x^2==4$ dan $x==2$ yoki $x==-2$.", r"$x^2==9$ dan $x==3$ yoki $x==-3$."], r"$-3$, $-2$, $2$, $3$", [{'x': x, 't': x*x} for x in (2, -2, 3, -3)]),
  EX(r"Tenglamani yeching: $x^4+3x^2-4==0$", [r"$t^2+3t-4==0$, ildizlari $1$ va $-4$.", r"$t==-4$ manfiy — ildiz bermaydi.", r"$x^2==1$: $x==1$ yoki $x==-1$."], r"$-1$ va $1$", [{'x': 1, 't': 1}, {'x': -1, 't': 1}, {'t': -4}]),
  EX(r"Tenglamani yeching: $(x^2-x)^2-8(x^2-x)+12==0$", [r"$t==x^2-x$: $t^2-8t+12==0$, ildizlari $2$ va $6$.", r"$x^2-x==2$ dan $x==2$ yoki $x==-1$.", r"$x^2-x==6$ dan $x==3$ yoki $x==-2$."], r"$-2$, $-1$, $2$, $3$", [{'x': x, 't': x*x-x} for x in (2, -1, 3, -2)]),
  EX(r"Tenglamani yeching: $\frac{6}{x}==x-1$", [r"$x\ne 0$. $x$ ga ko'paytiramiz: $6==x^2-x$.", r"$x^2-x-6==0$: $x==3$ yoki $x==-2$. Ikkalasi ham noldan farqli."], r"$-2$ va $3$", R(3, -2)),
], [
  Q(r"$x^4-5x^2+4==0$ tenglamaning nechta haqiqiy ildizi bor?", r"$4$", [r"$1$", r"$2$", r"$3$"], r"$t$ ning qiymatlari $1$ va $4$, ikkalasi musbat — har biri $2$ tadan ildiz beradi: $-2$, $-1$, $1$, $2$.", lambda: F(sum(2 if t > 0 else t == 0 for t in quad("x^2-5x+4==0"))), R(1)),
  Q(r"$x^4-8x^2-9==0$ tenglamaning haqiqiy ildizlarini toping.", r"$-3$ va $3$", [r"$-1$ va $1$", r"$-1$ va $9$", r"$-9$ va $9$"], r"$t^2-8t-9==0$: $t==9$ yoki $t==-1$. Manfiysi mos emas. $x^2==9$.", lambda: va(roots("x^4-8x^2-9==0")), [{'x': 3, 't': 9}, {'x': -3, 't': 9}, {'t': -1}]),
  Q(r"$x^4+5x^2+6==0$ tenglamaning nechta haqiqiy ildizi bor?", r"$0$", [r"$1$", r"$2$", r"$4$"], r"$t^2+5t+6==0$ ning ildizlari $-2$ va $-3$ — ikkalasi manfiy.", lambda: F(sum(2 if t > 0 else t == 0 for t in quad("x^2+5x+6==0")))),
  Q(r"$x^4-10x^2+9==0$ tenglamaning eng katta ildizini toping.", r"$3$", [r"$1$", r"$9$", r"$10$"], r"$t==1$ yoki $t==9$. $x^2==9$ ning katta ildizi $3$.", lambda: max(roots("x^4-10x^2+9==0")), [{'x': 3, 't': 9}, {'x': 1, 't': 1}]),
  Q(r"$\frac{x^2-16}{x-4}==0$ tenglamani yeching.", r"$-4$", [r"$-4$ va $4$", r"$4$", "Ildizi yo'q"], r"Surat $4$ va $-4$ da nol, lekin $x==4$ da maxraj ham nol — u chet ildiz.", lambda: only(x for x in GRID if at(r"\frac{x^2-16}{x-4}", {'x': x}) == 0), R(-4, 4)),
  Q(r"$\frac{12}{x}==x+1$ tenglamani yeching.", r"$-4$ va $3$", [r"$-3$ va $4$", r"$3$ va $4$", r"Faqat $3$"], r"$x^2+x-12==0$: $x==3$ yoki $x==-4$.", lambda: va(x for x in GRID if x and 12/x == x+1), R(3, -4)),
  Q(r"$(x+1)^2-5(x+1)+6==0$ tenglamani yeching.", r"$1$ va $2$", [r"$2$ va $3$", r"$3$ va $4$", r"$-2$ va $-1$"], r"$t==x+1$: $t==2$ yoki $t==3$. Demak $x==1$ yoki $x==2$.", lambda: va(quad("(x+1)^2-5(x+1)+6==0")), [{'x': 1, 't': 2}, {'x': 2, 't': 3}]),
  Q(r"$\frac{1}{x-1}+\frac{1}{x+1}==\frac{4}{3}$ tenglamaning butun ildizini toping.", r"$2$", [r"$0$", r"$1$", r"$3$"], r"$\frac{2x}{x^2-1}==\frac{4}{3}$, $6x==4x^2-4$, $2x^2-3x-2==0$: $x==2$ yoki $x==-0{,}5$. Butuni $2$.", lambda: only(x for x in GRID if x.denominator == 1 and at(r"\frac{1}{x-1}+\frac{1}{x+1}", {'x': x}) == F(4, 3)), R(2, '-0.5')),
  Q(r"$x^4==16$ tenglamaning haqiqiy ildizlarini toping.", r"$-2$ va $2$", [r"$-4$ va $4$", r"$-8$ va $8$", r"Faqat $2$"], r"$(x^2-4)(x^2+4)==0$. $x^2+4$ nol bo'lmaydi, demak $x^2==4$.", lambda: va(roots("x^4==16")), R(2, -2)),
  Q(r"$x^4-7x^2+12==0$ tenglama haqiqiy ildizlarining ko'paytmasini toping.", r"$12$", [r"$-12$", r"$7$", r"$144$"], r"$t==3$ yoki $t==4$. Ildizlar: $\sqrt{3}$, $-\sqrt{3}$, $2$, $-2$. Ko'paytma: $(-3)\cdot(-4)=12$.", lambda: (lambda r: (-r[0])*(-r[1]))(quad("x^2-7x+12==0")), [{'x': 2, 't': 4}, {'x': 3**.5, 't': 3}]),
])

T38 = topic(38, "Ikkinchi darajali tenglama qatnashgan sistemalar", [
  H("O'rniga qo'yish usuli"),
  P("Sistemada bitta tenglama chiziqli bo'lsa, undan bir noma'lumni ifodalab, ikkinchi tenglamaga qo'yamiz — kvadrat tenglama chiqadi."),
  P(r"Har bir $x$ uchun mos $y$ ni topamiz. Yechimlar **juftlik** bo'lib yoziladi, ularni aralashtirib yubormang."),
  H("Viyet teoremasi bilan"),
  P(r"$x+y==s$, $xy==p$ sistemada $x$ va $y$ — $t^2-st+p==0$ tenglamaning ildizlari. Yechim odatda ikkita: $(a;b)$ va $(b;a)$."),
  H("Formulalar yordamida"),
  FM(r"x^2-y^2=(x-y)(x+y)"),
  FM(r"x^2+y^2=(x+y)^2-2xy, \qquad x^2+y^2=(x-y)^2+2xy"),
  L([r"$x^2-y^2$ va $x-y$ berilsa — bo'lib, $x+y$ ni topamiz: **chiziqli** sistema qoladi.",
     r"$x^2+y^2$ va $x+y$ berilsa — avval $xy$ ni topamiz."]),
  W(r"Topilgan har bir juftlikni **ikkala** tenglamaga qo'yib tekshiring. Kvadratga ko'tarish ishorani yo'qotishi mumkin."),
  H("Geometrik ma'nosi"),
  P(r"To'g'ri chiziq va parabola ko'pi bilan $2$ ta nuqtada kesishadi. Chiqqan kvadrat tenglamada $D>0$ bo'lsa ikkita, $D==0$ bo'lsa bitta yechim bor, $D<0$ bo'lsa yechim yo'q."),
  G(["x^2", "x+2"], (-3, 4), (-1, 7), [(-1, 1), (2, 4)]),
], [
  EX(r"Sistemani yeching: $y==x+2$, $y==x^2$", [r"$x^2==x+2$, ya'ni $x^2-x-2==0$: $x==2$ yoki $x==-1$.", r"$2+2=4$ va $-1+2=1$."], r"$(2;4)$ va $(-1;1)$", [{'x': 2, 'y': 4}, {'x': -1, 'y': 1}]),
  EX(r"Sistemani yeching: $x+y==7$, $xy==12$", [r"$x$ va $y$ — $t^2-7t+12==0$ ning ildizlari: $3$ va $4$."], r"$(3;4)$ va $(4;3)$", [{'x': 3, 'y': 4, 't': 3}, {'x': 4, 'y': 3, 't': 4}]),
  EX(r"Sistemani yeching: $x^2-y^2==24$, $x-y==4$", [r"$(x-y)(x+y)==24$, demak $x+y==6$.", r"Qo'shamiz: $2x==10$, $x==5$, $y==1$."], r"$(5;1)$", {'x': 5, 'y': 1}),
  EX(r"$x^2+y^2==25$, $x+y==7$ bo'lsa, $xy$ ni toping.", [r"$(x+y)^2-2xy==25$.", r"$49-2xy==25$, $2xy==24$, $xy==12$."], r"$12$", {'x': 3, 'y': 4}),
], [
  Q(r"Sistemani yeching: $x+y==9$, $xy==20$", r"$(4;5)$ va $(5;4)$", [r"$(2;7)$ va $(7;2)$", r"$(2;10)$ va $(10;2)$", r"Faqat $(4;5)$"], r"$t^2-9t+20==0$: $t==4$ yoki $t==5$.", lambda: pairs("x+y==9", "xy==20"), [{'t': 4, 'x': 4, 'y': 5}, {'t': 5, 'x': 5, 'y': 4}]),
  Q(r"$x^2-y^2==40$, $x+y==10$ bo'lsa, $x$ ni toping.", r"$7$", [r"$3$", r"$4$", r"$8$"], r"$x-y==4$. Qo'shamiz: $2x==14$, $x==7$.", lambda: F(only(x for x in range(-60, 61) if x*x-(10-x)**2 == 40)), {'x': 7, 'y': 3}),
  Q(r"$y==x^2-3$, $y==2x$ sistemaning yechimlarini toping.", r"$(-1;-2)$ va $(3;6)$", [r"$(-3;-6)$ va $(1;2)$", r"$(-1;2)$ va $(3;6)$", r"Faqat $(3;6)$"], r"$x^2-2x-3==0$: $x==3$, $y==6$ yoki $x==-1$, $y==-2$.", lambda: pairs("y==x^2-3", "y==2x"), [{'x': 3, 'y': 6}, {'x': -1, 'y': -2}]),
  Q(r"$x+y==6$, $x^2+y^2==20$ bo'lsa, $xy$ ni toping.", r"$8$", [r"$4$", r"$10$", r"$16$"], r"$36-2xy==20$, $2xy==16$, $xy==8$.", lambda: F(only({x*(6-x) for x in range(-60, 61) if x*x+(6-x)**2 == 20})), {'x': 2, 'y': 4}),
  Q(r"$x-y==3$, $xy==10$ bo'lsa, $x^2+y^2$ ni toping.", r"$29$", [r"$9$", r"$19$", r"$49$"], r"$x^2+y^2=(x-y)^2+2xy$, demak $9+20=29$.", lambda: F(only({x*x+(x-3)**2 for x in range(-60, 61) if x*(x-3) == 10})), {'x': 5, 'y': 2}),
  Q(r"$y==x^2+1$, $y==2x$ sistemaning nechta yechimi bor?", r"$1$", [r"$0$", r"$2$", "Cheksiz ko'p"], r"$x^2-2x+1==0$, $(x-1)^2==0$ — bitta yechim: $(1;2)$.", lambda: F(len(quad("x^2+1==2x"))), {'x': 1, 'y': 2}),
  Q(r"$y==x^2+3$, $y==x$ sistemaning nechta haqiqiy yechimi bor?", r"$0$", [r"$1$", r"$2$", r"$3$"], r"$x^2-x+3==0$ da diskriminant: $1-12=-11$, manfiy — yechim yo'q.", lambda: F(len(quad("x^2+3==x")))),
  Q(r"$\frac{1}{x}+\frac{1}{y}==\frac{5}{6}$, $x+y==5$ bo'lsa, $xy$ ni toping.", r"$6$", [r"$5$", r"$\frac{25}{6}$", r"$30$"], r"$\frac{x+y}{xy}==\frac{5}{6}$, ya'ni $\frac{5}{xy}==\frac{5}{6}$, $xy==6$.", lambda: F(only({x*(5-x) for x in range(-60, 61) if x not in (0, 5) and F(1, x)+F(1, 5-x) == F(5, 6)})), {'x': 2, 'y': 3}),
  Q(r"To'g'ri to'rtburchakning perimetri $28$ sm, yuzi $48$ sm$^2$. Diagonalini toping (sm).", r"$10$", [r"$8$", r"$12$", r"$14$"], r"$x+y==14$, $xy==48$: tomonlar $6$ va $8$. Diagonal: $\sqrt{6^2+8^2}=\sqrt{100}=10$.", lambda: root2(F(only({x*x+(14-x)**2 for x in range(1, 14) if x*(14-x) == 48}))), {'x': 6, 'y': 8}),
  Q(r"$x^2+xy==12$, $y^2+xy==24$ bo'lsa, $(x+y)^2$ ni toping.", r"$36$", [r"$6$", r"$12$", r"$288$"], r"Tenglamalarni qo'shamiz: $x^2+2xy+y^2==36$, bu $(x+y)^2$ ning o'zi.", lambda: F(only({(x+y)**2 for x in range(-40, 41) for y in range(-40, 41) if x*x+x*y == 12 and y*y+x*y == 24})), {'x': 2, 'y': 4}),
])

T39 = topic(39, "Kvadrat funksiya", [
  H("Ta'rif va grafik"),
  P(r"$y==ax^2+bx+c$ ($a\ne 0$) — **kvadrat funksiya**, grafigi — **parabola**. $a>0$ bo'lsa tarmoqlari yuqoriga, $a<0$ bo'lsa pastga qaraydi."),
  G(["x^2-4x+3", "-x^2+2x+2"], (-2, 5), (-3, 5), [(2, -1), (1, 0), (3, 0), (0, 3), (1, 3)]),
  P(r"Birinchi parabola: uchi $(2;-1)$, $Ox$ o'qini $1$ va $3$ da, $Oy$ o'qini $3$ da kesadi."),
  H("Parabola uchi"),
  FM(r"x_0==-\frac{b}{2a}, \qquad y_0==c-\frac{b^2}{4a}"),
  P(r"$y_0$ ni eslab qolish shart emas: $x_0$ ni funksiyaga qo'ysangiz, o'zi chiqadi. $x==x_0$ — parabolaning **simmetriya o'qi**."),
  L([r"$a>0$: eng **kichik** qiymati $y_0$, qiymatlar to'plami $[y_0;+\infty)$; $x_0$ gacha kamayadi, keyin o'sadi.",
     r"$a<0$: eng **katta** qiymati $y_0$, qiymatlar to'plami $(-\infty;y_0]$; $x_0$ gacha o'sadi, keyin kamayadi."]),
  H("O'qlar bilan kesishish"),
  L([r"$Oy$ bilan — doim $(0;c)$ nuqtada.", r"$Ox$ bilan — $ax^2+bx+c==0$ ning ildizlarida: $D>0$ da ikki nuqta, $D==0$ da bitta (urinadi), $D<0$ da kesmaydi."]),
  H("Grafikni surish"),
  P(r"$y==a(x-m)^2+n$ ko'rinishidan uch darhol ko'rinadi: $(m;n)$."),
  W(r"Ishoraga e'tibor bering: $y==(x+3)^2-5$ ning uchi $(-3;-5)$ da, $(3;-5)$ da emas."),
], [
  EX(r"$y==x^2-6x+5$ parabola uchini toping.", [r"$x$ ning qiymati: $\frac{6}{2}=3$.", r"$3^2-6\cdot 3+5=-4$."], r"$(3;-4)$", {'x': 3, 'y': -4}),
  EX(r"$y==-2x^2+8x-3$ funksiyaning eng katta qiymatini toping.", [r"Tarmoqlar pastga qaragan, eng katta qiymat uchida: $\frac{-8}{2\cdot(-2)}=2$.", r"$-2\cdot 2^2+8\cdot 2-3=5$."], r"$5$", {'x': 2, 'y': 5}),
  EX(r"$y==x^2-2x-8$ grafigi o'qlarni qaysi nuqtalarda kesadi?", [r"$Oy$: $(0;-8)$.", r"$Ox$: $x^2-2x-8==0$, $x==4$ yoki $x==-2$."], r"$(0;-8)$, $(4;0)$, $(-2;0)$", [{'x': 4, 'y': 0}, {'x': -2, 'y': 0}, {'x': 0, 'y': -8}]),
  EX(r"Uchi $(1;-2)$ da bo'lib, $(3;6)$ nuqtadan o'tuvchi parabola tenglamasini yozing.", [r"$y==a(x-1)^2-2$.", r"$6==a(3-1)^2-2$, $4a==8$, $a==2$.", r"$2(x-1)^2-2=2x^2-4x$."], r"$y==2x^2-4x$", {'x': 3, 'y': 6, 'a': 2}),
], [
  Q(r"$y==x^2+4x-1$ parabola uchini toping.", r"$(-2;-5)$", [r"$(-2;5)$", r"$(2;-5)$", r"$(2;11)$"], r"$x$: $-\frac{4}{2}=-2$; $(-2)^2+4\cdot(-2)-1=-5$.", lambda: pt(*min(((F(k, 4), value("x^2+4x-1", {'x': F(k, 4)})) for k in range(-80, 81)), key=lambda p: p[1])), {'x': -2, 'y': -5}),
  Q(r"$y==x^2-10x+30$ funksiyaning eng kichik qiymatini toping.", r"$5$", [r"$-5$", r"$25$", r"$30$"], r"$x^2-10x+30=(x-5)^2+5$, eng kichik qiymati $5$.", lambda: min(value("x^2-10x+30", {'x': F(k, 4)}) for k in range(-80, 81)), {'x': 5, 'y': 5}),
  Q(r"$y==-x^2+6x-4$ funksiyaning eng katta qiymatini toping.", r"$5$", [r"$-4$", r"$3$", r"$9$"], r"Uchi $x==3$ da: $-9+18-4=5$.", lambda: max(value("-x^2+6x-4", {'x': F(k, 4)}) for k in range(-80, 81)), {'x': 3, 'y': 5}),
  Q(r"$y==(x+4)^2-7$ parabola uchini toping.", r"$(-4;-7)$", [r"$(-4;7)$", r"$(4;-7)$", r"$(4;7)$"], r"Qavs $x==-4$ da nolga teng, shunda $y==-7$.", lambda: pt(*min(((F(k, 4), value("(x+4)^2-7", {'x': F(k, 4)})) for k in range(-80, 81)), key=lambda p: p[1])), {'x': -4, 'y': -7}),
  Q(r"$y==x^2-3x-10$ grafigi $Ox$ o'qini qaysi nuqtalarda kesadi?", r"$(-2;0)$ va $(5;0)$", [r"$(-5;0)$ va $(2;0)$", r"$(0;-10)$ va $(0;3)$", r"$(1;0)$ va $(10;0)$"], r"$x^2-3x-10==0$: $x==5$ yoki $x==-2$.", lambda: " va ".join(pt(r, 0) for r in quad("x^2-3x-10==0")), [{'x': 5, 'y': 0}, {'x': -2, 'y': 0}]),
  Q(r"$c$ ning qanday qiymatida $y==x^2-8x+c$ parabola $Ox$ o'qiga urinadi?", r"$16$", [r"$4$", r"$8$", r"$64$"], r"Diskriminant nol bo'lishi kerak: $64-4c==0$, $c==16$.", lambda: F(only(c for c in range(-100, 101) if len(quad(f"x^2-8x+({c})==0")) == 1)), {'c': 16, 'x': 4, 'y': 0}),
  Q(r"$y==2x^2-4x+7$ funksiyaning qiymatlar to'plamini toping.", r"$[5;+\infty)$", [r"$(-\infty;5]$", r"$[1;+\infty)$", r"$[7;+\infty)$"], r"Uchi $x==1$ da: $2-4+7=5$. Tarmoqlar yuqoriga, demak qiymatlar $5$ dan boshlanadi.", lambda: r"$[{};+\infty)$".format(min(value("2x^2-4x+7", {'x': F(k, 4)}) for k in range(-80, 81))), {'x': 1, 'y': 5}),
  Q(r"$y==x^2-6x+1$ funksiya qaysi oraliqda kamayadi?", r"$(-\infty;3]$", [r"$[3;+\infty)$", r"$(-\infty;-3]$", r"$(-\infty;6]$"], r"Tarmoqlar yuqoriga, uchi $x==3$ da. Uchigacha kamayadi, keyin o'sadi.",
    lambda: r"$(-\infty;{}]$".format(max(F(k+1, 4) for k in range(-80, 80) if value("x^2-6x+1", {'x': F(k, 4)}) > value("x^2-6x+1", {'x': F(k+1, 4)}))), {'x': 3, 'y': -8}),
  Q(r"$y==ax^2-3$ grafigi $(2;5)$ nuqtadan o'tadi. $a$ ni toping.", r"$2$", [r"$1$", r"$4$", r"$8$"], r"$5==4a-3$, $4a==8$, $a==2$.", lambda: solve("4x-3==5"), {'x': 2, 'y': 5, 'a': 2}),
  Q(r"Perimetri $40$ m bo'lgan to'g'ri to'rtburchak shaklidagi yerning eng katta yuzi necha m$^2$?", r"$100$", [r"$80$", r"$96$", r"$400$"], r"Tomonlar $x$ va $20-x$: yuzi $20x-x^2$. Uchi $x==10$ da: $200-100=100$ — kvadrat.", lambda: max(value("20x-x^2", {'x': F(k, 4)}) for k in range(0, 81)), {'x': 10}),
])

TOPICS = [T36, T37, T38, T39]
