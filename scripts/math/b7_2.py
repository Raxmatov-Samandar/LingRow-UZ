# 7-bo'lim, 101–107-mavzular: hosilaning qo'llanilishi, boshlang'ich funksiya, integral. Yordamchilar — calc.py.
import math
from calc import *

T101 = topic(101, "Funksiyaning o'sishi va kamayishi", [
  H("Hosila ishorasi"),
  L([r"Oraliqda $f'(x)>0$ bo'lsa, funksiya shu oraliqda **o'sadi**.", r"Oraliqda $f'(x)<0$ bo'lsa, funksiya **kamayadi**."]),
  G([r"x^3-3x"], (-3, 3), (-4, 4), [(-1, 2), (1, -2)]),
  P(r"Rasmdagi $x^3-3x$ funksiya $-1$ gacha o'sadi, $-1$ dan $1$ gacha kamayadi, keyin yana o'sadi."),
  H("Ish tartibi"),
  L(["Aniqlanish sohasini toping.", r"$f'(x)$ ni hisoblang.", r"$f'(x)==0$ ni yeching va ildizlarni son o'qida belgilang.", "Oraliqlar usuli bilan hosila ishoralarini aniqlang."]),
  H("Butun sonlar o'qida monoton funksiya"),
  P(r"Uchinchi darajali $ax^3+bx^2+cx+d$ ($a>0$) hamma joyda o'sishi uchun hosilasi $3ax^2+2bx+c$ manfiy bo'lmasligi, ya'ni uning diskriminanti $0$ dan katta bo'lmasligi kerak."),
  P("Oraliq uchlarini (funksiya uzluksiz bo'lsa) javobga qo'shish ham, qo'shmaslik ham mumkin — testda variantlardagi yozuvga qarang."),
  W(r"Ikki o'sish oralig'ini har doim ham birlashtirib bo'lmaydi: $-\frac{1}{x}$ ikkala oraliqda ham o'sadi, lekin $-1$ dagi qiymati $1$, $1$ dagisi esa $-1$."),
], [
  EX(r"$f(x)=x^2-4x+1$ ning o'sish oralig'ini toping.", [r"$f'(x)=2x-4$.", r"$2x-4>0$, $x>2$."], r"$(2;+\infty)$", sol=[r"$(2;+\infty)$"]),
  EX(r"$f(x)=x^3-12x$ ning kamayish oralig'ini toping.", [r"$f'(x)=3x^2-12$.", r"$3x^2-12<0$, ya'ni $x^2<4$.", r"$-2<x<2$."], r"$(-2;2)$", sol=["$(-2;2)$"]),
  EX(r"$f(x)=x+\frac{4}{x}$ ning kamayish oraliqlarini toping.", [r"$f'(x)=1-\frac{4}{x^2}$; $x$ nolga teng bo'la olmaydi.", r"Hosila $-2$ va $2$ orasida, noldan tashqari, manfiy."], r"$(-2;0)\cup(0;2)$", sol=[r"$(-2;0)\cup(0;2)$"]),
  EX(r"$a$ ning qanday qiymatlarida $f(x)=x^3+3x^2+ax$ hamma joyda o'sadi?", [r"$f'(x)=3x^2+6x+a$.", r"$D\le 0$ bo'lishi kerak: $36-12a\le 0$, $a\ge 3$."], r"$a\ge 3$"),
], [
  MONO(r"$f(x)=x^2+6x$ ning o'sish oralig'ini toping.", r"$(-3;+\infty)$", [r"$(-\infty;-3)$", r"$(3;+\infty)$", r"$(-6;0)$"], r"$f'(x)=2x+6$, $2x+6>0$, $x>-3$.", "x^2+6x"),
  MONO(r"$f(x)=5-8x-x^2$ ning kamayish oralig'ini toping.", r"$(-4;+\infty)$", [r"$(-\infty;-4)$", r"$(4;+\infty)$", r"$(-\infty;4)$"], r"$f'(x)=-8-2x$, $-8-2x<0$, $x>-4$.", "5-8x-x^2", -1),
  MONO(r"$f(x)=x^3-27x$ ning kamayish oralig'ini toping.", r"$(-3;3)$", [r"$(-\infty;-3)$", r"$(3;+\infty)$", r"$(-9;9)$"], r"$f'(x)=3x^2-27$, $3x^2-27<0$, $-3<x<3$.", "x^3-27x", -1),
  MONO(r"$f(x)=2x^3-3x^2-12x$ ning o'sish oraliqlarini toping.", r"$(-\infty;-1)\cup(2;+\infty)$", [r"$(-1;2)$", r"$(-\infty;-2)\cup(1;+\infty)$", r"$(2;+\infty)$"], r"$f'(x)=6x^2-6x-12=6(x+1)(x-2)$, u $(-\infty;-1)\cup(2;+\infty)$ da musbat.", "2x^3-3x^2-12x"),
  MONO(r"$f(x)=x^4-2x^2$ ning kamayish oraliqlarini toping.", r"$(-\infty;-1)\cup(0;1)$", [r"$(-1;0)\cup(1;+\infty)$", r"$(-1;1)$", r"$(-\infty;0)$"], r"$f'(x)=4x(x-1)(x+1)$; $4x(x-1)(x+1)<0$ ni oraliqlar usuli bilan yechamiz.", "x^4-2x^2", -1),
  Q("Qaysi funksiya butun sonlar o'qida o'sadi?", r"$x^3+x$", [r"$x^2+x$", r"$x^3-x$", r"$5-2x$"], r"$(x^3+x)'=3x^2+1$ — hamma joyda musbat.", lambda: E(only(o for o in ("x^3+x", "x^2+x", "x^3-x", "5-2x") if all(dv(o, x) > 0 for x in GRID)))),
  MONO(r"$f(x)=\frac{x}{x^2+1}$ ning o'sish oralig'ini toping.", r"$(-1;1)$", [r"$(-\infty;-1)$", r"$(1;+\infty)$", r"$(-\infty;1)$"], r"$f'(x)=\frac{1-x^2}{(x^2+1)^2}$, $1-x^2>0$, $-1<x<1$.", r"\frac{x}{x^2+1}"),
  MONO(r"$f(x)=xe^x$ ning kamayish oralig'ini toping.", r"$(-\infty;-1)$", [r"$(-1;+\infty)$", r"$(-\infty;0)$", r"$(-\infty;1)$"], r"$f'(x)=(x+1)e^x$, $e^x$ har doim musbat, demak $x+1<0$.", "xe^x", -1),
  MONO(r"$f(x)=x-\ln x$ ning o'sish oralig'ini toping.", r"$(1;+\infty)$", [r"$(0;1)$", r"$(0;+\infty)$", r"$(-\infty;0)\cup(1;+\infty)$"], r"$f'(x)=1-\frac{1}{x}$, aniqlanish sohasi musbat sonlar, hosila $1$ dan keyin musbat.", r"x-\ln x"),
  Q(r"$f(x)=x^3-6x^2+ax$ butun sonlar o'qida o'sishi uchun $a$ ning eng kichik butun qiymatini toping.", r"$12$", [r"$6$", r"$9$", r"$36$"], r"$f'(x)=3x^2-12x+a$, $D\le 0$: $144-12a\le 0$, $a\ge 12$.", lambda: F(min(a for a in range(-50, 50) if min(3*x*x-12*x+a for x in GRID) >= 0))),
])

T102 = topic(102, "Funksiyaning ekstremumlari", [
  H("Ekstremum nuqtalar"),
  P(r"**Maksimum nuqtasi** — funksiya qiymati atrofidagi nuqtalarnikidan katta bo'lgan nuqta, **minimum nuqtasi** — kichik bo'lgan nuqta. Ikkalasi birga — ekstremum nuqtalar."),
  H("Topish tartibi"),
  L([r"$f'(x)$ ni topamiz va $f'(x)==0$ ni yechamiz. Ildizlar — **statsionar** nuqtalar. Hosila mavjud bo'lmagan nuqtalarni ham olamiz.",
     r"Hosila ishorasi **plyusdan minusga** almashsa — maksimum.", r"**Minusdan plyusga** almashsa — minimum.", "Ishora almashmasa — ekstremum yo'q."]),
  G([r"x^3-3x"], (-3, 3), (-4, 4), [(-1, 2), (1, -2)]),
  H("Ikkinchi hosila yordamida"),
  P(r"$f'(x_0)==0$ bo'lsa: $f''(x_0)<0$ — maksimum, $f''(x_0)>0$ — minimum."),
  H("Nuqta va qiymat"),
  P(r"Maksimum **nuqtasi** — $x_0$, funksiyaning **maksimumi** — $f(x_0)$. $x^3-3x$ da maksimum nuqtasi $-1$, maksimumi $2$. Savolda qaysi biri so'ralganiga qarang."),
  W(r"$f'(x_0)==0$ ekstremum bo'lishi uchun yetarli emas: $x^3$ ning hosilasi $0$ nuqtada nol, lekin ishorasi almashmaydi."),
], [
  EX(r"$f(x)=x^3-3x^2$ ning ekstremum nuqtalarini toping.", [r"$f'(x)=3x^2-6x=3x(x-2)$.", r"$3x(x-2)==0$: $x==0$ va $x==2$.", r"$0$ da ishora plyusdan minusga — maksimum, $2$ da minusdan plyusga — minimum."], r"$0$ — maksimum, $2$ — minimum", X(0, 2)),
  EX(r"$f(x)=x^2-10x+4$ ning minimumini toping.", [r"$f'(x)=2x-10$, $2x-10==0$, $x==5$.", r"$f(5)=25-50+4=-21$."], r"$-21$", X(5)),
  EX(r"$f(x)=x^4$ uchun $0$ nuqta ekstremummi?", [r"$f'(x)=4x^3$, $f'(0)=0$.", r"Hosila $0$ gacha manfiy, keyin musbat — minimum nuqtasi."], "Ha, minimum nuqtasi"),
  EX(r"$f(x)=x+\frac{9}{x}$ ning maksimum nuqtasini toping.", [r"$f'(x)=1-\frac{9}{x^2}$.", r"$1-\frac{9}{x^2}==0$: $x==-3$ va $x==3$.", r"$-3$ da ishora plyusdan minusga almashadi."], r"$-3$", X(-3, 3)),
], [
  Q(r"$f(x)=x^2-8x+10$ ning minimum nuqtasini toping.", r"$4$", [r"$-6$", r"$8$", r"$10$"], r"$f'(x)=2x-8$, $2x-8==0$, $x==4$.", lambda: only(ext("x^2-8x+10", 'min')), X(4)),
  Q(r"$f(x)=x^3-12x+5$ ning maksimum nuqtasini toping.", r"$-2$", [r"$2$", r"$21$", r"$0$"], r"$f'(x)=3x^2-12$ ning ildizlari $-2$ va $2$. $-2$ da ishora plyusdan minusga almashadi.", lambda: only(ext("x^3-12x+5", 'max'))),
  Q(r"$f(x)=x^3-3x+4$ ning maksimumini toping.", r"$6$", [r"$-1$", r"$2$", r"$4$"], r"Maksimum nuqtasi $-1$: $f(-1)=-1+3+4=6$.", lambda: value("x^3-3x+4", {'x': only(ext("x^3-3x+4", 'max'))})),
  Q(r"$f(x)=x^3+6x$ ning nechta ekstremum nuqtasi bor?", r"$0$", [r"$1$", r"$2$", r"$3$"], r"$f'(x)=3x^2+6$ hech qachon nolga teng emas — funksiya o'sadi.", lambda: F(len(ext("x^3+6x")))),
  Q(r"$f(x)=x^4-8x^2$ ning nechta ekstremum nuqtasi bor?", r"$3$", [r"$1$", r"$2$", r"$4$"], r"$f'(x)=4x^3-16x=4x(x-2)(x+2)$ — uchta ildiz, har birida ishora almashadi.", lambda: F(len(ext("x^4-8x^2")))),
  Q(r"$f(x)=2x^3-9x^2+12x$ ning minimumini toping.", r"$4$", [r"$5$", r"$2$", r"$1$"], r"$f'(x)=6(x-1)(x-2)$, minimum nuqtasi $2$: $f(2)=16-36+24=4$.", lambda: value("2x^3-9x^2+12x", {'x': only(ext("2x^3-9x^2+12x", 'min'))})),
  Q(r"$f(x)=x^3-6x^2+9x$ ning ekstremum nuqtalari yig'indisini toping.", r"$4$", [r"$3$", r"$6$", r"$9$"], r"$f'(x)=3x^2-12x+9$, ildizlari $1$ va $3$.", lambda: sum(ext("x^3-6x^2+9x"))),
  Q(r"$f(x)=xe^{-x}$ ning maksimum nuqtasini toping.", r"$1$", [r"$-1$", r"$0$", r"$e$"], r"$f'(x)=(1-x)e^{-x}$, $1$ da ishora plyusdan minusga almashadi.", lambda: only(x for x in ext("xe^{-x}", 'max') if abs(x) < 5)),
  Q(r"$f(x)=x^3+ax^2$ ning ekstremum nuqtalaridan biri $4$. $a$ ni toping.", r"$-6$", [r"$6$", r"$-4$", r"$-12$"], r"$f'(x)=3x^2+2ax$, $f'(4)=48+8a$, $48+8a==0$, $a==-6$.", lambda: only(F(a) for a in range(-40, 40) if 4 in ext(f"x^3+({a})x^2")), {'a': -6}),
  Q(r"Hosilasi $f'(x)==(x-1)(x-3)^2$ bo'lgan funksiyaning nechta ekstremum nuqtasi bor?", r"$1$", [r"$0$", r"$2$", r"$3$"], r"$1$ da hosila ishorasi almashadi. $3$ da kvadrat turibdi, ishora almashmaydi.", lambda: F(sum((x-1)*(x-3)**2 == 0 and (x-F(1, 9)-1)*(x+F(1, 9)-1) < 0 for x in GRID))),
])

T103 = topic(103, "Hosilaning funksiya grafiklarini yasashda qo'llanilishi", [
  H("Tekshirish rejasi"),
  L(["Aniqlanish sohasi va juft-toqligi.", "O'qlar bilan kesishish nuqtalari.", "Hosila, statsionar nuqtalar, o'sish va kamayish oraliqlari.", "Ekstremum qiymatlari.", "Nuqtalarni belgilab, silliq chiziq bilan tutashtirish."]),
  H("Namuna"),
  P(r"$f(x)=x^3-3x^2$. $f(0)=0$ va $f(3)=0$ — $Ox$ bilan umumiy nuqtalar. $f'(x)=3x(x-2)$: $0$ da maksimum, $2$ da minimum, $f(2)=-4$."),
  G([r"x^3-3x^2"], (-2, 4), (-5, 3), [(0, 0), (2, -4), (3, 0)]),
  H("Tenglama ildizlari soni"),
  P(r"$f(x)==a$ tenglama ildizlari soni — grafikning $y==a$ gorizontal chiziq bilan kesishish nuqtalari soni. Yuqoridagi grafik uchun: $-4<a<0$ da uchta, $a==0$ yoki $a==-4$ da ikkita, qolganlarida bitta ildiz."),
  H("Hosila grafigini o'qish"),
  L([r"Hosila grafigi $Ox$ dan yuqorida — funksiya o'sadi, pastda — kamayadi.", r"Hosila grafigi $Ox$ ni kesib o'tgan nuqta — ekstremum."]),
  W("Rasmda **funksiya** grafigi berilganmi yoki **hosila** grafigimi — avval shuni aniqlang. Hosila grafigining tepaligi funksiyaning maksimumi emas."),
], [
  EX(r"$f(x)=x^4-2x^2$ ni tekshiring.", [r"Juft, $f(0)=0$.", r"$f'(x)=4x(x-1)(x+1)$: $0$ — maksimum, $-1$ va $1$ — minimum nuqtalari.", r"$f(1)=-1$ va $f(-1)=-1$."], r"Maksimumi $0$, minimumi $-1$"),
  EX(r"$x^3-3x==1$ tenglamaning nechta ildizi bor?", [r"$f(x)=x^3-3x$ ning maksimumi $f(-1)=2$, minimumi $f(1)=-2$.", r"$1$ soni $-2$ va $2$ orasida — chiziq grafikni uch marta kesadi."], r"$3$ ta", X(rootof('x^3-3x', 1, 1, 3))),
  EX(r"$f(x)=x^2-4x+3$ grafigi qaysi choraklardan o'tmaydi?", [r"Minimum: $f(2)=-1$. Nollari $1$ va $3$, $f(0)=3$.", r"$x$ manfiy bo'lsa, qiymat musbat."], "III chorakdan"),
  EX(r"Hosila grafigi $Ox$ ni $-2$ da pastdan yuqoriga, $5$ da yuqoridan pastga kesadi. Funksiyaning ekstremumlarini toping.", [r"$-2$ da ishora minusdan plyusga — minimum.", r"$5$ da plyusdan minusga — maksimum."], r"$-2$ — minimum, $5$ — maksimum nuqtasi"),
], [
  Q(r"$x^3-3x==0$ tenglamaning nechta ildizi bor?", r"$3$", [r"$0$", r"$1$", r"$2$"], r"$f(x)=x^3-3x$ ning maksimumi $2$, minimumi $-2$. $0$ ular orasida.", lambda: F(cross("x^3-3x", 0)), X(0)),
  Q(r"$x^3-3x==5$ tenglamaning nechta ildizi bor?", r"$1$", [r"$0$", r"$2$", r"$3$"], r"Maksimumi $2$, $5$ undan katta — bitta kesishish.", lambda: F(cross("x^3-3x", 5)), X(rootof('x^3-3x', 5, 1, 4))),
  Q(r"$x^3-12x==a$ tenglama uchta ildizga ega bo'ladigan $a$ ning nechta butun qiymati bor?", r"$31$", [r"$16$", r"$32$", r"$33$"], r"$f(x)=x^3-12x$ uchun $f(-2)=16$, $f(2)=-16$. $a$ soni $-16$ va $16$ orasida qat'iy: $31$ ta butun son.", lambda: F(sum(cross("x^3-12x", a) == 3 for a in range(-20, 21))), {'x': 0, 'a': 0}),
  Q(r"$f(x)=x^3-3x^2+1$ grafigining minimum nuqtasi koordinatalarini toping.", r"$(2;-3)$", [r"$(0;1)$", r"$(2;1)$", r"$(1;-1)$"], r"$f'(x)=3x(x-2)$, minimum $2$ da: $f(2)=8-12+1=-3$.", lambda: (lambda x: pt(x, value("x^3-3x^2+1", {'x': x})))(only(ext("x^3-3x^2+1", 'min')))),
  Q(r"$f(x)=x^4-2x^2+3$ grafigi $Ox$ o'qini nechta nuqtada kesadi?", r"$0$", [r"$1$", r"$2$", r"$4$"], r"Minimum qiymati $f(1)=1-2+3=2$ — musbat, grafik $Ox$ dan yuqorida.", lambda: F(cross("x^4-2x^2+3", 0))),
  Q(r"$x^4-2x^2==-1$ tenglamaning nechta ildizi bor?", r"$2$", [r"$0$", r"$1$", r"$4$"], r"$f(x)=x^4-2x^2$ ning eng kichik qiymati $f(1)=-1$, u $-1$ va $1$ nuqtalarda.", lambda: F(cross("x^4-2x^2", -1)), X(-1, 1)),
  Q(r"Hosilasi $f'(x)==(x+1)(x-4)$ bo'lgan funksiya qaysi oraliqda kamayadi?", r"$(-1;4)$", [r"$(-4;1)$", r"$(-\infty;-1)$", r"$(4;+\infty)$"], r"$(x+1)(x-4)<0$, demak $-1<x<4$.", lambda: only(o for o in (r"$(-1;4)$", r"$(-4;1)$", r"$(-\infty;-1)$", r"$(4;+\infty)$") if xset(o) == tuple((x+1)*(x-4) < 0 for x in GRID)), sol=["$(-1;4)$"]),
  Q(r"$f(x)=ax^3+bx$ grafigi $(1;-2)$ nuqtada minimumga ega. $a$ ni toping.", r"$1$", [r"$-1$", r"$2$", r"$3$"], r"$f(1)=a+b$, $f'(1)=3a+b$. $a+b==-2$ va $3a+b==0$, bundan $2a==2$, $a==1$.", lambda: only(F(a) for a in range(-9, 10) if a and 1 in ext(f"({a})x^3+({-2-a})x", 'min')), {'a': 1, 'b': -3}),
  Q(r"$f(x)=\frac{x^2+1}{x}$ ning musbat $x$ lardagi eng kichik qiymatini toping.", r"$2$", [r"$1$", r"$0$", r"$-2$"], r"$f'(x)=1-\frac{1}{x^2}$, musbat ildizi $1$: $f(1)=2$.", lambda: min(value(r"\frac{x^2+1}{x}", {'x': x}) for x in GRID if x > 0)),
  Q(r"$f(x)=(x-1)^2(x+2)$ grafigi $Ox$ o'qi bilan nechta umumiy nuqtaga ega?", r"$2$", [r"$1$", r"$3$", r"$0$"], r"$(x-1)^2(x+2)==0$: $x==1$ (urinadi) va $x==-2$ (kesib o'tadi).", lambda: F(cross("(x-1)^2(x+2)", 0)), X(1, -2)),
])

TOPICS = [T101, T102, T103]
