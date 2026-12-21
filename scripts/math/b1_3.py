# 1-bo'lim, 12–20-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

def coef(s, k, deg):
    """x bo'yicha ko'phadning x^k oldidagi koeffitsiyenti (Lagranj interpolyatsiyasi, aniq)."""
    out = F(0)
    for i in range(deg + 1):
        poly, den = [F(1)], F(1)
        for j in range(deg + 1):
            if j == i: continue
            poly = [(poly[t-1] if t else 0) - j * (poly[t] if t < len(poly) else 0) for t in range(len(poly) + 1)]
            den *= i - j
        out += value(s, {'x': F(i)}) * poly[k] / den
    return out

T12 = topic(12, "Ko'phadlarning yig'indisi va ayirmasi", [
  H("Ko'phad"),
  P(r"Birhadlar yig'indisi — **ko'phad**, birhadlarning har biri — uning **hadi**. $3x^2-5x+1$ ning hadlari: $3x^2$, $-5x$ va $1$ (ishorasi bilan birga)."),
  P(r"**Standart shakl**: har bir had standart shaklda va o'xshash hadlar ixchamlangan. **Ko'phadning darajasi** — hadlari darajalarining eng kattasi: $x^3y-2x^2+5$ ning darajasi $4$."),
  P(r"Hadlarni ko'rsatkich kamayish tartibida yozish qulay: $4x^3-x^2+7$."),
  H("Qo'shish"),
  P("Qavslar ochiladi, ishoralar o'zgarmaydi, o'xshash hadlar ixchamlanadi."),
  FM(r"(2x^2-3x)+(x^2+5x-1)=3x^2+2x-1"),
  H("Ayirish"),
  P("Ayiriluvchi ko'phadning **har bir** hadi ishorasi almashtiriladi, keyin ixchamlanadi."),
  FM(r"(2x^2-3x)-(x^2+5x-1)=2x^2-3x-x^2-5x+1=x^2-8x+1"),
  W("Eng ko'p xato: ayirishda faqat birinchi had ishorasini almashtirish. Qavs ichidagi hamma ishora almashadi."),
  P(r"Noma'lum ko'phadni topish sonlardagidek: $M+B==C$ bo'lsa, $M==C-B$; $M-B==C$ bo'lsa, $M==C+B$."),
], [
  EX(r"Yig'indini toping: $(3x^2-5x+1)+(x^2+2x-4)$", [r"$3x^2-5x+1+x^2+2x-4$.", r"$3x^2+x^2=4x^2$, $-5x+2x=-3x$, $1-4=-3$."], r"$4x^2-3x-3$"),
  EX(r"Ayirmani toping: $(2a^2-ab+b^2)-(a^2+3ab-b^2)$", [r"$2a^2-ab+b^2-a^2-3ab+b^2$.", r"$2a^2-ab+b^2-a^2-3ab+b^2=a^2-4ab+2b^2$."], r"$a^2-4ab+2b^2$"),
  EX(r"Soddalashtiring: $(5x^3-2x)-(x^3-4x^2)+(3x-7)$", [r"$5x^3-2x-x^3+4x^2+3x-7$.", r"$5x^3-2x-x^3+4x^2+3x-7=4x^3+4x^2+x-7$."], r"$4x^3+4x^2+x-7$"),
  EX(r"$M-(2x^2-3x)==x^2+x+1$ bo'lsa, $M$ ko'phadni toping.", [r"$M==x^2+x+1+(2x^2-3x)$.", r"$x^2+x+1+2x^2-3x=3x^2-2x+1$."], r"$3x^2-2x+1$"),
], [
  Q(r"Yig'indini toping: $(4x^2-3x)+(x^2+7x-2)$", r"$5x^2+4x-2$", [r"$4x^2+4x-2$", r"$5x^2-4x-2$", r"$5x^2+10x-2$"], r"$4x^2+x^2=5x^2$, $-3x+7x=4x$.", lambda: E("(4x^2-3x)+(x^2+7x-2)")),
  Q(r"Ayirmani toping: $(6a-5b)-(2a-8b)$", r"$4a+3b$", [r"$4a-13b$", r"$4a-3b$", r"$8a+3b$"], r"$6a-5b-2a+8b=4a+3b$.", lambda: E("(6a-5b)-(2a-8b)")),
  Q(r"Ayirmani toping: $(x^3-2x^2+5)-(x^3+x^2-5)$", r"$-3x^2+10$", [r"$-3x^2$", r"$-x^2$", r"$-x^2+10$"], r"$x^3-2x^2+5-x^3-x^2+5=-3x^2+10$.", lambda: E("(x^3-2x^2+5)-(x^3+x^2-5)")),
  Q(r"$3x^4y-2x^3y^3+7y^5$ ko'phadning darajasini toping.", r"$6$", [r"$4$", r"$5$", r"$16$"], r"Hadlar darajalari: $4+1=5$, $3+3=6$ va $5$. Eng kattasi $6$.", lambda: max(4+1, 3+3, 5)),
  Q(r"Standart shaklga keltiring: $3a\cdot 2a-5a^2+4a-a$", r"$a^2+3a$", [r"$a^2-3a$", r"$a^2+5a$", r"$11a^2+3a$"], r"$6a^2-5a^2+4a-a=a^2+3a$.", lambda: E(r"3a\cdot 2a-5a^2+4a-a")),
  Q(r"$P==2x^2-x$ va $Q==x^2+3x-1$ bo'lsa, $P-2Q$ ni toping.", r"$-7x+2$", [r"$-7x-2$", r"$-4x+1$", r"$5x+2$"], r"$2x^2-x-2(x^2+3x-1)=2x^2-x-2x^2-6x+2=-7x+2$.", lambda: E("(2x^2-x)-2(x^2+3x-1)")),
  Q(r"$A+(3x-2y)==5x+y$ bo'lsa, $A$ ko'phadni toping.", r"$2x+3y$", [r"$2x-3y$", r"$2x-y$", r"$8x-y$"], r"$5x+y-(3x-2y)=5x+y-3x+2y=2x+3y$.", lambda: E("5x+y-(3x-2y)")),
  Q(r"$x==-3$ bo'lganda $(7x^2-4x+1)-(5x^2-4x-3)$ ning qiymatini toping.", r"$22$", [r"$-14$", r"$14$", r"$18$"], r"$7x^2-4x+1-5x^2+4x+3=2x^2+4$. $2\cdot(-3)^2+4=22$.", lambda: value("(7x^2-4x+1)-(5x^2-4x-3)", {'x': F(-3)}), {'x': F(-3)}),
  Q(r"$a$ ning qanday qiymatida $(x^2+ax-3)+(2x^2-5x+1)$ yig'indida $x$ li (birinchi darajali) had qatnashmaydi?", r"$5$", [r"$-5$", r"$0$", r"$3$"], r"$x$ ning koeffitsiyenti $a-5$. U nolga teng bo'lishi kerak: $a-5==0$, $a==5$.", lambda: only(a for a in range(-9, 10) if coef(f"(x^2+({a})x-3)+(2x^2-5x+1)", 1, 2) == 0), {'a': F(5)}),
  Q(r"Uchburchakning tomonlari $x+2$, $2x-1$ va $3x-4$ ga teng. Uning perimetrini toping.", r"$6x-3$", [r"$5x-3$", r"$6x-7$", r"$6x+3$"], r"$x+2+2x-1+3x-4=6x-3$.", lambda: E("(x+2)+(2x-1)+(3x-4)")),
])

T13 = topic(13, "Ko'phad bilan birhadning ko'paytmasi", [
  H("Asosiy qoida"),
  P("Birhadni ko'phadga ko'paytirish uchun uni ko'phadning **har bir hadiga** ko'paytirib, natijalar qo'shiladi:"),
  FM(r"a(b+c-d)=ab+ac-ad"),
  P(r"Har bir ko'paytmada: koeffitsiyentlar ko'paytiriladi, bir xil harflarning ko'rsatkichlari qo'shiladi: $2x^2(3x-5)=6x^3-10x^2$."),
  W(r"Oldida minus turgan birhad hamma ishorani almashtiradi: $-3x(x-2)=-3x^2+6x$."),
  H("Ko'phadni birhadga bo'lish"),
  P("Ko'phadning har bir hadi shu birhadga bo'linadi:"),
  FM(r"(6a^3-9a^2):(3a)=2a^2-3a"),
  H("Tenglamalarda qo'llash"),
  P(r"Qavslar ochilgach, $x^2$ li hadlar ko'pincha qisqarib ketadi va chiziqli tenglama qoladi. Masalan, $x(x+3)-x^2==12$ tenglama $3x==12$ ga keladi."),
], [
  EX(r"Ko'paytiring: $3a(2a-5b)$", [r"$3a\cdot 2a=6a^2$ va $3a\cdot(-5b)=-15ab$."], r"$6a^2-15ab$"),
  EX(r"Ko'paytiring: $-2x^2(x^2-3x+4)$", [r"$-2x^2\cdot x^2=-2x^4$.", r"$-2x^2\cdot(-3x)=6x^3$.", r"$-2x^2\cdot 4=-8x^2$."], r"$-2x^4+6x^3-8x^2$"),
  EX(r"Bo'ling: $(12a^3b-8a^2b^2):(4a^2b)$", [r"$(12a^3b):(4a^2b)=3a$.", r"$(8a^2b^2):(4a^2b)=2b$.", r"$(12a^3b-8a^2b^2):(4a^2b)=3a-2b$."], r"$3a-2b$"),
  EX(r"Tenglamani yeching: $2x(3x-1)-6x(x-2)==20$", [r"Qavslarni ochamiz: $6x^2-2x-6x^2+12x==20$.", r"$10x==20$, demak $x==2$."], r"$x==2$", {'x': F(2)}),
], [
  Q(r"Ko'paytiring: $4x(3x-2)$", r"$12x^2-8x$", [r"$7x^2-8x$", r"$12x^2-2$", r"$12x^2+8x$"], r"$4x\cdot 3x=12x^2$, $4x\cdot(-2)=-8x$.", lambda: E("4x(3x-2)")),
  Q(r"Ko'paytiring: $-5a(a-2b)$", r"$-5a^2+10ab$", [r"$-5a^2-10ab$", r"$-5a^2-2b$", r"$5a^2+10ab$"], r"$-5a\cdot a=-5a^2$, $-5a\cdot(-2b)=10ab$.", lambda: E("-5a(a-2b)")),
  Q(r"Ko'paytiring: $\frac{1}{2}x(4x^2-6x+8)$", r"$2x^3-3x^2+4x$", [r"$2x^2-3x+4$", r"$2x^3-3x+4$", r"$2x^3-6x^2+4x$"], r"Har bir had $\frac{1}{2}x$ ga ko'paytiriladi: $2x^3$, $-3x^2$ va $4x$.", lambda: E(r"\frac{1}{2}x(4x^2-6x+8)")),
  Q(r"Bo'ling: $(15x^4-10x^3):(5x^2)$", r"$3x^2-2x$", [r"$3x^2-2$", r"$3x^2-10x^3$", r"$3x^6-2x^5$"], r"$(15x^4):(5x^2)=3x^2$, $(10x^3):(5x^2)=2x$.", lambda: E("(15x^4-10x^3):(5x^2)")),
  Q(r"Soddalashtiring: $2a(a-3)-a(2a+5)$", r"$-11a$", [r"$-a$", r"$4a^2-11a$", r"$11a$"], r"$2a^2-6a-2a^2-5a=-11a$.", lambda: E("2a(a-3)-a(2a+5)")),
  Q(r"Tenglamani yeching: $x(x-4)-x(x+2)==18$", r"$-3$", [r"$-9$", r"$3$", r"$9$"], r"$x^2-4x-x^2-2x==18$, $-6x==18$, $x==-3$.", lambda: solve("x(x-4)-x(x+2)==18"), {'x': F(-3)}),
  Q(r"$x==2$, $y==-\frac{1}{3}$ bo'lganda $3x(x-2y)-3x(x-y)$ ning qiymatini toping.", r"$2$", [r"$-6$", r"$-2$", r"$6$"], r"$3x^2-6xy-3x^2+3xy=-3xy$. $-3\cdot 2\cdot\left(-\frac{1}{3}\right)=2$.", lambda: value("3x(x-2y)-3x(x-y)", {'x': F(2), 'y': F(-1, 3)}), {'x': F(2), 'y': F(-1, 3)}),
  Q(r"Soddalashtiring: $x^2(x-1)-x(x^2-3x)$", r"$2x^2$", [r"$-4x^2$", r"$2x^3+2x^2$", r"$4x^2$"], r"$x^3-x^2-x^3+3x^2=2x^2$.", lambda: E("x^2(x-1)-x(x^2-3x)")),
  Q(r"To'g'ri to'rtburchakning tomonlari $2a$ va $3a+b$ ga teng. Uning yuzini toping.", r"$6a^2+2ab$", [r"$5a^2+2ab$", r"$6a^2+b$", r"$10a+2b$"], r"$2a(3a+b)=6a^2+2ab$. ($10a+2b$ — perimetr.)", lambda: E("2a(3a+b)")),
  Q(r"$3x(x+k)==3x^2-12x$ tenglik $x$ ning istalgan qiymatida bajarilsa, $k$ ni toping.", r"$-4$", [r"$-36$", r"$-12$", r"$4$"], r"$3x^2+3kx$ da $3k==-12$, demak $k==-4$.", lambda: only(k for k in range(-40, 41) if E(f"3x(x+({k}))") == E("3x^2-12x")), {'k': F(-4)}),
])

T14 = topic(14, "Ko'phadni ko'paytuvchilarga ajratish", [
  H("Bu nima uchun kerak"),
  P(r"**Ko'paytuvchilarga ajratish** — ko'phadni ko'paytma ko'rinishida yozish: $x^2-7x=x(x-7)$. Kasrlarni qisqartirish, tenglama yechish va tez hisoblash shunga tayanadi."),
  H("1-usul. Umumiy ko'paytuvchini qavsdan chiqarish"),
  P(r"Koeffitsiyentlarning EKUB ini va hamma hadda bor harflarni **eng kichik** ko'rsatkichi bilan qavsdan chiqaramiz. $12a^3b-18a^2b^2$ da bu $6a^2b$:"),
  FM(r"12a^3b-18a^2b^2=6a^2b(2a-3b)"),
  W(r"Had to'liq chiqib ketsa, uning o'rnida $1$ qoladi: $5x^2+5x=5x(x+1)$, $5x\cdot x$ emas."),
  P(r"Umumiy ko'paytuvchi qavs ham bo'lishi mumkin: $a(x-y)+b(x-y)=(x-y)(a+b)$. Qavslar faqat ishorasi bilan farq qilsa: $b-a=-(a-b)$."),
  H("2-usul. Guruhlash"),
  P("Hadlarni shunday juftlaymizki, har juftdan ko'paytuvchi chiqarilgach, qavslarda bir xil ifoda qolsin:"),
  FM(r"ax+ay+3x+3y=a(x+y)+3(x+y)=(x+y)(a+3)"),
  H("Ko'paytma nolga teng bo'lsa"),
  P(r"Ko'paytuvchilardan **kamida bittasi** nolga teng. Shuning uchun $x(x-7)==0$ tenglamadan $x==0$ yoki $x==7$ kelib chiqadi."),
  W(r"Tenglamani $x$ ga bo'lib yubormang: $x^2==7x$ da $x$ ga bo'lsangiz, $0$ ildizi yo'qoladi."),
], [
  EX(r"Ko'paytuvchilarga ajrating: $12a^3b-18a^2b^2$", [r"Umumiy ko'paytuvchi: $6a^2b$.", r"$(12a^3b):(6a^2b)=2a$ va $(18a^2b^2):(6a^2b)=3b$."], r"$6a^2b(2a-3b)$"),
  EX(r"Ko'paytuvchilarga ajrating: $x(a-b)+3(b-a)$", [r"$b-a=-(a-b)$, shuning uchun $x(a-b)+3(b-a)=x(a-b)-3(a-b)$.", r"Umumiy qavsni chiqaramiz: $x(a-b)-3(a-b)=(a-b)(x-3)$."], r"$(a-b)(x-3)$"),
  EX(r"Ko'paytuvchilarga ajrating: $xy-5x+2y-10$", [r"Guruhlaymiz: $(xy-5x)+(2y-10)=x(y-5)+2(y-5)$.", r"$x(y-5)+2(y-5)=(y-5)(x+2)$."], r"$(y-5)(x+2)$"),
  EX(r"Tenglamani yeching: $x^2-7x==0$", [r"$x(x-7)==0$.", r"$x==0$ yoki $x-7==0$, ya'ni $x==7$."], r"$x==0$ va $x==7$", [{'x': F(0)}, {'x': F(7)}]),
], [
  Q(r"Ko'paytuvchilarga ajrating: $15x^2-10x$", r"$5x(3x-2)$", [r"$5(3x^2-2)$", r"$5x(3x-10)$", r"$5x(3x+2)$"], r"$5x\cdot 3x=15x^2$, $5x\cdot 2=10x$.", lambda: E("15x^2-10x")),
  Q(r"Ko'paytuvchilarga ajrating: $8a^2b-12ab^2$", r"$4ab(2a-3b)$", [r"$4a(2ab-3b)$", r"$4ab(2a+3b)$", r"$4ab(4a-3b)$"], r"Umumiy ko'paytuvchi $4ab$: $4ab\cdot 2a=8a^2b$, $4ab\cdot 3b=12ab^2$.", lambda: E("8a^2b-12ab^2")),
  Q(r"Ko'paytuvchilarga ajrating: $a(m-n)-b(m-n)$", r"$(m-n)(a-b)$", [r"$(m-n)(a+b)$", r"$(m-n)(b-a)$", r"$(m+n)(a-b)$"], r"Umumiy qavs $m-n$ chiqariladi, qoladi: $a-b$.", lambda: E("a(m-n)-b(m-n)")),
  Q(r"Ko'paytuvchilarga ajrating: $5(x-y)-a(y-x)$", r"$(x-y)(5+a)$", [r"$(x-y)(5-a)$", r"$(x+y)(5-a)$", r"$(y-x)(5+a)$"], r"$-a(y-x)=a(x-y)$, demak $5(x-y)+a(x-y)=(x-y)(5+a)$.", lambda: E("5(x-y)-a(y-x)")),
  Q(r"Ko'paytuvchilarga ajrating: $ab-2a+3b-6$", r"$(b-2)(a+3)$", [r"$(b-2)(a-3)$", r"$(b+2)(a-3)$", r"$(b-3)(a+2)$"], r"$a(b-2)+3(b-2)=(b-2)(a+3)$.", lambda: E("ab-2a+3b-6")),
  Q(r"Ko'paytuvchilarga ajrating: $x^3-x^2+4x-4$", r"$(x-1)(x^2+4)$", [r"$(x-1)(x^2-4)$", r"$(x+1)(x^2-4)$", r"$(x+1)(x^2+4)$"], r"$x^2(x-1)+4(x-1)=(x-1)(x^2+4)$.", lambda: E("x^3-x^2+4x-4")),
  Q(r"$x^2==9x$ tenglamaning ildizlarini toping.", r"$0$ va $9$", [r"$-3$ va $3$", r"$0$ va $-9$", r"Faqat $9$"], r"$x^2-9x==0$, $x(x-9)==0$: $x==0$ yoki $x==9$.", lambda: "${}$ va ${}$".format(*roots("x^2==9x")), [{'x': F(0)}, {'x': F(9)}]),
  Q(r"$3^{12}+3^{10}$ soni quyidagilardan qaysi biriga qoldiqsiz bo'linadi?", r"$10$", [r"$4$", r"$7$", r"$11$"], r"$3^{12}+3^{10}=3^{10}\cdot(3^2+1)=3^{10}\cdot 10$ — son $10$ ga bo'linadi.", lambda: only(d for d in (10, 4, 7, 11) if (3**12+3**10) % d == 0)),
  Q(r"$x-y==4$ va $a+b==5$ bo'lsa, $ax-ay+bx-by$ ning qiymatini toping.", r"$20$", [r"$1$", r"$9$", r"$10$"], r"$ax-ay+bx-by=(x-y)(a+b)$, demak $4\cdot 5=20$.", lambda: value("ax-ay+bx-by", {'x': F(7), 'y': F(3), 'a': F(7), 'b': F(-2)}), {'x': F(7), 'y': F(3), 'a': F(7), 'b': F(-2)}),
  Q(r"$2x(x-3)+5(x-3)==0$ tenglamaning ildizlarini toping.", r"$3$ va $-2{,}5$", [r"$-3$ va $2{,}5$", r"$3$ va $2{,}5$", r"Faqat $3$"], r"$(x-3)(2x+5)==0$: $x==3$ yoki $2x==-5$, ya'ni $x==-2{,}5$.", lambda: r"$3$ va $-2{,}5$" if roots("2x(x-3)+5(x-3)==0") == [F(-5, 2), F(3)] else None, [{'x': F(3)}, {'x': F(-5, 2)}]),
])

T15 = topic(15, "Ko'phadlarning ko'paytmasi", [
  H("Asosiy qoida"),
  P("Birinchi ko'phadning **har bir** hadi ikkinchi ko'phadning **har bir** hadiga ko'paytiriladi va natijalar qo'shiladi:"),
  FM(r"(a+b)(c+d)=ac+ad+bc+bd"),
  P("Ixchamlashdan oldin hadlar soni ko'phadlar hadlari sonining ko'paytmasiga teng: ikkihad va uchhadda — $6$ ta. Had tushib qolmaganini shu bilan tekshiring."),
  H("Tez usul"),
  P(r"$(x+a)(x+b)$ ko'rinishidagi ko'paytmani og'zaki topish mumkin: $x$ oldida sonlarning **yig'indisi**, oxirida **ko'paytmasi** turadi:"),
  FM(r"(x+a)(x+b)=x^2+(a+b)x+ab"),
  P(r"Masalan, $(x+3)(x-5)=x^2-2x-15$: $3+(-5)=-2$ va $3\cdot(-5)=-15$."),
  H("Koeffitsiyentlar yig'indisi va ozod had"),
  L([r"Ko'phadning barcha koeffitsiyentlari yig'indisini topish uchun $x$ o'rniga $1$ qo'yiladi.",
     r"Ozod hadni ($x$ siz hadni) topish uchun $x$ o'rniga $0$ qo'yiladi."]),
  P("DTM testlarida bu usul qavslarni ochmasdan javob topishga yordam beradi."),
  W(r"Ko'paytma oldida minus bo'lsa, natijani **qavsda** yozing: $5-(x+1)(x+2)=5-(x^2+3x+2)$."),
], [
  EX(r"Ko'paytiring: $(x+3)(x-5)$", [r"$x\cdot x-5x+3x-15$.", r"$x^2-5x+3x-15=x^2-2x-15$."], r"$x^2-2x-15$"),
  EX(r"Ko'paytiring: $(2a-b)(3a+4b)$", [r"$6a^2+8ab-3ab-4b^2$.", r"$6a^2+8ab-3ab-4b^2=6a^2+5ab-4b^2$."], r"$6a^2+5ab-4b^2$"),
  EX(r"Ko'paytiring: $(x-2)(x^2+2x+4)$", [r"$x^3+2x^2+4x-2x^2-4x-8$ — $6$ ta had.", r"$x^3+2x^2+4x-2x^2-4x-8=x^3-8$."], r"$x^3-8$"),
  EX(r"Tenglamani yeching: $(x+1)(x+4)-(x-2)(x+3)==14$", [r"$(x+1)(x+4)=x^2+5x+4$ va $(x-2)(x+3)=x^2+x-6$.", r"$x^2+5x+4-(x^2+x-6)==14$.", r"$4x+10==14$, demak $x==1$."], r"$x==1$", {'x': F(1)}),
], [
  Q(r"Ko'paytiring: $(x-4)(x+7)$", r"$x^2+3x-28$", [r"$x^2-3x-28$", r"$x^2+3x+28$", r"$x^2+11x-28$"], r"$-4+7=3$ va $-4\cdot 7=-28$.", lambda: E("(x-4)(x+7)")),
  Q(r"Ko'paytiring: $(3a-2)(2a+5)$", r"$6a^2+11a-10$", [r"$5a^2+11a-10$", r"$6a^2-11a-10$", r"$6a^2+19a-10$"], r"$6a^2+15a-4a-10=6a^2+11a-10$.", lambda: E("(3a-2)(2a+5)")),
  Q(r"Ko'paytiring: $(x-3y)(x-2y)$", r"$x^2-5xy+6y^2$", [r"$x^2-5xy-6y^2$", r"$x^2-xy+6y^2$", r"$x^2+6y^2$"], r"$x^2-2xy-3xy+6y^2=x^2-5xy+6y^2$.", lambda: E("(x-3y)(x-2y)")),
  Q(r"Ko'paytiring: $(x+1)(x^2-x+1)$", r"$x^3+1$", [r"$x^3-1$", r"$x^3-2x^2+1$", r"$x^3+2x+1$"], r"$x^3-x^2+x+x^2-x+1=x^3+1$.", lambda: E("(x+1)(x^2-x+1)")),
  Q(r"Soddalashtiring: $(x+5)(x-2)-x^2$", r"$3x-10$", [r"$-3x-10$", r"$3x+10$", r"$7x-10$"], r"$x^2+3x-10-x^2=3x-10$.", lambda: E("(x+5)(x-2)-x^2")),
  Q(r"Tenglamani yeching: $(x-1)(x+6)==(x+2)(x+1)$", r"$4$", [r"$-4$", r"$1$", r"$2$"], r"$x^2+5x-6==x^2+3x+2$, $2x==8$, $x==4$.", lambda: solve("(x-1)(x+6)==(x+2)(x+1)"), {'x': F(4)}),
  Q(r"$(x^2-2x+3)(x+4)$ ko'paytmada $x^2$ ning koeffitsiyentini toping.", r"$2$", [r"$-2$", r"$4$", r"$6$"], r"$x^2$ ikki joyda chiqadi: $x^2\cdot 4=4x^2$ va $-2x\cdot x=-2x^2$. Yig'indi: $4-2=2$.", lambda: coef("(x^2-2x+3)(x+4)", 2, 3)),
  Q(r"$(3x-2)^4(x+1)$ ko'phadning barcha koeffitsiyentlari yig'indisini toping.", r"$2$", [r"$0$", r"$1$", r"$5$"], r"$x$ o'rniga $1$ qo'yamiz: $(3-2)^4\cdot(1+1)=2$.", lambda: sum(coef("(3x-2)^4(x+1)", k, 5) for k in range(6))),
  Q(r"$(x+a)(x-3)==x^2+2x-15$ tenglik $x$ ning istalgan qiymatida bajarilsa, $a$ ni toping.", r"$5$", [r"$-5$", r"$3$", r"$15$"], r"Ozod hadlar: $-3a==-15$, $a==5$. Tekshiruv: $5-3=2$.", lambda: only(a for a in range(-20, 21) if E(f"(x+({a}))(x-3)") == E("x^2+2x-15")), {'a': F(5)}),
  Q(r"To'g'ri to'rtburchakning bo'yi $x+6$, eni $x-2$ ga teng. Uning yuzini toping.", r"$x^2+4x-12$", [r"$x^2-12$", r"$x^2-4x-12$", r"$x^2+4x+12$"], r"$(x+6)(x-2)=x^2+4x-12$.", lambda: E("(x+6)(x-2)")),
])

T16 = topic(16, "Yig'indi va ayirmaning kvadrati", [
  H("Formulalar"),
  FM(r"(a+b)^2=a^2+2ab+b^2"),
  FM(r"(a-b)^2=a^2-2ab+b^2"),
  P("So'z bilan: birinchi son kvadrati, qo'shuv (ayiruv) **ikkilangan ko'paytma**, qo'shuv ikkinchi son kvadrati."),
  W(r"$(a+b)^2$ ni $a^2+b^2$ deb yozmang: $(3+4)^2=49$, $3^2+4^2=25$. Ikkilangan ko'paytma $2ab$ tushib qolyapti."),
  P(r"$(a-b)^2=(b-a)^2$ va $(-a-b)^2=(a+b)^2$ — kvadratda umumiy ishora ahamiyatsiz."),
  H("Teskari o'qish: to'la kvadrat"),
  P(r"$a^2\pm 2ab+b^2$ ko'rinishini tanib, uni kvadratga yig'amiz: $x^2-10x+25=(x-5)^2$. Tekshirish: $2\cdot x\cdot 5=10x$."),
  H("Formuladan kelib chiqadigan tengliklar"),
  FM(r"a^2+b^2=(a+b)^2-2ab, \qquad a^2+b^2=(a-b)^2+2ab"),
  FM(r"(a+b)^2-(a-b)^2=4ab"),
  FM(r"x^2+\frac{1}{x^2}=\left(x+\frac{1}{x}\right)^2-2"),
  H("Tez hisoblash"),
  P(r"$51^2=(50+1)^2=2500+100+1=2601$, $99^2=(100-1)^2=10\,000-200+1=9801$."),
], [
  EX(r"Kvadratga ko'taring: $(3x+4)^2$", [r"$(3x)^2=9x^2$, $2\cdot 3x\cdot 4=24x$, $4^2=16$.", r"$(3x+4)^2=9x^2+24x+16$."], r"$9x^2+24x+16$"),
  EX(r"Kvadratga ko'taring: $(2a-5b)^2$", [r"$(2a)^2=4a^2$, $2\cdot 2a\cdot 5b=20ab$, $(5b)^2=25b^2$.", r"$(2a-5b)^2=4a^2-20ab+25b^2$."], r"$4a^2-20ab+25b^2$"),
  EX(r"Hisoblang: $98^2$", [r"$98^2=(100-2)^2$.", r"$100^2-2\cdot 100\cdot 2+2^2=10\,000-400+4=9604$."], r"$9604$"),
  EX(r"$a+b==7$, $ab==10$ bo'lsa, $a^2+b^2$ ni toping.", [r"$a^2+b^2=(a+b)^2-2ab$.", r"$7^2-2\cdot 10=49-20=29$."], r"$29$", {'a': F(2), 'b': F(5)}),
], [
  Q(r"Kvadratga ko'taring: $(x+6)^2$", r"$x^2+12x+36$", [r"$x^2+36$", r"$x^2+6x+36$", r"$x^2+12x+12$"], r"Ikkilangan ko'paytma: $2\cdot x\cdot 6=12x$.", lambda: E("(x+6)(x+6)")),
  Q(r"Kvadratga ko'taring: $(3a-2b)^2$", r"$9a^2-12ab+4b^2$", [r"$9a^2-4b^2$", r"$9a^2-6ab+4b^2$", r"$9a^2-12ab-4b^2$"], r"$2\cdot 3a\cdot 2b=12ab$, oxirgi kvadrat har doim musbat.", lambda: E("(3a-2b)(3a-2b)")),
  Q(r"To'la kvadratga keltiring: $16x^2-40x+25$", r"$(4x-5)^2$", [r"$(4x-25)^2$", r"$(4x+5)^2$", r"$(8x-5)^2$"], r"$16x^2=(4x)^2$, $25=5^2$, $2\cdot 4x\cdot 5=40x$.", lambda: E("16x^2-40x+25")),
  Q(r"Hisoblang: $103^2$", r"$10\,609$", [r"$10\,009$", r"$10\,309$", r"$10\,906$"], r"$(100+3)^2=10\,000+600+9=10\,609$.", lambda: 103*103),
  Q(r"Soddalashtiring: $(x+3)^2-(x-3)^2$", r"$12x$", [r"$0$", r"$6x$", r"$12x+18$"], r"$x^2+6x+9-(x^2-6x+9)=12x$.", lambda: E("(x+3)(x+3)-(x-3)(x-3)")),
  Q(r"$a-b==4$, $ab==5$ bo'lsa, $a^2+b^2$ ni toping.", r"$26$", [r"$6$", r"$16$", r"$21$"], r"$a^2+b^2=(a-b)^2+2ab$, demak $16+10=26$.", lambda: only({a*a+b*b for a in range(-50, 51) for b in range(-50, 51) if a-b == 4 and a*b == 5}), {'a': F(5), 'b': F(1)}),
  Q(r"$x+\frac{1}{x}==5$ bo'lsa, $x^2+\frac{1}{x^2}$ ni toping.", r"$23$", [r"$10$", r"$25$", r"$27$"], r"Ikkala tomonni kvadratga ko'taramiz: $x^2+2+\frac{1}{x^2}==25$. Demak $25-2=23$.", lambda: round(((5+21**.5)/2)**2+((5+21**.5)/2)**-2, 9)),
  Q(r"Hisoblang: $37^2+2\cdot 37\cdot 63+63^2$", r"$10\,000$", [r"$1000$", r"$5338$", r"$9000$"], r"$(37+63)^2=100^2=10\,000$.", lambda: 37**2+2*37*63+63**2),
  Q(r"$c$ ning qanday qiymatida $x^2-14x+c$ to'la kvadrat bo'ladi?", r"$49$", [r"$7$", r"$14$", r"$196$"], r"$14x=2\cdot x\cdot 7$, demak $c==7^2$, $c==49$: $x^2-14x+49=(x-7)^2$.", lambda: only(c for c in range(300) if 14*14-4*c == 0), {'c': F(49)}),
  Q(r"Tenglamani yeching: $(x-2)^2==x^2-20$", r"$6$", [r"$-6$", r"$4$", r"$5$"], r"$x^2-4x+4==x^2-20$, $-4x==-24$, $x==6$.", lambda: solve("(x-2)^2==x^2-20"), {'x': F(6)}),
])

T17 = topic(17, "Yig'indi va ayirmaning kubi", [
  H("Formulalar"),
  FM(r"(a+b)^3=a^3+3a^2b+3ab^2+b^3"),
  FM(r"(a-b)^3=a^3-3a^2b+3ab^2-b^3"),
  P(r"Koeffitsiyentlar: $1, 3, 3, 1$. $a$ ning ko'rsatkichi $3$ dan $0$ gacha kamayadi, $b$ niki $0$ dan $3$ gacha oshadi. Ayirmada ishoralar navbatma-navbat almashadi: $+$, $-$, $+$, $-$."),
  W(r"$(a+b)^3$ ni $a^3+b^3$ deb yozmang: $(1+2)^3=27$, $1^3+2^3=9$."),
  H("Qulay ko'rinish"),
  P("Yig'indi va ko'paytma ma'lum bo'lganda quyidagi shakl qo'l keladi:"),
  FM(r"a^3+b^3=(a+b)^3-3ab(a+b)"),
  FM(r"a^3-b^3=(a-b)^3+3ab(a-b)"),
  FM(r"x^3+\frac{1}{x^3}=\left(x+\frac{1}{x}\right)^3-3\left(x+\frac{1}{x}\right)"),
  H("Teskari o'qish"),
  P(r"To'rthadda birinchi va oxirgi hadlar kub bo'lsa, o'rta hadlarni tekshiring: $x^3-6x^2+12x-8=(x-2)^3$, chunki $3\cdot x^2\cdot 2=6x^2$ va $3\cdot x\cdot 4=12x$."),
  H("Yodda tuting"),
  P(r"$2^3=8$, $3^3=27$, $4^3=64$, $5^3=125$, $6^3=216$, $7^3=343$, $8^3=512$, $9^3=729$, $10^3=1000$."),
], [
  EX(r"Kubga ko'taring: $(x+2)^3$", [r"$3\cdot x^2\cdot 2=6x^2$, $3\cdot x\cdot 4=12x$, $2^3=8$.", r"$(x+2)^3=x^3+6x^2+12x+8$."], r"$x^3+6x^2+12x+8$"),
  EX(r"Kubga ko'taring: $(2a-b)^3$", [r"$(2a)^3=8a^3$, $3\cdot(2a)^2\cdot b=12a^2b$, $3\cdot 2a\cdot b^2=6ab^2$.", r"$(2a-b)^3=8a^3-12a^2b+6ab^2-b^3$."], r"$8a^3-12a^2b+6ab^2-b^3$"),
  EX(r"$a+b==5$, $ab==6$ bo'lsa, $a^3+b^3$ ni toping.", [r"$a^3+b^3=(a+b)^3-3ab(a+b)$.", r"$5^3-3\cdot 6\cdot 5=125-90=35$."], r"$35$", {'a': F(2), 'b': F(3)}),
  EX(r"Hisoblang: $11^3$", [r"$11^3=(10+1)^3=1000+3\cdot 100+3\cdot 10+1$.", r"$1000+300+30+1=1331$."], r"$1331$"),
], [
  Q(r"Kubga ko'taring: $(x-1)^3$", r"$x^3-3x^2+3x-1$", [r"$x^3-1$", r"$x^3-3x^2-3x-1$", r"$x^3+3x^2-3x-1$"], r"Ishoralar navbat bilan almashadi: $+$, $-$, $+$, $-$.", lambda: E("(x-1)(x-1)(x-1)")),
  Q(r"Kubga ko'taring: $(a+3)^3$", r"$a^3+9a^2+27a+27$", [r"$a^3+27$", r"$a^3+3a^2+9a+27$", r"$a^3+9a^2+9a+27$"], r"$3\cdot a^2\cdot 3=9a^2$, $3\cdot a\cdot 9=27a$, $3^3=27$.", lambda: E("(a+3)(a+3)(a+3)")),
  Q(r"$(3x-2)^3$ yoyilmasida $x^2$ ning koeffitsiyentini toping.", r"$-54$", [r"$-27$", r"$-18$", r"$54$"], r"$-3\cdot(3x)^2\cdot 2=-54x^2$.", lambda: coef("(3x-2)^3", 2, 3)),
  Q(r"To'la kubga keltiring: $8x^3+12x^2+6x+1$", r"$(2x+1)^3$", [r"$(2x-1)^3$", r"$(4x+1)^3$", r"$(8x+1)^3$"], r"$8x^3=(2x)^3$, $3\cdot(2x)^2\cdot 1=12x^2$, $3\cdot 2x\cdot 1=6x$.", lambda: E("8x^3+12x^2+6x+1")),
  Q(r"Hisoblang: $19^3$", r"$6859$", [r"$6589$", r"$6959$", r"$7859$"], r"$(20-1)^3=8000-1200+60-1=6859$.", lambda: 19*19*19),
  Q(r"$a-b==2$, $ab==3$ bo'lsa, $a^3-b^3$ ni toping.", r"$26$", [r"$-10$", r"$8$", r"$14$"], r"$a^3-b^3=(a-b)^3+3ab(a-b)$, demak $8+3\cdot 3\cdot 2=26$.", lambda: only({a**3-b**3 for a in range(-50, 51) for b in range(-50, 51) if a-b == 2 and a*b == 3}), {'a': F(3), 'b': F(1)}),
  Q(r"Soddalashtiring: $(x+1)^3-(x-1)^3$", r"$6x^2+2$", [r"$2$", r"$6x^2$", r"$6x^2+6x+2$"], r"$x^3+3x^2+3x+1-(x^3-3x^2+3x-1)=6x^2+2$.", lambda: E("(x+1)(x+1)(x+1)-(x-1)(x-1)(x-1)")),
  Q(r"$x+\frac{1}{x}==3$ bo'lsa, $x^3+\frac{1}{x^3}$ ni toping.", r"$18$", [r"$9$", r"$24$", r"$27$"], r"$3^3-3\cdot 3=27-9=18$.", lambda: round(((3+5**.5)/2)**3+((3+5**.5)/2)**-3, 9)),
  Q(r"$x==9$ bo'lganda $x^3+3x^2+3x+1$ ning qiymatini toping.", r"$1000$", [r"$729$", r"$900$", r"$1001$"], r"$x^3+3x^2+3x+1=(x+1)^3$, demak $10^3=1000$.", lambda: 729+243+27+1, {'x': F(9)}),
  Q(r"Tenglamani yeching: $(x+2)^3==x^3+6x^2+32$", r"$2$", [r"$-2$", r"$3$", r"$4$"], r"$x^3+6x^2+12x+8==x^3+6x^2+32$, $12x==24$, $x==2$.", lambda: solve("(x+2)^3-x^3-6x^2==32"), {'x': F(2)}),
])

T18 = topic(18, "Kvadratlar ayirmasi", [
  H("Formula"),
  FM(r"a^2-b^2=(a-b)(a+b)"),
  P(r"Isboti oddiy: $(a-b)(a+b)=a^2+ab-ab-b^2=a^2-b^2$ — o'rta hadlar qisqaradi."),
  P(r"Formulani ikki tomonga ham qo'llaymiz: chapdan o'ngga — ko'paytuvchilarga ajratish, o'ngdan chapga — tez ko'paytirish."),
  L([r"$x^2-49=(x-7)(x+7)$",
     r"$9a^2-4b^2=(3a)^2-(2b)^2=(3a-2b)(3a+2b)$",
     r"$x^4-1=(x^2-1)(x^2+1)=(x-1)(x+1)(x^2+1)$"]),
  W(r"$a^2+b^2$ — kvadratlar **yig'indisi** — bunday ajralmaydi. $(a-b)^2$ bilan $a^2-b^2$ ni ham adashtirmang: $(5-3)^2=4$, $5^2-3^2=16$."),
  H("Tez hisoblash"),
  L([r"$87^2-13^2=(87-13)\cdot(87+13)=74\cdot 100=7400$",
     r"$52\cdot 48=(50+2)\cdot(50-2)=50^2-2^2=2496$"]),
  H("Tenglamada"),
  P(r"$x^2==a^2$ tenglama $(x-a)(x+a)==0$ ga teng kuchli, shuning uchun ikkita ildizi bor: $x==a$ va $x==-a$. Manfiy ildizni unutmang!"),
], [
  EX(r"Ko'paytuvchilarga ajrating: $25x^2-9y^2$", [r"$25x^2-9y^2=(5x)^2-(3y)^2$.", r"$(5x)^2-(3y)^2=(5x-3y)(5x+3y)$."], r"$(5x-3y)(5x+3y)$"),
  EX(r"Hisoblang: $64^2-36^2$", [r"$64^2-36^2=(64-36)\cdot(64+36)$.", r"$28\cdot 100=2800$."], r"$2800$"),
  EX(r"Hisoblang: $71\cdot 69$", [r"$71\cdot 69=(70+1)\cdot(70-1)$.", r"$70^2-1^2=4900-1=4899$."], r"$4899$"),
  EX(r"Ko'paytuvchilarga ajrating: $(x+4)^2-9$", [r"$9=3^2$, demak $(x+4)^2-3^2=(x+4-3)(x+4+3)$.", r"$(x+4-3)(x+4+3)=(x+1)(x+7)$."], r"$(x+1)(x+7)$"),
], [
  Q(r"Ko'paytuvchilarga ajrating: $x^2-64$", r"$(x-8)(x+8)$", [r"$(x-4)(x+16)$", r"$(x-8)^2$", r"$(x-32)(x+32)$"], r"$64=8^2$: $x^2-8^2=(x-8)(x+8)$.", lambda: E("x^2-64")),
  Q(r"Ko'paytuvchilarga ajrating: $49a^2-16b^2$", r"$(7a-4b)(7a+4b)$", [r"$(7a-4b)^2$", r"$(7a-8b)(7a+8b)$", r"$(49a-16b)(a+b)$"], r"$(7a)^2-(4b)^2=(7a-4b)(7a+4b)$.", lambda: E("49a^2-16b^2")),
  Q(r"Hisoblang: $76^2-24^2$", r"$5200$", [r"$2704$", r"$5000$", r"$5776$"], r"$(76-24)\cdot(76+24)=52\cdot 100=5200$.", lambda: 76**2-24**2),
  Q(r"Hisoblang: $103\cdot 97$", r"$9991$", [r"$9981$", r"$9999$", r"$10\,009$"], r"$(100+3)\cdot(100-3)=10\,000-9=9991$.", lambda: 103*97),
  Q(r"Ko'paytiring: $(3x-5)(3x+5)$", r"$9x^2-25$", [r"$3x^2-25$", r"$9x^2-30x+25$", r"$9x^2+25$"], r"$(3x)^2-5^2=9x^2-25$.", lambda: E("(3x-5)(3x+5)")),
  Q(r"Hisoblang: $\frac{58^2-42^2}{200}$", r"$8$", [r"$4$", r"$16$", r"$80$"], r"$\frac{(58-42)\cdot(58+42)}{200}=\frac{16\cdot 100}{200}=8$.", lambda: F(58**2-42**2, 200)),
  Q(r"$x^2==81$ tenglamaning ildizlarini toping.", r"$-9$ va $9$", [r"$0$ va $9$", r"$-81$ va $81$", r"Faqat $9$"], r"$(x-9)(x+9)==0$: $x==9$ yoki $x==-9$.", lambda: "${}$ va ${}$".format(*roots("x^2==81")), [{'x': F(9)}, {'x': F(-9)}]),
  Q(r"$a^2-b^2==45$, $a+b==9$ bo'lsa, $a-b$ ni toping.", r"$5$", [r"$4$", r"$6$", r"$36$"], r"$(a-b)\cdot 9==45$, demak $45:9=5$.", lambda: only({a-b for a in range(-60, 61) for b in range(-60, 61) if a*a-b*b == 45 and a+b == 9}), {'a': F(7), 'b': F(2)}),
  Q(r"Ko'paytuvchilarga ajrating: $x^4-16$", r"$(x-2)(x+2)(x^2+4)$", [r"$(x-2)^2(x+2)^2$", r"$(x-4)(x+4)(x^2+1)$", r"$(x^2-8)(x^2+8)$"], r"$(x^2-4)(x^2+4)=(x-2)(x+2)(x^2+4)$.", lambda: E("x^4-16")),
  Q(r"Soddalashtiring: $(x-3)^2-(x+3)(x-3)$", r"$-6x+18$", [r"$-6x$", r"$-6x-18$", r"$6x+18$"], r"$x^2-6x+9-(x^2-9)=-6x+18$.", lambda: E("(x-3)^2-(x+3)(x-3)")),
])

T19 = topic(19, "Kublarning yig'indisi va ayirmasi", [
  H("Formulalar"),
  FM(r"a^3+b^3=(a+b)(a^2-ab+b^2)"),
  FM(r"a^3-b^3=(a-b)(a^2+ab+b^2)"),
  P(r"Ikkinchi qavsdagi $a^2-ab+b^2$ va $a^2+ab+b^2$ ifodalar **chala kvadrat** deyiladi: ularda $2ab$ emas, $ab$ turadi."),
  H("Ishoralarni eslab qolish"),
  P(r"Birinchi qavsdagi ishora **kublar orasidagi** ishora bilan bir xil, ikkinchi qavsdagi o'rta had ishorasi esa **teskari**, oxirgisi doim musbat."),
  W(r"$a^3-b^3$ va $(a-b)^3$ — turli ifodalar: $3^3-1^3=26$, $(3-1)^3=8$. Ikkinchi qavsga $2ab$ yozish ham ko'p uchraydigan xato."),
  H("Qo'llanishi"),
  L([r"Ko'paytuvchilarga ajratish: $x^3-64=(x-4)(x^2+4x+16)$.",
     r"Tez ko'paytirish: $(x+2)(x^2-2x+4)=x^3+8$.",
     r"Kasrni qisqartirish: $\frac{x^3-1}{x-1}=x^2+x+1$.",
     r"Bo'linish: $a^3+b^3$ soni $a+b$ ga, $a^3-b^3$ esa $a-b$ ga bo'linadi."]),
], [
  EX(r"Ko'paytuvchilarga ajrating: $x^3+27$", [r"$27=3^3$.", r"$x^3+3^3=(x+3)(x^2-3x+9)$."], r"$(x+3)(x^2-3x+9)$"),
  EX(r"Ko'paytuvchilarga ajrating: $8a^3-125$", [r"$8a^3-125=(2a)^3-5^3$.", r"$(2a)^3-5^3=(2a-5)(4a^2+10a+25)$."], r"$(2a-5)(4a^2+10a+25)$"),
  EX(r"Ko'paytiring: $(x-4)(x^2+4x+16)$", [r"Ikkinchi qavs — $x$ va $4$ ning chala kvadrati: $x^2+x\cdot 4+4^2$.", r"$(x-4)(x^2+4x+16)=x^3-64$."], r"$x^3-64$"),
  EX(r"Soddalashtiring: $\frac{a^3-b^3}{a-b}-ab$", [r"$\frac{a^3-b^3}{a-b}=a^2+ab+b^2$.", r"$a^2+ab+b^2-ab=a^2+b^2$."], r"$a^2+b^2$"),
], [
  Q(r"Ko'paytuvchilarga ajrating: $a^3-8$", r"$(a-2)(a^2+2a+4)$", [r"$(a-2)(a^2-2a+4)$", r"$(a-2)(a^2+4a+4)$", r"$(a-2)^3$"], r"$8=2^3$: $a^3-2^3=(a-2)(a^2+2a+4)$.", lambda: E("a^3-8")),
  Q(r"Ko'paytuvchilarga ajrating: $64x^3+1$", r"$(4x+1)(16x^2-4x+1)$", [r"$(4x-1)(16x^2+4x+1)$", r"$(4x+1)(16x^2+4x+1)$", r"$(4x+1)^3$"], r"$(4x)^3+1^3=(4x+1)(16x^2-4x+1)$.", lambda: E("64x^3+1")),
  Q(r"Ko'paytiring: $(y+5)(y^2-5y+25)$", r"$y^3+125$", [r"$y^3-125$", r"$y^3+25$", r"$y^3+15y^2+125$"], r"Kublar yig'indisi: $y^3+5^3=y^3+125$.", lambda: E("(y+5)(y^2-5y+25)")),
  Q(r"Hisoblang: $\frac{15^3+5^3}{20}-75$", r"$100$", [r"$50$", r"$175$", r"$200$"], r"$15+5=20$, demak kasr $15^2-15\cdot 5+5^2=175$ ga teng. $175-75=100$.", lambda: F(15**3+5**3, 20)-75),
  Q(r"$a-b==3$, $a^2+ab+b^2==39$ bo'lsa, $a^3-b^3$ ni toping.", r"$117$", [r"$13$", r"$36$", r"$42$"], r"$a^3-b^3=(a-b)(a^2+ab+b^2)$, demak $3\cdot 39=117$.", lambda: only({a**3-b**3 for a in range(-30, 31) for b in range(-30, 31) if a-b == 3 and a*a+a*b+b*b == 39}), {'a': F(5), 'b': F(2)}),
  Q(r"Soddalashtiring: $(x-1)(x^2+x+1)-x^3$", r"$-1$", [r"$0$", r"$1$", r"$x-1$"], r"$x^3-1-x^3=-1$.", lambda: E("(x-1)(x^2+x+1)-x^3")),
  Q(r"Tenglamani yeching: $(x+2)(x^2-2x+4)==x^3+4x$", r"$2$", [r"$-2$", r"$4$", r"$8$"], r"$x^3+8==x^3+4x$, $4x==8$, $x==2$.", lambda: solve("(x+2)(x^2-2x+4)-x^3==4x"), {'x': F(2)}),
  Q(r"Kasrni qisqartiring: $\frac{x^3+8}{x+2}$", r"$x^2-2x+4$", [r"$x^2+4$", r"$x^2-4x+4$", r"$x^2+2x+4$"], r"$x^3+8=(x+2)(x^2-2x+4)$, $x+2$ qisqaradi.", lambda: E(r"\frac{x^3+8}{x+2}")),
  Q(r"$13^3+7^3$ soni quyidagilardan qaysi biriga qoldiqsiz bo'linadi?", r"$20$", [r"$6$", r"$7$", r"$13$"], r"$13^3+7^3$ soni $13+7=20$ ga bo'linadi.", lambda: only(d for d in (20, 6, 7, 13) if (13**3+7**3) % d == 0)),
  Q(r"$x-y==2$, $xy==15$ bo'lsa, $x^3-y^3$ ni toping.", r"$98$", [r"$8$", r"$38$", r"$62$"], r"$x^2+xy+y^2=(x-y)^2+3xy$, demak $4+45=49$. $2\cdot 49=98$.", lambda: only({a**3-b**3 for a in range(-30, 31) for b in range(-30, 31) if a-b == 2 and a*b == 15}), {'x': F(5), 'y': F(3)}),
])

T20 = topic(20, "Butun ifodalarni shakl almashtirish", [
  H("Qisqa ko'paytirish formulalari — hammasi birga"),
  TB(["Nomi", "Formula"], [
    ["Yig'indi kvadrati", r"$(a+b)^2=a^2+2ab+b^2$"],
    ["Ayirma kvadrati", r"$(a-b)^2=a^2-2ab+b^2$"],
    ["Kvadratlar ayirmasi", r"$a^2-b^2=(a-b)(a+b)$"],
    ["Yig'indi kubi", r"$(a+b)^3=a^3+3a^2b+3ab^2+b^3$"],
    ["Ayirma kubi", r"$(a-b)^3=a^3-3a^2b+3ab^2-b^3$"],
    ["Kublar yig'indisi", r"$a^3+b^3=(a+b)(a^2-ab+b^2)$"],
    ["Kublar ayirmasi", r"$a^3-b^3=(a-b)(a^2+ab+b^2)$"],
  ]),
  H("Ko'paytuvchilarga ajratish tartibi"),
  L(["**Avval** umumiy ko'paytuvchini qavsdan chiqaring.",
     "Qolgan ifoda formulaga tushadimi, tekshiring ($2$ ta had — ayirma yoki kublar, $3$ ta had — to'la kvadrat).",
     "$4$ va undan ko'p had bo'lsa, guruhlang.",
     "Har bir qavsni yana ajratib bo'lmasligiga ishonch hosil qiling."]),
  H("To'la kvadrat ajratish"),
  P(r"$x^2+px$ ga $\left(\frac{p}{2}\right)^2$ ni qo'shib ayiramiz: $x^2+6x+5=x^2+6x+9-4=(x+3)^2-4$."),
  P(r"Bu usul ifodaning **eng kichik qiymatini** ham beradi: kvadrat manfiy bo'lmaydi, shuning uchun $(x+3)^2-4$ ning eng kichik qiymati $-4$ (bunda $x==-3$)."),
  H("Kvadratlar yig'indisi nolga teng bo'lsa"),
  P(r"$A^2+B^2==0$ faqat $A==0$ va $B==0$ bo'lgandagina bajariladi — DTMda tez-tez uchraydigan usul."),
], [
  EX(r"Ko'paytuvchilarga ajrating: $3x^3-12x$", [r"Umumiy ko'paytuvchi: $3x^3-12x=3x(x^2-4)$.", r"Kvadratlar ayirmasi: $3x(x^2-4)=3x(x-2)(x+2)$."], r"$3x(x-2)(x+2)$"),
  EX(r"Ko'paytuvchilarga ajrating: $x^2-2xy+y^2-9$", [r"Birinchi uchta had — to'la kvadrat: $(x-y)^2-9$.", r"$(x-y)^2-3^2=(x-y-3)(x-y+3)$."], r"$(x-y-3)(x-y+3)$"),
  EX(r"Ko'paytuvchilarga ajrating: $x^2+6x+5$", [r"To'la kvadrat ajratamiz: $x^2+6x+5=(x+3)^2-4$.", r"$(x+3)^2-2^2=(x+3-2)(x+3+2)=(x+1)(x+5)$."], r"$(x+1)(x+5)$"),
  EX(r"$x^2-8x+21$ ifodaning eng kichik qiymatini toping.", [r"$x^2-8x+21=x^2-8x+16+5=(x-4)^2+5$.", r"Kvadratning eng kichik qiymati $0$ ($x==4$ da), demak ifodaniki $5$."], r"$5$"),
], [
  Q(r"Ko'paytuvchilarga ajrating: $5a^2-45$", r"$5(a-3)(a+3)$", [r"$5(a-3)^2$", r"$5(a-9)(a+9)$", r"$(5a-9)(a+5)$"], r"$5(a^2-9)=5(a-3)(a+3)$.", lambda: E("5a^2-45")),
  Q(r"Ko'paytuvchilarga ajrating: $2x^2+12x+18$", r"$2(x+3)^2$", [r"$2(x-3)^2$", r"$2(x+9)^2$", r"$(2x+3)^2$"], r"$2(x^2+6x+9)=2(x+3)^2$.", lambda: E("2x^2+12x+18")),
  Q(r"Ko'paytuvchilarga ajrating: $a^2-b^2+2a+2b$", r"$(a+b)(a-b+2)$", [r"$(a-b)(a+b+2)$", r"$(a+b)(a-b-2)$", r"$(a+b)(a+b+2)$"], r"$(a-b)(a+b)+2(a+b)=(a+b)(a-b+2)$.", lambda: E("a^2-b^2+2a+2b")),
  Q(r"Soddalashtiring: $(x+2)^2-(x-1)(x+1)$", r"$4x+5$", [r"$2x+5$", r"$4x+3$", r"$5$"], r"$x^2+4x+4-(x^2-1)=4x+5$.", lambda: E("(x+2)^2-(x-1)(x+1)")),
  Q(r"Ko'paytuvchilarga ajrating: $x^2-10x+16$", r"$(x-2)(x-8)$", [r"$(x-1)(x-16)$", r"$(x-4)^2$", r"$(x+2)(x+8)$"], r"$(x-5)^2-9=(x-5-3)(x-5+3)=(x-8)(x-2)$.", lambda: E("x^2-10x+16")),
  Q(r"$x^2+4x+9$ ifodaning eng kichik qiymatini toping.", r"$5$", [r"$-2$", r"$9$", r"$13$"], r"$x^2+4x+9=(x+2)^2+5$. Kvadrat $0$ bo'lganda qiymat $5$.", lambda: min(F(k, 10)**2+4*F(k, 10)+9 for k in range(-200, 201))),
  Q(r"Ko'paytuvchilarga ajrating: $x^3-x^2-9x+9$", r"$(x-1)(x-3)(x+3)$", [r"$(x-1)(x-3)^2$", r"$(x-1)(x+1)(x-9)$", r"$(x+1)(x-3)(x+3)$"], r"$x^2(x-1)-9(x-1)=(x-1)(x^2-9)=(x-1)(x-3)(x+3)$.", lambda: E("x^3-x^2-9x+9")),
  Q(r"$a+b==7$, $ab==12$ bo'lsa, $(a-b)^2$ ni toping.", r"$1$", [r"$7$", r"$25$", r"$37$"], r"$(a-b)^2=(a+b)^2-4ab$, demak $49-48=1$.", lambda: only({(a-b)**2 for a in range(-60, 61) for b in range(-60, 61) if a+b == 7 and a*b == 12}), {'a': F(4), 'b': F(3)}),
  Q(r"Hisoblang: $\frac{6{,}5^2-3{,}5^2}{2\cdot 1{,}5}$", r"$10$", [r"$1$", r"$3$", r"$30$"], r"Surat: $(6{,}5-3{,}5)\cdot(6{,}5+3{,}5)=3\cdot 10=30$. Maxraj: $2\cdot 1{,}5=3$. $30:3=10$.", lambda: (F('6.5')**2-F('3.5')**2)/3),
  Q(r"$x^2+y^2-6x+4y+13==0$ bo'lsa, $x+y$ ni toping.", r"$1$", [r"$-5$", r"$-1$", r"$5$"], r"$(x-3)^2+(y+2)^2==0$, demak $x==3$, $y==-2$. $3+(-2)=1$.", lambda: only(x+y for x in range(-30, 31) for y in range(-30, 31) if x*x+y*y-6*x+4*y+13 == 0), {'x': F(3), 'y': F(-2)}),
])

TOPICS = [T12, T13, T14, T15, T16, T17, T18, T19, T20]
