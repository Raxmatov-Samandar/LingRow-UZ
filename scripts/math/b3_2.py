# 3-bo'lim, 44–48-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

PAR = range(-60, 61)

def kind1(eq, a):
    """Parametrli chiziqli tenglamaning a dagi holati: 'bitta' / "yo'q" / 'cheksiz'."""
    l, r = eq.split('==')
    f = lambda x: value(l, {'x': F(x), 'a': F(a)}) - value(r, {'x': F(x), 'a': F(a)})
    k, c = f(1) - f(0), f(0)
    assert f(5) == 5*k + c, eq
    return 'bitta' if k else 'cheksiz' if c == 0 else "yo'q"
def when1(eq, kind): return [F(a) for a in PAR if kind1(eq, a) == kind]

def rows2(e1, e2, a):
    out = []
    for e in (e1, e2):
        l, r = e.split('==')
        f = lambda x, y: value(l, {'x': F(x), 'y': F(y), 'a': F(a)}) - value(r, {'x': F(x), 'y': F(y), 'a': F(a)})
        c = f(0, 0); p, q = f(1, 0) - c, f(0, 1) - c
        assert f(3, -5) == 3*p - 5*q + c, e
        out.append((p, q, -c))
    return out
def kind2(e1, e2, a):
    (p, q, c), (s, t, d) = rows2(e1, e2, a)
    if p*t != q*s: return 'bitta'
    return 'cheksiz' if p*d == c*s and q*d == c*t else "yo'q"
def when2(e1, e2, kind): return [F(a) for a in PAR if kind2(e1, e2, a) == kind]

T44 = topic(44, "Sonning standart shakli", [
  H("Ta'rif"),
  P(r"Musbat sonning **standart shakli** — $a\cdot 10^n$ ko'rinishi, bunda $1\le a<10$ va $n$ — butun son. $n$ — sonning **tartibi**, $a$ — mantissasi."),
  P("Juda katta va juda kichik sonlarni yozish va taqqoslash shu shaklda oson."),
  H("Standart shaklga keltirish"),
  L([r"Vergulni birinchi noldan farqli raqamdan keyin qo'yamiz.", r"Vergul **chapga** $k$ xona surilsa, $n==k$: $370\,000=3{,}7\cdot 10^5$.", r"Vergul **o'ngga** $k$ xona surilsa, $n==-k$: $0{,}0052=5{,}2\cdot 10^{-3}$."]),
  H("Amallar"),
  L(["**Ko'paytirish va bo'lish:** mantissalar alohida, o'nning darajalari alohida hisoblanadi.",
     "**Qo'shish va ayirish:** avval bir xil tartibga keltiriladi."]),
  P(r"$(2\cdot 10^3)\cdot(4\cdot 10^5)=8\cdot 10^8$; $3\cdot 10^4+5\cdot 10^3=3{,}5\cdot 10^4$."),
  W(r"Natijaning mantissasi $10$ dan kichik ekanini tekshiring: $24\cdot 10^5$ standart shakl emas, to'g'risi $2{,}4\cdot 10^6$."),
  H("Taqqoslash"),
  P(r"Avval **tartiblar** taqqoslanadi: tartibi kattasi katta. Tartiblar teng bo'lsa, mantissalar taqqoslanadi."),
], [
  EX(r"$0{,}000608$ ni standart shaklda yozing.", [r"Vergul o'ngga $4$ xona suriladi: $6{,}08$.", r"$0{,}000608=6{,}08\cdot 10^{-4}$."], r"$6{,}08\cdot 10^{-4}$"),
  EX(r"Hisoblang: $(6\cdot 10^4)\cdot(5\cdot 10^{-7})$", [r"$6\cdot 5=30$, $10^4\cdot 10^{-7}=10^{-3}$.", r"$30\cdot 10^{-3}=3\cdot 10^{-2}$."], r"$3\cdot 10^{-2}$"),
  EX(r"Hisoblang: $4{,}2\cdot 10^6-8\cdot 10^5$", [r"Bir xil tartibga keltiramiz: $8\cdot 10^5=0{,}8\cdot 10^6$.", r"$(4{,}2-0{,}8)\cdot 10^6=3{,}4\cdot 10^6$."], r"$3{,}4\cdot 10^6$"),
  EX(r"Qaysi biri katta: $2{,}1\cdot 10^{-4}$ mi yoki $9{,}8\cdot 10^{-5}$ mi?", [r"Tartiblar: $-4>-5$.", r"Tartibi katta son katta: $2{,}1\cdot 10^{-4}>9{,}8\cdot 10^{-5}$."], r"$2{,}1\cdot 10^{-4}$ katta"),
], [
  Q(r"$5\,380\,000$ ni standart shaklda yozing.", r"$5{,}38\cdot 10^6$", [r"$5{,}038\cdot 10^6$", r"$5{,}38\cdot 10^5$", r"$5{,}38\cdot 10^7$"], r"Vergul chapga $6$ xona suriladi: $5\,380\,000=5{,}38\cdot 10^6$.", lambda: F(5380000)),
  Q(r"$0{,}00047$ ni standart shaklda yozing.", r"$4{,}7\cdot 10^{-4}$", [r"$4{,}7\cdot 10^{-3}$", r"$4{,}7\cdot 10^{-5}$", r"$4{,}7\cdot 10^4$"], r"Vergul o'ngga $4$ xona suriladi: $0{,}00047=4{,}7\cdot 10^{-4}$.", lambda: F('0.00047')),
  Q(r"Hisoblang: $(3\cdot 10^5)\cdot(4\cdot 10^{-2})$", r"$1{,}2\cdot 10^4$", [r"$1{,}2\cdot 10^3$", r"$1{,}2\cdot 10^8$", r"$7\cdot 10^3$"], r"$12\cdot 10^3=1{,}2\cdot 10^4$.", lambda: F(300000)*F('0.04')),
  Q(r"Hisoblang: $\frac{6\cdot 10^8}{1{,}5\cdot 10^3}$", r"$4\cdot 10^5$", [r"$4\cdot 10^{11}$", r"$4{,}5\cdot 10^5$", r"$9\cdot 10^5$"], r"$6:1{,}5=4$ va $10^{8-3}=10^5$.", lambda: F(600000000, 1500)),
  Q(r"Hisoblang: $2{,}5\cdot 10^4+3\cdot 10^3$", r"$2{,}8\cdot 10^4$", [r"$2{,}53\cdot 10^4$", r"$5{,}5\cdot 10^4$", r"$5{,}5\cdot 10^7$"], r"$3\cdot 10^3=0{,}3\cdot 10^4$; $(2{,}5+0{,}3)\cdot 10^4=2{,}8\cdot 10^4$.", lambda: F(25000+3000)),
  Q(r"$0{,}0000309$ sonining tartibini toping.", r"$-5$", [r"$-6$", r"$-4$", r"$5$"], r"$0{,}0000309=3{,}09\cdot 10^{-5}$.", lambda: F(only(n for n in range(-20, 20) if 1 <= F('0.0000309')/F(10)**n < 10))),
  Q(r"Hisoblang: $(2\cdot 10^{-3})^3$", r"$8\cdot 10^{-9}$", [r"$2\cdot 10^{-9}$", r"$6\cdot 10^{-9}$", r"$8\cdot 10^{-6}$"], r"$2^3=8$, $(10^{-3})^3=10^{-9}$.", lambda: F('0.002')**3),
  Q("Eng katta sonni toping.", r"$1{,}2\cdot 10^6$", [r"$9{,}1\cdot 10^5$", r"$3\cdot 10^5$", r"$8{,}7\cdot 10^4$"], r"Tartibi eng katta bo'lgan son: $1{,}2\cdot 10^6$.", lambda: max(F(1200000), F(910000), F(300000), F(87000))),
  Q(r"Yorug'lik tezligi $3\cdot 10^8$ m/s. U $1{,}5\cdot 10^{11}$ m masofani necha sekundda bosib o'tadi?", r"$5\cdot 10^2$", [r"$2\cdot 10^3$", r"$4{,}5\cdot 10^{19}$", r"$5\cdot 10^3$"], r"$\frac{1{,}5\cdot 10^{11}}{3\cdot 10^8}=0{,}5\cdot 10^3=5\cdot 10^2$.", lambda: F(150000000000, 300000000)),
  Q(r"Hisoblang: $\sqrt{1{,}6\cdot 10^5}$", r"$4\cdot 10^2$", [r"$1{,}6\cdot 10^2$", r"$4\cdot 10^3$", r"$8\cdot 10^2$"], r"$1{,}6\cdot 10^5=16\cdot 10^4$; $\sqrt{16\cdot 10^4}=4\cdot 10^2$.", lambda: root2(F(160000))),
])

T45 = topic(45, "Parametrli chiziqli tenglamalar", [
  H("Parametr nima"),
  P(r"$ax==b$ tenglamada $x$ — noma'lum, $a$ va $b$ — **parametrlar**: ular istalgan son bo'lishi mumkin, tenglama esa har bir qiymatda alohida yechiladi."),
  H(r"$ax==b$ tenglamaning uch holati"),
  TB(["Shart", "Yechim"], [
    [r"$a\ne 0$", r"yagona ildiz $x==\frac{b}{a}$"],
    [r"$a==0$, $b\ne 0$", "ildizi yo'q"],
    [r"$a==0$, $b==0$", "istalgan son (cheksiz ko'p)"],
  ]),
  H("Ish tartibi"),
  L([r"$x$ qatnashgan hadlarni chapga, qolganini o'ngga o'tkazing.", r"$x$ ni qavsdan chiqarib, $ax==b$ ko'rinishga keltiring.", r"$x$ ning koeffitsiyenti nol bo'ladigan qiymatni **alohida** tekshiring."]),
  W(r"Koeffitsiyentga bo'lishdan oldin uning nolga teng emasligini yozing. $(a-2)x==5$ ni $a==2$ da bo'lib bo'lmaydi — u holda ildiz yo'q."),
  H("Ildizga qo'yilgan shartlar"),
  P(r"«Ildizi musbat», «ildizi butun» kabi shartlarda avval $x$ ni parametr orqali ifodalaymiz, keyin shartni **parametrga nisbatan** tengsizlik yoki tenglama qilib yechamiz."),
  P(r"«$x==3$ ildiz bo'lsa» deyilsa, $x$ o'rniga $3$ ni qo'yish yetadi."),
], [
  EX(r"Tenglamani yeching: $(a-2)x==a^2-4$", [r"$a\ne 2$ bo'lsa, ikkala tomonni $a-2$ ga bo'lamiz: $x==a+2$.", r"$a==2$ bo'lsa, $0\cdot x==0$ — istalgan son yechim."], r"$a\ne 2$ da $x==a+2$; $a==2$ da istalgan son", [{'a': 5, 'x': 7}, {'a': 2}]),
  EX(r"$a$ ning qanday qiymatida $ax+3==2x+a$ tenglamaning ildizi yo'q?", [r"$(a-2)x==a-3$.", r"$a-2==0$ bo'lganda, ya'ni $a==2$ da $0\cdot x==-1$ chiqadi — ildiz yo'q."], r"$2$"),
  EX(r"$a$ ning qanday qiymatida $a^2x-x==a+1$ tenglama cheksiz ko'p ildizga ega?", [r"$(a^2-1)x==a+1$. Ikkala tomon ham nol bo'lishi kerak.", r"$a+1==0$ dan $a==-1$. Shunda $a^2-1$ ham nolga teng.", r"$a==1$ da esa $0\cdot x==2$ — ildizi yo'q."], r"$-1$"),
  EX(r"$a$ ning qanday qiymatlarida $3x-a==x+6$ tenglamaning ildizi musbat?", [r"$2x==a+6$, $x==\frac{a+6}{2}$.", r"$a+6>0$, demak $a>-6$."], r"$a>-6$", {'a': 4, 'x': 5}),
], [
  Q(r"$a$ ning qanday qiymatida $ax==3x+5$ tenglamaning ildizi yo'q?", r"$3$", [r"$-3$", r"$0$", r"$5$"], r"$(a-3)x==5$. $a==3$ da chap tomon nol, o'ng tomon $5$ — ildiz yo'q.", lambda: only(when1("ax==3x+5", "yo'q"))),
  Q(r"$a$ ning qanday qiymatida $(a-4)x==a^2-16$ tenglama cheksiz ko'p ildizga ega?", r"$4$", [r"$-4$", r"$0$", r"$16$"], r"$a==4$ da ikkala tomon ham nolga teng.", lambda: only(when1("(a-4)x==a^2-16", 'cheksiz'))),
  Q(r"$a$ ning qanday qiymatida $a^2x-4x==a-2$ tenglamaning ildizi yo'q?", r"$-2$", [r"$0$", r"$2$", r"$4$"], r"$(a^2-4)x==a-2$. Koeffitsiyent $2$ va $-2$ da nol. $a==2$ da o'ng tomon ham nol (cheksiz ko'p), $a==-2$ da esa $-4$ — ildiz yo'q.", lambda: only(when1("a^2x-4x==a-2", "yo'q"))),
  Q(r"$ax-4==2x+a$ tenglamaning ildizi $3$ bo'lsa, $a$ ni toping.", r"$5$", [r"$1$", r"$2{,}5$", r"$10$"], r"$x==3$ ni qo'yamiz: $3a-4==6+a$, $2a==10$, $a==5$.", lambda: solve("3x-4==6+x"), {'a': 5, 'x': 3}),
  Q(r"$a$ ning qanday qiymatlarida $5x-a==2x+9$ tenglamaning ildizi musbat?", r"$a>-9$", [r"$a<-9$", r"$a>9$", r"$a<9$"], r"$3x==a+9$. Ildiz musbat bo'lishi uchun $a+9>0$, $a>-9$.", lambda: f"$a>{min(a for a in PAR if solve(f'5x-({a})==2x+9') > 0)-1}$"),
  Q(r"$a$ ning nechta butun qiymatida $ax==10$ tenglamaning ildizi butun son bo'ladi?", r"$8$", [r"$2$", r"$4$", r"$10$"], r"$a$ soni $10$ ning bo'luvchisi bo'lishi kerak: $1$, $2$, $5$, $10$ va ularning manfiylari — $8$ ta.", lambda: F(sum(a != 0 and 10 % a == 0 for a in PAR))),
  Q(r"$ax-b==cx+d$ tenglamadan $x$ ni toping ($a\ne c$).", r"$\frac{b+d}{a-c}$", [r"$\frac{b+d}{a+c}$", r"$\frac{d-b}{a-c}$", r"$\frac{b-d}{a-c}$"], r"$ax-cx==b+d$, $(a-c)x==b+d$, $a-c$ ga bo'lamiz.",
    lambda: tuple(norm((p['b']+p['d'])/(p['a']-p['c'])) for p in POINTS)),
  Q(r"$a$ ning qanday qiymatlarida $2(x-a)==ax+6$ tenglama yagona ildizga ega?", r"$a\ne 2$", [r"$a==2$", r"$a\ne -3$", r"$a\ne 0$"], r"$(2-a)x==2a+6$. Koeffitsiyent nolga teng bo'lmasligi kerak: $a\ne 2$.", lambda: r"$a\ne {}$".format(only(a for a in PAR if kind1("2(x-a)==ax+6", a) != 'bitta'))),
  Q(r"$4x+a==2$ va $2x-1==5$ tenglamalarning ildizi bir xil bo'lsa, $a$ ni toping.", r"$-10$", [r"$-14$", r"$10$", r"$14$"], r"Ikkinchisidan $x==3$. Birinchisiga qo'yamiz: $12+a==2$, $a==-10$.", lambda: 2-4*solve("2x-1==5"), {'x': 3, 'a': -10}),
  Q(r"$a$ ning qanday qiymatida $\frac{x-a}{x-3}==0$ tenglamaning ildizi yo'q?", r"$3$", [r"$-3$", r"$0$", r"$1$"], r"Suratdan $x==a$. U maxrajni nolga aylantirsa, ildiz bo'la olmaydi: $a==3$.", lambda: F(only(a for a in range(-20, 21) if not any(x != 3 and x == a for x in range(-50, 51))))),
])

T46 = topic(46, "Parametrli tenglamalar sistemasi", [
  H("Yechimlar soni"),
  P(r"$a_1x+b_1y==c_1$, $a_2x+b_2y==c_2$ sistemada har tenglama — to'g'ri chiziq. Koeffitsiyentlar nisbati ularning joylashuvini ko'rsatadi:"),
  TB(["Shart", "Chiziqlar", "Yechim"], [
    [r"$\frac{a_1}{a_2}\ne\frac{b_1}{b_2}$", "kesishadi", "yagona"],
    [r"$\frac{a_1}{a_2}==\frac{b_1}{b_2}\ne\frac{c_1}{c_2}$", "parallel", "yo'q"],
    [r"$\frac{a_1}{a_2}==\frac{b_1}{b_2}==\frac{c_1}{c_2}$", "ustma-ust", "cheksiz ko'p"],
  ]),
  P(r"Nol bilan bo'linish xavfi bo'lsa, birinchi shartni $a_1b_2-a_2b_1\ne 0$ deb yozgan ma'qul."),
  W(r"«Yechimi yo'q» shartida faqat $x$ va $y$ koeffitsiyentlarini tenglash yetmaydi: **ozod hadlar nisbati boshqa** ekanini ham tekshiring, aks holda yechim cheksiz ko'p bo'lishi mumkin."),
  H("Boshqa turdagi savollar"),
  L([r"**Juftlik yechim bo'lsa:** uni ikkala tenglamaga qo'yamiz va parametrni topamiz.",
     r"**$x$ va $y$ ga shart qo'yilsa** (musbat, teng, yig'indisi ma'lum): $x$ va $y$ ni parametr orqali ifodalab, shartni yozamiz.",
     r"**Uch to'g'ri chiziq bir nuqtada kesishsa:** ikkitasining kesishish nuqtasini topib, uchinchisiga qo'yamiz."]),
], [
  EX(r"$a$ ning qanday qiymatida $ax+2y==5$, $3x+y==4$ sistemaning yechimi yo'q?", [r"$\frac{a}{3}==\frac{2}{1}$, demak $a==6$.", r"Ozod hadlar nisbati $\frac{5}{4}$, u $2$ ga teng emas — yechim yo'q."], r"$6$", [{'a': 6}, {'x': 1, 'y': 1, 'a': 3}]),
  EX(r"$a$ va $b$ ning qanday qiymatlarida $2x+by==6$, $ax+4y==12$ sistema cheksiz ko'p yechimga ega?", [r"Ozod hadlar nisbati: $\frac{12}{6}=2$.", r"$\frac{a}{2}==2$ va $\frac{4}{b}==2$, demak $a==4$, $b==2$."], r"$a==4$, $b==2$", {'a': 4, 'b': 2, 'x': 1, 'y': 2}),
  EX(r"$(2;1)$ juftlik $ax+y==7$, $x+by==5$ sistemaning yechimi. $a$ va $b$ ni toping.", [r"$2a+1==7$, $a==3$.", r"$2+b==5$, $b==3$."], r"$a==3$, $b==3$", {'a': 3, 'b': 3, 'x': 2, 'y': 1}),
  EX(r"$a$ ning qanday qiymatlarida $x+y==a$, $x-y==4$ sistemada $x$ ham, $y$ ham musbat?", [r"Qo'shamiz va ayiramiz: $x==\frac{a+4}{2}$, $y==\frac{a-4}{2}$.", r"$a+4>0$ va $a-4>0$ bo'lishi kerak. Ikkalasi birga: $a>4$."], r"$a>4$", {'a': 10, 'x': 7, 'y': 3}),
], [
  Q(r"$a$ ning qanday qiymatida $ax+6y==4$, $x+2y==3$ sistemaning yechimi yo'q?", r"$3$", [r"$-3$", r"$2$", r"$\frac{4}{3}$"], r"$\frac{a}{1}==\frac{6}{2}$, $a==3$. Ozod hadlar nisbati $\frac{4}{3}$ — boshqa.", lambda: only(when2("ax+6y==4", "x+2y==3", "yo'q"))),
  Q(r"$a$ ning qanday qiymatida $2x-3y==a$, $4x-6y==10$ sistema cheksiz ko'p yechimga ega?", r"$5$", [r"$2$", r"$10$", r"$20$"], r"Koeffitsiyentlar $2$ marta farq qiladi, ozod hadlar ham shunday bo'lishi kerak: $10:2=5$.", lambda: only(when2("2x-3y==a", "4x-6y==10", 'cheksiz'))),
  Q(r"$a$ ning qanday qiymatlarida $ax+2y==3$, $6x+4y==1$ sistema yagona yechimga ega?", r"$a\ne 3$", [r"$a==3$", r"$a\ne 6$", r"$a\ne 12$"], r"$\frac{a}{6}\ne\frac{2}{4}$, demak $a\ne 3$.", lambda: r"$a\ne {}$".format(only(a for a in PAR if kind2("ax+2y==3", "6x+4y==1", a) != 'bitta'))),
  Q(r"$(3;-1)$ juftlik $2x+ay==4$ tenglamaning yechimi bo'lsa, $a$ ni toping.", r"$2$", [r"$-10$", r"$-2$", r"$10$"], r"$6-a==4$, $a==2$.", lambda: solve("6-x==4"), {'a': 2, 'x': 3, 'y': -1}),
  Q(r"$x+2y==a$, $2x+y==9$ sistemada $x==y$ bo'lsa, $a$ ni toping.", r"$9$", [r"$3$", r"$6$", r"$18$"], r"$3x==9$, $x==3$, $y==3$. $a==3+2\cdot 3$, ya'ni $9$.", lambda: only(F(a) for a in PAR for s in [sys2(f"x+2y==({a})", "2x+y==9")] if s[0] == s[1]), {'x': 3, 'y': 3, 'a': 9}),
  Q(r"$x+y==a$, $x-y==2$, $xy==15$ bo'lsa, $a$ ning musbat qiymatini toping.", r"$8$", [r"$6$", r"$16$", r"$17$"], r"$x==y+2$: $y(y+2)==15$, $y==3$ (musbat hol), $x==5$. Demak $a==8$.", lambda: only(F(x+y) for x in PAR for y in PAR if x-y == 2 and x*y == 15 and x+y > 0), {'x': 5, 'y': 3, 'a': 8}),
  Q(r"$a$ ning qanday qiymatida $ax+4y==2$, $x+ay==1$ sistemaning yechimi yo'q?", r"$-2$", [r"$0$", r"$2$", r"$4$"], r"$a^2==4$ dan $a==2$ yoki $a==-2$. $a==2$ da tenglamalar bir xil — cheksiz ko'p yechim. $a==-2$ da yechim yo'q.", lambda: only(when2("ax+4y==2", "x+ay==1", "yo'q")), [{'a': 2}, {'a': -2}, {'a': 2, 'x': 1, 'y': 0}]),
  Q(r"$y==x+1$, $y==2x-1$ va $y==ax+7$ to'g'ri chiziqlar bir nuqtada kesishadi. $a$ ni toping.", r"$-2$", [r"$-4$", r"$2$", r"$5$"], r"$x+1==2x-1$ dan $x==2$, $y==3$. $3==2a+7$, $a==-2$.", lambda: (lambda s: (s[1]-7)/s[0])(sys2("y==x+1", "y==2x-1")), {'x': 2, 'y': 3, 'a': -2}),
  Q(r"$3x+2y==a+4$, $2x+3y==a$ sistemada $x+y==4$ bo'lsa, $a$ ni toping.", r"$8$", [r"$4$", r"$10$", r"$16$"], r"Qo'shamiz: $5(x+y)==2a+4$, $20==2a+4$, $a==8$.", lambda: only(F(a) for a in PAR if sum(sys2(f"3x+2y==({a})+4", f"2x+3y==({a})")) == 4), {'x': 4, 'y': 0, 'a': 8}),
  Q(r"$a$ ning qanday qiymatida $y==x^2$, $y==2x+a$ sistema yagona yechimga ega?", r"$-1$", [r"$0$", r"$1$", r"$4$"], r"$x^2-2x-a==0$ ning diskriminanti nol bo'lishi kerak: $4+4a==0$, $a==-1$.", lambda: only(F(a) for a in PAR if len(quad(f"x^2==2x+({a})")) == 1), {'a': -1, 'x': 1, 'y': 1}),
])

T47 = topic(47, "Harakatga doir matnli masalalar", [
  H("Asosiy formula"),
  FM(r"S==v\cdot t, \qquad v==\frac{S}{t}, \qquad t==\frac{S}{v}"),
  W(r"Birliklarni bir xil qiling. $1$ m/s — $3{,}6$ km/soat: m/s ni km/soatga aylantirish uchun $3{,}6$ ga ko'paytiramiz, teskarisi uchun bo'lamiz."),
  H("Ikki jism harakati"),
  TB(["Harakat", "O'zaro tezlik"], [
    ["Bir-biriga qarab yoki qarama-qarshi tomonga", r"$v_1+v_2$"],
    ["Biri ikkinchisining ortidan", r"$v_1-v_2$"],
    ["Oqim bo'ylab", "o'z tezligi + oqim tezligi"],
    ["Oqimga qarshi", "o'z tezligi − oqim tezligi"],
  ]),
  P("Aylana yo'lda bir tomonga yurganlar har uchrashganda tezroq yurgani **bitta aylanaga** ko'p yo'l bosgan bo'ladi."),
  H("O'rtacha tezlik"),
  P(r"O'rtacha tezlik — **butun yo'l** bo'linadi **butun vaqtga**. Yo'lning teng ikki yarmi $v_1$ va $v_2$ tezlikda o'tilsa:"),
  FM(r"v==\frac{2v_1v_2}{v_1+v_2}"),
  W("O'rtacha tezlikni tezliklarning o'rta arifmetigi deb hisoblamang — bu faqat **vaqtlar** teng bo'lganda to'g'ri."),
  H("Poyezd va ko'prik"),
  P("Poyezd ustun yonidan o'tishda **o'z uzunligiga**, ko'prikdan o'tishda **ko'prik + o'z uzunligiga** teng yo'l bosadi."),
], [
  EX(r"Oralari $300$ km bo'lgan ikki shahardan bir vaqtda bir-biriga qarab $70$ va $80$ km/soat tezlikda ikki mashina chiqdi. Necha soatda uchrashadi?", [r"O'zaro tezlik: $70+80=150$.", r"$300:150=2$."], r"$2$ soat"),
  EX(r"Kemaning o'z tezligi $18$ km/soat, oqimniki $2$ km/soat. U oqim bo'ylab $40$ km va oqimga qarshi $32$ km ni necha soatda o'tadi?", [r"Oqim bo'ylab: $40:(18+2)=2$.", r"Oqimga qarshi: $32:(18-2)=2$.", r"$2+2=4$."], r"$4$ soat"),
  EX(r"Avtobus shaharga $60$ km/soat, qaytishda $40$ km/soat tezlik bilan yurdi. O'rtacha tezligini toping.", [r"Yo'llar teng, formulani qo'llaymiz: $\frac{2\cdot 60\cdot 40}{60+40}=48$."], r"$48$ km/soat"),
  EX(r"Uzunligi $150$ m poyezd $72$ km/soat tezlik bilan $450$ m li ko'prikdan necha sekundda o'tadi?", [r"$72:3{,}6=20$ m/s.", r"Yo'l: $450+150=600$ m.", r"$600:20=30$."], r"$30$ sekund"),
], [
  Q(r"$54$ km/soat necha m/s ga teng?", r"$15$", [r"$5{,}4$", r"$18$", r"$194{,}4$"], r"$54:3{,}6=15$.", lambda: F(54*1000, 3600)),
  Q(r"Mashina $3$ soatda $240$ km yurdi. Shu tezlikda $5$ soatda necha km yuradi?", r"$400$", [r"$320$", r"$360$", r"$480$"], r"Tezligi $240:3=80$ km/soat; $80\cdot 5=400$.", lambda: F(240, 3)*5),
  Q(r"Piyoda $5$ km/soat tezlik bilan yo'lga chiqdi. $2$ soatdan keyin ortidan $15$ km/soat tezlik bilan velosipedchi chiqdi. U piyodani necha soatda quvib yetadi?", r"$1$", [r"$0{,}5$", r"$1{,}5$", r"$2$"], r"Piyoda $5\cdot 2=10$ km ketib qolgan. O'zaro tezlik $15-5=10$; $10:10=1$.", lambda: solve("15x==5(x+2)"), {'x': 1}),
  Q(r"Qayiq $24$ km ni oqim bo'ylab $2$ soatda, oqimga qarshi $3$ soatda o'tdi. Oqim tezligini toping (km/soat).", r"$2$", [r"$1$", r"$4$", r"$10$"], r"Tezliklar $24:2=12$ va $24:3=8$. Oqim: $\frac{12-8}{2}=2$.", lambda: sys2("2(x+y)==24", "3(x-y)==24")[1]),
  Q(r"Mashina $2$ soat $70$ km/soat, keyin $3$ soat $60$ km/soat tezlik bilan yurdi. O'rtacha tezligini toping (km/soat).", r"$64$", [r"$62$", r"$65$", r"$66$"], r"Butun yo'l $2\cdot 70+3\cdot 60=320$ km, vaqt $5$ soat: $320:5=64$.", lambda: F(2*70+3*60, 5)),
  Q(r"Bir joydan qarama-qarshi tomonga ikki mashina $60$ va $75$ km/soat tezlik bilan chiqdi. $3$ soatdan keyin ular orasidagi masofa necha km?", r"$405$", [r"$45$", r"$390$", r"$450$"], r"$(60+75)\cdot 3=405$.", lambda: F(3*60+3*75)),
  Q(r"Poyezd $90$ km/soat tezlik bilan ustun yonidan $10$ sekundda o'tdi. Poyezd uzunligi necha metr?", r"$250$", [r"$150$", r"$225$", r"$900$"], r"$90:3{,}6=25$ m/s; $25\cdot 10=250$.", lambda: F(90000, 3600)*10),
  Q(r"Mashina $120$ km yo'lni tezligini $10$ km/soatga oshirsa, $1$ soat oldin bosib o'tadi. Uning tezligini toping (km/soat).", r"$30$", [r"$20$", r"$40$", r"$60$"], r"$\frac{120}{x}-\frac{120}{x+10}==1$, $x^2+10x-1200==0$, musbat ildizi $x==30$.", lambda: only(F(x) for x in range(1, 500) if F(120, x)-F(120, x+10) == 1), {'x': 30}),
  Q(r"Kema oqim bo'ylab $60$ km va orqaga $60$ km ni jami $8$ soatda o'tdi. Oqim tezligi $4$ km/soat. Kemaning o'z tezligini toping (km/soat).", r"$16$", [r"$12$", r"$15$", r"$20$"], r"$\frac{60}{x+4}+\frac{60}{x-4}==8$, $x^2-15x-16==0$, musbat ildizi $x==16$.", lambda: only(F(x) for x in range(5, 500) if F(60, x+4)+F(60, x-4) == 8), {'x': 16}),
  Q(r"$400$ m li aylana yo'lda ikki yuguruvchi bir joydan bir tomonga $5$ m/s va $3$ m/s tezlik bilan yugurdi. Tezrog'i ikkinchisini birinchi marta necha sekundda quvib yetadi?", r"$200$", [r"$50$", r"$80$", r"$400$"], r"O'zaro tezlik $5-3=2$ m/s; farq bitta aylana: $400:2=200$.", lambda: F(min(t for t in range(1, 2000) if (5*t-3*t) % 400 == 0))),
])

T48 = topic(48, "Ishga oid masalalar", [
  H("Unumdorlik"),
  P(r"Butun ishni $1$ deb olamiz. Ishni $a$ kunda tugatadigan ishchi bir kunda ishning $\frac{1}{a}$ qismini bajaradi — bu uning **unumdorligi**."),
  H("Birgalikda ishlash"),
  P(r"Birga ishlaganda **unumdorliklar qo'shiladi**, kunlar emas. $t$ — birgalikdagi vaqt bo'lsa:"),
  FM(r"\frac{1}{a}+\frac{1}{b}==\frac{1}{t}, \qquad t==\frac{ab}{a+b}"),
  P(r"To'ldiruvchi va bo'shatuvchi quvurlar birga ochiq bo'lsa, unumdorliklar **ayriladi**: $\frac{1}{a}-\frac{1}{b}$."),
  W(r"Tekshiruv: birgalikdagi vaqt har birining yakka vaqtidan **kichik** chiqishi kerak. $6$ va $3$ soat uchun javob $4{,}5$ soat bo'la olmaydi."),
  H("Ishchi-kunlar"),
  P(r"Ishchilar bir xil unumdorlikda bo'lsa, ish hajmini **ishchi-kun** bilan o'lchash qulay: $12$ ishchi $10$ kunda $12\cdot 10=120$ ishchi-kun ish bajaradi. Ishchilar soni o'zgarsa, qolgan hajmni yangi songa bo'lamiz."),
  H("Unumdorlik va vaqt"),
  P(r"Unumdorlik $k$ marta oshsa, vaqt $k$ marta kamayadi. Unumdorlik $25\%$ ga, ya'ni $1{,}25$ marta oshsa, vaqtning $1:1{,}25=80\%$ i ketadi."),
], [
  EX(r"Bir quvur hovuzni $6$ soatda, ikkinchisi $3$ soatda to'ldiradi. Birga necha soatda to'ldiradi?", [r"Bir soatda: $\frac{1}{6}+\frac{1}{3}=\frac{1}{2}$ qism.", r"Butun hovuz: $1:\frac{1}{2}=2$."], r"$2$ soat"),
  EX(r"Quvur hovuzni $4$ soatda to'ldiradi, boshqasi $6$ soatda bo'shatadi. Ikkalasi ochiq bo'lsa, bo'sh hovuz necha soatda to'ladi?", [r"$\frac{1}{4}-\frac{1}{6}=\frac{1}{12}$.", r"Bir soatda $\frac{1}{12}$ qism to'ladi, demak $12$ soat kerak."], r"$12$ soat"),
  EX(r"Ikki usta ishni birga $6$ kunda tugatadi. Birinchisi yolg'iz $10$ kunda tugatsa, ikkinchisi necha kunda tugatadi?", [r"$\frac{1}{6}-\frac{1}{10}=\frac{1}{15}$ — ikkinchi ustaning unumdorligi."], r"$15$ kun"),
  EX(r"$12$ ishchi ishni $10$ kunda tugatishi kerak edi. $4$ kundan keyin $4$ ishchi ketdi. Qolgan ish necha kunda tugaydi?", [r"Jami $12\cdot 10=120$ ishchi-kun, bajarilgani $12\cdot 4=48$.", r"Qolgani $120-48=72$, ishchilar $12-4=8$.", r"$72:8=9$."], r"$9$ kun"),
], [
  Q(r"Bir ishchi ishni $10$ kunda, ikkinchisi $15$ kunda bajaradi. Birga necha kunda bajaradi?", r"$6$", [r"$5$", r"$12{,}5$", r"$25$"], r"$\frac{1}{10}+\frac{1}{15}=\frac{1}{6}$.", lambda: 1/(F(1, 10)+F(1, 15))),
  Q(r"Quvur hovuzni $3$ soatda to'ldiradi, ikkinchisi $5$ soatda bo'shatadi. Ikkalasi ochiq bo'lsa, hovuz necha soatda to'ladi?", r"$7{,}5$", [r"$2$", r"$4$", r"$8$"], r"$\frac{1}{3}-\frac{1}{5}=\frac{2}{15}$; $1:\frac{2}{15}=7{,}5$.", lambda: 1/(F(1, 3)-F(1, 5))),
  Q(r"Ikki traktor dalani birga $8$ soatda haydaydi. Birinchisi yolg'iz $12$ soatda haydasa, ikkinchisi necha soatda haydaydi?", r"$24$", [r"$4$", r"$16$", r"$20$"], r"$\frac{1}{8}-\frac{1}{12}=\frac{1}{24}$.", lambda: 1/(F(1, 8)-F(1, 12))),
  Q(r"Uch quvur hovuzni alohida $6$, $10$ va $15$ soatda to'ldiradi. Birga necha soatda to'ldiradi?", r"$3$", [r"$2$", r"$5$", r"$31$"], r"$\frac{1}{6}+\frac{1}{10}+\frac{1}{15}=\frac{1}{3}$.", lambda: 1/(F(1, 6)+F(1, 10)+F(1, 15))),
  Q(r"$15$ ishchi ishni $8$ kunda tugatadi. $20$ ishchi necha kunda tugatadi?", r"$6$", [r"$5$", r"$7$", r"$10\frac{2}{3}$"], r"$15\cdot 8=120$ ishchi-kun; $120:20=6$.", lambda: F(15*8, 20)),
  Q(r"Birinchi usta ishni $12$ kunda, ikkinchisi $18$ kunda bajaradi. Birinchi usta $2$ kun yolg'iz ishladi, so'ng ikkinchisi qo'shildi. Birga necha kun ishlashdi?", r"$6$", [r"$5$", r"$7{,}2$", r"$8$"], r"Qolgan ish: $1-\frac{2}{12}=\frac{5}{6}$. Birgalikda kuniga $\frac{1}{12}+\frac{1}{18}=\frac{5}{36}$; $\frac{5}{6}:\frac{5}{36}=6$.", lambda: (1-F(2, 12))/(F(1, 12)+F(1, 18))),
  Q(r"Ikki brigada ishni birga $6$ kunda tugatadi. Birinchisi yolg'iz ishlasa, ikkinchisidan $5$ kun tez tugatadi. Birinchi brigada yolg'iz necha kunda tugatadi?", r"$10$", [r"$8$", r"$12$", r"$15$"], r"$\frac{1}{x}+\frac{1}{x+5}==\frac{1}{6}$, $x^2-7x-30==0$, musbat ildizi $x==10$.", lambda: only(F(x) for x in range(1, 500) if F(1, x)+F(1, x+5) == F(1, 6)), {'x': 10}),
  Q(r"$4$ ta traktor $3$ kunda $120$ ga yer haydaydi. $6$ ta traktor $5$ kunda necha ga haydaydi?", r"$300$", [r"$180$", r"$200$", r"$360$"], r"Bitta traktor kuniga $120:(4\cdot 3)=10$ ga; $10\cdot 6\cdot 5=300$.", lambda: F(120, 12)*30),
  Q(r"Ishchining unumdorligi $25\%$ ga oshdi. Shu ishga ketadigan vaqt necha foizga kamayadi?", r"$20\%$", [r"$15\%$", r"$25\%$", r"$75\%$"], r"Vaqt $1:1{,}25=0{,}8$ qismiga teng bo'ladi, ya'ni $20\%$ ga kamayadi.", lambda: 1-1/F(5, 4)),
  Q(r"Birinchi usta ishning uchdan birini $4$ kunda bajardi, qolganini ikkinchi usta $10$ kunda tugatdi. Birga ishlasa, butun ishni necha kunda bajarishadi?", r"$6\frac{2}{3}$", [r"$5\frac{1}{3}$", r"$7$", r"$13\frac{1}{2}$"], r"Birinchi usta yolg'iz $4\cdot 3=12$ kunda, ikkinchisi $10:\frac{2}{3}=15$ kunda bajaradi. $\frac{12\cdot 15}{12+15}=6\frac{2}{3}$.", lambda: 1/(F(1, 3)/4+F(2, 3)/10)),
])

TOPICS = [T44, T45, T46, T47, T48]
