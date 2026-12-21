# 3-bo'lim, 40–43-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from mathlib import *

def R(*xs): return [{'x': F(x)} for x in xs]

T40 = topic(40, "Kvadrat tengsizliklar", [
  H("Parabola yordamida yechish"),
  P(r"$ax^2+bx+c>0$ yoki $ax^2+bx+c<0$ ko'rinishidagi tengsizlik — **kvadrat tengsizlik**. Uni yechish uchun parabolaning $Ox$ o'qidan yuqori yoki past turgan qismini topamiz."),
  L([r"$a$ manfiy bo'lsa, tengsizlikni $-1$ ga ko'paytiring va belgini almashtiring.", r"$ax^2+bx+c==0$ tenglama ildizlarini toping.", r"Parabola tarmoqlari yuqoriga: ildizlar **orasida** ifoda manfiy, **tashqarisida** musbat."]),
  G(["x^2-2x-3"], (-3, 5), (-5, 6), [(-1, 0), (3, 0)]),
  P(r"Grafikdan: $x^2-2x-3<0$ ning yechimi $(-1;3)$, $x^2-2x-3>0$ ning yechimi $(-\infty;-1)\cup(3;+\infty)$."),
  H(r"$a>0$ uchun barcha holatlar"),
  TB(["Diskriminant", r"Ifoda $>0$", r"Ifoda $<0$"], [
    [r"$D>0$", "ildizlar tashqarisi", "ildizlar orasi"],
    [r"$D==0$", r"$x_1$ dan boshqa hamma son", "yechimi yo'q"],
    [r"$D<0$", "istalgan son", "yechimi yo'q"],
  ]),
  H("Intervallar usuli"),
  P(r"$(x-1)(x-4)$ kabi ko'paytma yoki kasrda ko'paytuvchilar nolga aylanadigan nuqtalarni son o'qiga qo'yamiz va har oraliqda ishorani aniqlaymiz. Ildiz takrorlanmasa, qo'shni oraliqlarda ishora almashadi."),
  W(r"$x^2<25$ dan $x<5$ deb xulosa qilish xato: $x==-10$ ham $5$ dan kichik, lekin uning kvadrati $100$. To'g'risi: $-5<x<5$."),
  W("Kasrda **maxraj** nolga aylanadigan nuqta hech qachon yechimga kirmaydi, belgi noqat'iy bo'lsa ham."),
], [
  EX(r"Tengsizlikni yeching: $x^2-5x+6<0$", [r"$x^2-5x+6==0$ ning ildizlari $2$ va $3$.", r"Tarmoqlar yuqoriga, manfiy qism — ildizlar orasida: $2<x<3$."], r"$(2;3)$", R(2, 3), ["$2<x<3$"], True),
  EX(r"Tengsizlikni yeching: $-x^2+4x+5\le 0$", [r"$-1$ ga ko'paytiramiz: $x^2-4x-5\ge 0$.", r"$x^2-4x-5==0$ ning ildizlari $-1$ va $5$.", r"Musbat qism — ildizlar tashqarisida."], r"$(-\infty;-1]\cup[5;+\infty)$", R(-1, 5), [r"$x\le -1$ yoki $x\ge 5$"], True),
  EX(r"Tengsizlikni yeching: $x^2-6x+9>0$", [r"$x^2-6x+9=(x-3)^2$.", r"Kvadrat faqat $x==3$ da nolga teng, qolgan hamma joyda musbat."], r"$(-\infty;3)\cup(3;+\infty)$", R(3), [r"$(-\infty;3)\cup(3;+\infty)$"], True),
  EX(r"Tengsizlikni yeching: $\frac{x-4}{x+1}\le 0$", [r"Muhim nuqtalar: $4$ (surat nol) va $-1$ (maxraj nol, kirmaydi).", r"Orasida kasr manfiy: masalan, $x==0$ da qiymat $-4$."], r"$(-1;4]$", R(0), [r"$-1<x\le 4$"], True),
], [
  IQ(r"Tengsizlikni yeching: $x^2-9>0$", r"$(-\infty;-3)\cup(3;+\infty)$", [r"$(-3;3)$", r"$(3;+\infty)$", r"$(9;+\infty)$"], r"Ildizlar $-3$ va $3$. Musbat qism — ildizlar tashqarisida.", "$x^2-9>0$"),
  IQ(r"Tengsizlikni yeching: $x^2-3x-10\le 0$", r"$[-2;5]$", [r"$(-2;5)$", r"$[-5;2]$", r"$(-\infty;-2]\cup[5;+\infty)$"], r"Ildizlar $-2$ va $5$. Manfiy qism — orasida, belgi noqat'iy, shuning uchun chegaralar kiradi.", r"$x^2-3x-10\le 0$"),
  IQ(r"Tengsizlikni yeching: $x^2<49$", r"$(-7;7)$", [r"$(-\infty;7)$", r"$(-\infty;-7)$", r"$(-\infty;-7)\cup(7;+\infty)$"], r"$x^2-49<0$, ildizlar $-7$ va $7$, yechim ular orasida.", "$x^2<49$"),
  IQ(r"Tengsizlikni yeching: $2x^2-5x+2>0$", r"$(-\infty;0{,}5)\cup(2;+\infty)$", [r"$(0{,}5;2)$", r"$(-\infty;1)\cup(4;+\infty)$", r"$(2;+\infty)$"], r"Diskriminant $25-16=9$, ildizlar $\frac{5-3}{4}=0{,}5$ va $\frac{5+3}{4}=2$. Musbat qism — tashqarisida.", "$2x^2-5x+2>0$"),
  IQ(r"Tengsizlikni yeching: $x^2+2x+5>0$", "Istalgan son", ["Yechimi yo'q", r"$(-1;+\infty)$", r"$(-5;1)$"], r"$x^2+2x+5=(x+1)^2+4$ — doim musbat.", "$x^2+2x+5>0$"),
  IQ(r"Tengsizlikni yeching: $x^2-4x+4\le 0$", r"$x==2$", ["Yechimi yo'q", "Istalgan son", r"$(-\infty;2]$"], r"$x^2-4x+4=(x-2)^2$. Kvadrat manfiy bo'lmaydi, faqat $x==2$ da nolga teng.", r"$x^2-4x+4\le 0$"),
  Q(r"$x^2-2x-8<0$ tengsizlikning nechta butun yechimi bor?", r"$5$", [r"$4$", r"$6$", r"$7$"], r"Ildizlar $-2$ va $4$, demak $-2<x<4$. Butunlari: $-1$, $0$, $1$, $2$, $3$.", lambda: F(sum(x*x-2*x-8 < 0 for x in range(-99, 99))), sol=["$-2<x<4$"]),
  IQ(r"Tengsizlikni yeching: $\frac{x-1}{x+3}>0$", r"$(-\infty;-3)\cup(1;+\infty)$", [r"$(-3;1)$", r"$(1;+\infty)$", r"$(-\infty;-1)\cup(3;+\infty)$"], r"Muhim nuqtalar $-3$ va $1$. Surat va maxraj bir xil ishorali bo'lgan joylar — tashqarisi.", r"$\frac{x-1}{x+3}>0$"),
  Q(r"$x^2+x-12<0$ tengsizlikning eng katta butun yechimini toping.", r"$2$", [r"$-3$", r"$3$", r"$4$"], r"Ildizlar $-4$ va $3$, demak $-4<x<3$. Eng katta butun son $2$.", lambda: F(max(x for x in range(-99, 99) if x*x+x-12 < 0)), sol=["$-4<x<3$"]),
  Q(r"$k$ ning qanday qiymatlarida $x^2+kx+9>0$ tengsizlik istalgan $x$ da to'g'ri bo'ladi?", r"$-6<k<6$", [r"$k<6$", r"$k>-6$", r"$-3<k<3$"], r"Diskriminant manfiy bo'lishi kerak: $k^2-36<0$, bundan $-6<k<6$.",
    lambda: (lambda ks: f"${min(ks)-1}<k<{max(ks)+1}$")([k for k in range(-50, 51) if k*k-36 < 0])),
])

def ndiv(n): return sum(n % d == 0 for d in range(1, n + 1))

T41 = topic(41, "Natural sonlar ustida amallar (2-qism)", [
  H("Bo'luvchilar soni"),
  P(r"Sonni tub ko'paytuvchilarga ajratamiz. Har bir ko'rsatkichga $1$ qo'shib, ko'paytirsak, **bo'luvchilar soni** chiqadi. $72=2^3\cdot 3^2$ uchun: $(3+1)\cdot(2+1)=12$ ta."),
  H("Darajaning oxirgi raqami"),
  P(r"Oxirgi raqamlar davriy takrorlanadi:"),
  TB(["Oxirgi raqam", "Darajalarning oxirgi raqamlari", "Davri"], [
    [r"$2$", r"$2$, $4$, $8$, $6$", r"$4$"], [r"$3$", r"$3$, $9$, $7$, $1$", r"$4$"],
    [r"$4$", r"$4$, $6$", r"$2$"], [r"$7$", r"$7$, $9$, $3$, $1$", r"$4$"],
    [r"$8$", r"$8$, $4$, $2$, $6$", r"$4$"], [r"$9$", r"$9$, $1$", r"$2$"],
    [r"$0$, $1$, $5$, $6$", "o'zi", r"$1$"],
  ]),
  P(r"Ko'rsatkichni davrga bo'lib, **qoldiqqa** qaraymiz. Qoldiq $0$ bo'lsa, davrning oxirgi raqami olinadi."),
  H("Foydali formulalar"),
  FM(r"1+2+3+\dots+n=\frac{n(n+1)}{2}"),
  P(r"**EKUB va EKUK:** ikki sonning EKUB va EKUK i ko'paytmasi shu sonlar ko'paytmasiga teng."),
  H("Faktorial oxiridagi nollar"),
  P(r"$n!$ — $1$ dan $n$ gacha sonlar ko'paytmasi. Oxiridagi nollar sonini topish uchun $n$ ni $5$ ga, bo'linmani yana $5$ ga bo'lib boramiz va butun qismlarni qo'shamiz."),
  W(r"$n!$ da $25$ kabi sonlar **ikkita** $5$ beradi, shuning uchun bir marta bo'lish yetmaydi."),
], [
  EX(r"$360$ ning nechta natural bo'luvchisi bor?", [r"$360=2^3\cdot 3^2\cdot 5$.", r"$(3+1)\cdot(2+1)\cdot(1+1)=24$."], r"$24$ ta"),
  EX(r"$7^{2026}$ ning oxirgi raqamini toping.", [r"Oxirgi raqamlar: $7$, $9$, $3$, $1$ — davri $4$.", r"$2026=4\cdot 506+2$, qoldiq $2$ — davrning ikkinchi raqami."], r"$9$"),
  EX(r"$30!$ nechta nol bilan tugaydi?", [r"$30:5=6$, keyin $6$ ni $5$ ga bo'lsak, butun qismi $1$.", r"$6+1=7$."], r"$7$ ta"),
  EX(r"$4$, $5$ va $6$ ga bo'lganda $3$ qoldiq qoladigan eng kichik ikki xonali sonni toping.", [r"Sondan $3$ ayirilsa, u $4$, $5$, $6$ ga bo'linadi: EKUK $60$.", r"$60+3=63$."], r"$63$"),
], [
  Q(r"$72$ ning nechta natural bo'luvchisi bor?", r"$12$", [r"$6$", r"$8$", r"$10$"], r"$72=2^3\cdot 3^2$, $(3+1)\cdot(2+1)=12$.", lambda: F(ndiv(72))),
  Q(r"$3^{100}$ ning oxirgi raqamini toping.", r"$1$", [r"$3$", r"$7$", r"$9$"], r"Davri $4$: $3$, $9$, $7$, $1$. $100$ soni $4$ ga qoldiqsiz bo'linadi, demak davrning oxirgi raqami.", lambda: F(3**100 % 10)),
  Q(r"$50!$ nechta nol bilan tugaydi?", r"$12$", [r"$5$", r"$10$", r"$11$"], r"$50:5=10$, $10:5=2$; jami $10+2=12$.", lambda: (lambda s: F(len(s)-len(s.rstrip('0'))))(str(math.factorial(50)))),
  Q(r"$1$ dan $60$ gacha natural sonlar yig'indisini toping.", r"$1830$", [r"$1770$", r"$1800$", r"$3660$"], r"$\frac{60\cdot 61}{2}=1830$.", lambda: F(sum(range(61)))),
  Q(r"Ikki sonning EKUB i $6$, EKUK i $72$. Sonlardan biri $18$ bo'lsa, ikkinchisini toping.", r"$24$", [r"$12$", r"$36$", r"$54$"], r"$6\cdot 72=432$, $432:18=24$.", lambda: F(only(n for n in range(1, 500) if math.gcd(n, 18) == 6 and math.lcm(n, 18) == 72))),
  Q(r"$1$ dan $100$ gacha sonlarning nechtasi $3$ ga bo'linadi, lekin $5$ ga bo'linmaydi?", r"$27$", [r"$26$", r"$30$", r"$33$"], r"$3$ ga $33$ tasi bo'linadi, ulardan $15$ ga bo'linadigani $6$ ta: $33-6=27$.", lambda: F(sum(n % 3 == 0 and n % 5 != 0 for n in range(1, 101)))),
  Q(r"$2^{50}$ ni $7$ ga bo'lgandagi qoldiqni toping.", r"$4$", [r"$1$", r"$2$", r"$6$"], r"$2^3=8$, qoldiq $1$. $50=3\cdot 16+2$, demak qoldiq $2^2=4$ niki bilan bir xil.", lambda: F(2**50 % 7)),
  Q(r"$57*$ uch xonali son $9$ ga bo'linadi. Yulduzcha o'rniga qaysi raqam turibdi?", r"$6$", [r"$3$", r"$4$", r"$9$"], r"Raqamlar yig'indisi $9$ ga bo'linishi kerak: $5+7=12$, eng yaqini $18$, demak $18-12=6$.", lambda: F(only(d for d in range(10) if (570+d) % 9 == 0))),
  Q(r"$120$ betli kitobni raqamlash uchun nechta raqam kerak?", r"$252$", [r"$120$", r"$240$", r"$262$"], r"Bir xonali $9$ ta, ikki xonali $90$ ta, uch xonali $21$ ta bet: $9+90\cdot 2+21\cdot 3=252$.", lambda: F(sum(len(str(i)) for i in range(1, 121)))),
  Q(r"$12$ ga ham, $18$ ga ham bo'linadigan eng kichik uch xonali sonni toping.", r"$108$", [r"$144$", r"$180$", r"$216$"], r"EKUK $36$. Uch xonali eng kichik karralisi: $36\cdot 3=108$.", lambda: F(min(n for n in range(100, 1000) if n % 12 == 0 and n % 18 == 0))),
])

T42 = topic(42, "Kasrlar ustida amallar (2-qism)", [
  H("Yig'indini ayirmalarga ajratish"),
  P("Ba'zi yig'indilarda har bir kasrni ikki kasr **ayirmasi** qilib yozsak, o'rtadagi hadlar qisqarib ketadi:"),
  FM(r"\frac{1}{n(n+1)}=\frac{1}{n}-\frac{1}{n+1}"),
  FM(r"\frac{1}{n(n+k)}=\frac{1}{k}\cdot\left(\frac{1}{n}-\frac{1}{n+k}\right)"),
  P(r"Masalan, $\frac{1}{1\cdot 2}+\frac{1}{2\cdot 3}+\frac{1}{3\cdot 4}=1-\frac{1}{4}=\frac{3}{4}$."),
  W(r"Ko'paytuvchilar orasidagi farq $2$ bo'lsa, natijani $2$ ga bo'lishni unutmang: $\frac{1}{3\cdot 5}=\frac{1}{2}\cdot\left(\frac{1}{3}-\frac{1}{5}\right)$."),
  H("Ko'p qavatli kasrlar"),
  FM(r"\frac{\frac{a}{b}}{\frac{c}{d}}=\frac{ad}{bc}"),
  P("Zanjirli kasrni **pastdan yuqoriga** hisoblaymiz: avval eng quyi maxraj, keyin undan yuqorisi."),
  H("Taqqoslashning tez usullari"),
  L([r"**Ko'paytirish:** $\frac{a}{b}$ va $\frac{c}{d}$ (hammasi musbat) o'rniga $ad$ va $bc$ ni taqqoslaymiz.",
     r"**Birgacha to'ldirish:** $\frac{7}{8}$ ga $\frac{1}{8}$, $\frac{8}{9}$ ga $\frac{1}{9}$ yetmaydi. Kamroq yetmagani katta."]),
  P(r"Katta sonli misollarda darrov ko'paytirmang — avval **umumiy ko'paytuvchi** yoki o'xshash qismni qidiring."),
], [
  EX(r"Hisoblang: $\frac{1}{2}+\frac{1}{6}+\frac{1}{12}+\frac{1}{20}$", [r"Maxrajlar: $1\cdot 2$, $2\cdot 3$, $3\cdot 4$, $4\cdot 5$.", r"Hadlar qisqaradi: $1-\frac{1}{5}=\frac{4}{5}$."], r"$\frac{4}{5}$"),
  EX(r"Hisoblang: $\frac{1+\frac{1}{2}}{2-\frac{1}{4}}$", [r"Surat: $1+\frac{1}{2}=\frac{3}{2}$, maxraj: $2-\frac{1}{4}=\frac{7}{4}$.", r"$\frac{3}{2}\cdot\frac{4}{7}=\frac{6}{7}$."], r"$\frac{6}{7}$"),
  EX(r"Hisoblang: $\left(1-\frac{1}{2}\right)\cdot\left(1-\frac{1}{3}\right)\cdot\left(1-\frac{1}{4}\right)\cdot\left(1-\frac{1}{5}\right)$", [r"$\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4}\cdot\frac{4}{5}$ — qo'shni surat va maxrajlar qisqaradi.", r"$\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4}\cdot\frac{4}{5}=\frac{1}{5}$."], r"$\frac{1}{5}$"),
  EX(r"Qaysi biri katta: $\frac{2025}{2026}$ mi yoki $\frac{2026}{2027}$ mi?", [r"Birgacha $\frac{1}{2026}$ va $\frac{1}{2027}$ yetmaydi.", r"$\frac{1}{2027}<\frac{1}{2026}$, ikkinchisiga kamroq yetmaydi."], r"$\frac{2026}{2027}$ katta"),
], [
  Q(r"Hisoblang: $\frac{1}{1\cdot 2}+\frac{1}{2\cdot 3}+\dots+\frac{1}{9\cdot 10}$", r"$0{,}9$", [r"$0{,}1$", r"$0{,}8$", r"$1{,}1$"], r"Hadlar qisqaradi, faqat boshi va oxiri qoladi: $1-\frac{1}{10}=0{,}9$.", lambda: sum(F(1, k*(k+1)) for k in range(1, 10))),
  Q(r"Hisoblang: $\frac{1}{1\cdot 3}+\frac{1}{3\cdot 5}+\frac{1}{5\cdot 7}+\frac{1}{7\cdot 9}$", r"$\frac{4}{9}$", [r"$\frac{8}{9}$", r"$\frac{1}{9}$", r"$\frac{4}{7}$"], r"$\frac{1}{2}\cdot\left(1-\frac{1}{9}\right)=\frac{4}{9}$.", lambda: sum(F(1, k*(k+2)) for k in (1, 3, 5, 7))),
  Q(r"Hisoblang: $2+\frac{1}{2+\frac{1}{2}}$", r"$2{,}4$", [r"$2{,}5$", r"$4{,}5$", r"$2{,}2$"], r"$2+\frac{1}{2}=\frac{5}{2}$, uning teskarisi $\frac{2}{5}$: $2+\frac{2}{5}=2{,}4$.", lambda: 2+1/(2+F(1, 2))),
  Q(r"Hisoblang: $\left(1+\frac{1}{2}\right)\left(1+\frac{1}{3}\right)\dots\left(1+\frac{1}{9}\right)$", r"$5$", [r"$4{,}5$", r"$9$", r"$10$"], r"$\frac{3}{2}\cdot\frac{4}{3}\cdot\dots\cdot\frac{10}{9}$ da faqat $\frac{10}{2}=5$ qoladi.", lambda: math.prod((1+F(1, k) for k in range(2, 10)), start=F(1))),
  Q(r"Hisoblang: $\frac{0{,}75+\frac{1}{4}}{1\frac{1}{2}-0{,}25}$", r"$0{,}8$", [r"$0{,}75$", r"$1{,}25$", r"$1$"], r"Surat $0{,}75+0{,}25=1$, maxraj $1{,}5-0{,}25=1{,}25$; $1:1{,}25=0{,}8$.", lambda: E(r"\frac{0{,}75+\frac{1}{4}}{1\frac{1}{2}-0{,}25}")),
  Q("Eng katta kasrni toping.", r"$\frac{10}{11}$", [r"$\frac{5}{6}$", r"$\frac{7}{8}$", r"$\frac{8}{9}$"], r"Birgacha eng kam yetmaydigani: $\frac{1}{11}$. Demak $\frac{10}{11}$ eng katta.", lambda: max(F(10, 11), F(5, 6), F(7, 8), F(8, 9))),
  Q(r"Hisoblang: $0{,}(3)+0{,}1(6)$", r"$0{,}5$", [r"$0{,}(4)$", r"$0{,}(49)$", r"$0{,}46$"], r"$0{,}(3)=\frac{1}{3}$, $0{,}1(6)=\frac{1}{6}$; $\frac{1}{3}+\frac{1}{6}=0{,}5$.", lambda: E(r"0{,}(3)+0{,}1(6)")),
  Q(r"$\frac{2}{3}<\frac{n}{12}<\frac{11}{12}$ shartni qanoatlantiradigan nechta natural $n$ bor?", r"$2$", [r"$1$", r"$3$", r"$4$"], r"$\frac{2}{3}=\frac{8}{12}$, demak $n$ soni $8$ va $11$ orasida: $9$ va $10$.", lambda: F(sum(F(2, 3) < F(n, 12) < F(11, 12) for n in range(1, 50)))),
  Q(r"Hisoblang: $\frac{2026}{2025}-\frac{1}{2025}$", r"$1$", [r"$\frac{1}{2025}$", r"$\frac{2024}{2025}$", r"$2025$"], r"$\frac{2026-1}{2025}=1$.", lambda: F(2026, 2025)-F(1, 2025)),
  Q(r"Hisoblang: $\frac{37\cdot 54-17}{37\cdot 53+20}$", r"$1$", [r"$\frac{54}{53}$", r"$\frac{17}{20}$", r"$2$"], r"$37\cdot 54=37\cdot 53+37$, shuning uchun surat: $37\cdot 53+37-17=37\cdot 53+20$ — maxrajga teng.", lambda: F(37*54-17, 37*53+20)),
])

T43 = topic(43, "Ratsional ko'rsatkichli daraja", [
  H("n-darajali ildiz"),
  P(r"$\sqrt[n]{a}$ — $n$-darajasi $a$ ga teng bo'lgan son. $\sqrt[3]{8}=2$, $\sqrt[4]{81}=3$."),
  L([r"$n$ **juft** bo'lsa, $a$ manfiy bo'lmasligi kerak va ildiz ham manfiy emas.", r"$n$ **toq** bo'lsa, istalgan son mumkin: $\sqrt[3]{-8}=-2$."]),
  H("Kasr ko'rsatkichli daraja"),
  P(r"$a>0$ bo'lsin. Kasr ko'rsatkichning maxraji — ildiz darajasi:"),
  FM(r"a^{\frac{m}{n}}=\sqrt[n]{a^m}, \qquad a^{-\frac{m}{n}}=\frac{1}{\sqrt[n]{a^m}}"),
  P(r"Hisoblashda **avval ildiz, keyin daraja** qulay: $27^{\frac{2}{3}}=(\sqrt[3]{27})^2=9$."),
  H("Xossalari butun ko'rsatkichdagidek"),
  FM(r"a^m\cdot a^n=a^{m+n}, \qquad \frac{a^m}{a^n}=a^{m-n}, \qquad (a^m)^n=a^{mn}"),
  FM(r"(ab)^n=a^n\cdot b^n, \qquad \left(\frac{a}{b}\right)^{-n}=\left(\frac{b}{a}\right)^n"),
  H("Ildizlarning xossalari"),
  FM(r"\sqrt[n]{a}\cdot\sqrt[n]{b}=\sqrt[n]{ab}, \qquad \sqrt[n]{\sqrt[k]{a}}=\sqrt[nk]{a}"),
  P(r"Har xil darajali ildizlarni taqqoslash uchun ularni **bir xil** darajaga keltiramiz: $\sqrt{2}=\sqrt[6]{8}$, $\sqrt[3]{3}=\sqrt[6]{9}$."),
  W(r"$a^{\frac{1}{2}}+b^{\frac{1}{2}}$ va $(a+b)^{\frac{1}{2}}$ — boshqa-boshqa ifodalar. Yig'indidan ildiz hadlab chiqmaydi."),
], [
  EX(r"Hisoblang: $8^{\frac{2}{3}}+16^{\frac{1}{4}}$", [r"$8^{\frac{2}{3}}=(\sqrt[3]{8})^2=4$, $16^{\frac{1}{4}}=2$.", r"$4+2=6$."], r"$6$"),
  EX(r"Hisoblang: $\left(\frac{27}{8}\right)^{-\frac{2}{3}}$", [r"Manfiy ko'rsatkich kasrni ag'daradi: $\left(\frac{8}{27}\right)^{\frac{2}{3}}$.", r"$\left(\frac{8}{27}\right)^{\frac{2}{3}}=\left(\frac{2}{3}\right)^2=\frac{4}{9}$."], r"$\frac{4}{9}$"),
  EX(r"$a>0$ bo'lsa, soddalashtiring: $\frac{a^{\frac{3}{4}}\cdot a^{\frac{1}{2}}}{a^{\frac{1}{4}}}$", [r"Ko'rsatkichlar: $\frac{3}{4}+\frac{1}{2}-\frac{1}{4}=1$.", r"$a^1=a$."], r"$a$"),
  EX(r"Qaysi biri katta: $\sqrt[3]{3}$ mi yoki $\sqrt{2}$ mi?", [r"$6$-darajali ildizga keltiramiz: $\sqrt[3]{3}=\sqrt[6]{9}$, $\sqrt{2}=\sqrt[6]{8}$.", r"$\sqrt[6]{9}>\sqrt[6]{8}$."], r"$\sqrt[3]{3}$ katta"),
], [
  Q(r"Hisoblang: $81^{\frac{3}{4}}$", r"$27$", [r"$9$", r"$36$", r"$243$"], r"$81^{\frac{3}{4}}=(\sqrt[4]{81})^3=3^3=27$.", lambda: F(only(k for k in range(1, 999) if k**4 == 81**3))),
  Q(r"Hisoblang: $32^{-\frac{2}{5}}$", r"$\frac{1}{4}$", [r"$-4$", r"$4$", r"$\frac{1}{8}$"], r"$32^{\frac{1}{5}}=2$, demak $2^{-2}=\frac{1}{4}$.", lambda: norm(32**-.4)),
  Q(r"$a>0$ bo'lsa, soddalashtiring: $a^{\frac{2}{3}}\cdot a^{\frac{1}{6}}$", r"$a^{\frac{5}{6}}$", [r"$a^{\frac{1}{9}}$", r"$a^{\frac{1}{3}}$", r"$a^{\frac{1}{2}}$"], r"Ko'rsatkichlar qo'shiladi: $\frac{2}{3}+\frac{1}{6}=\frac{5}{6}$.", lambda: E(r"a^{\frac{2}{3}}\cdot a^{\frac{1}{6}}")),
  Q(r"$a>0$ bo'lsa, soddalashtiring: $\left(a^{\frac{3}{4}}\right)^{\frac{8}{9}}$", r"$a^{\frac{2}{3}}$", [r"$a^{\frac{3}{2}}$", r"$a^{\frac{1}{3}}$", r"$a^{\frac{4}{3}}$"], r"Ko'rsatkichlar ko'payadi: $\frac{3}{4}\cdot\frac{8}{9}=\frac{2}{3}$.", lambda: E(r"\left(a^{\frac{3}{4}}\right)^{\frac{8}{9}}")),
  Q(r"Hisoblang: $\sqrt[3]{-64}+\sqrt[4]{81}$", r"$-1$", [r"$-7$", r"$1$", r"$7$"], r"$\sqrt[3]{-64}=-4$, $\sqrt[4]{81}=3$; $-4+3=-1$.", lambda: F(only(k for k in range(-20, 20) if k**3 == -64)+3)),
  Q(r"Hisoblang: $\frac{\sqrt[3]{54}}{\sqrt[3]{2}}$", r"$3$", [r"$\sqrt[3]{52}$", r"$9$", r"$27$"], r"$\sqrt[3]{54:2}=\sqrt[3]{27}=3$.", lambda: norm((54/2)**(1/3))),
  Q(r"$a>0$ bo'lsa, $\sqrt{a\cdot\sqrt[3]{a}}$ ni daraja ko'rinishida yozing.", r"$a^{\frac{2}{3}}$", [r"$a^{\frac{1}{6}}$", r"$a^{\frac{5}{6}}$", r"$a^{\frac{4}{3}}$"], r"Ildiz ostida $a\cdot a^{\frac{1}{3}}=a^{\frac{4}{3}}$. Kvadrat ildiz ko'rsatkichni $2$ ga bo'ladi: $\frac{4}{3}:2=\frac{2}{3}$.", lambda: E(r"\sqrt{a\cdot\sqrt[3]{a}}")),
  Q(r"$a>0$, $b>0$ bo'lsa, soddalashtiring: $\frac{a-b}{a^{\frac{1}{2}}-b^{\frac{1}{2}}}-b^{\frac{1}{2}}$", r"$a^{\frac{1}{2}}$", [r"$b^{\frac{1}{2}}$", r"$a^{\frac{1}{2}}-b^{\frac{1}{2}}$", r"$a-b$"], r"$a-b=(a^{\frac{1}{2}}-b^{\frac{1}{2}})(a^{\frac{1}{2}}+b^{\frac{1}{2}})$. Qisqartirsak, $a^{\frac{1}{2}}+b^{\frac{1}{2}}-b^{\frac{1}{2}}=a^{\frac{1}{2}}$.", lambda: E(r"\frac{a-b}{a^{\frac{1}{2}}-b^{\frac{1}{2}}}-b^{\frac{1}{2}}")),
  Q(r"Hisoblang: $\left(\frac{1}{16}\right)^{-0{,}75}+25^{0{,}5}$", r"$13$", [r"$9$", r"$17$", r"$33$"], r"$16^{\frac{3}{4}}=8$, $25^{\frac{1}{2}}=5$; $8+5=13$.", lambda: norm((1/16)**-.75+25**.5)),
  Q("Eng katta sonni toping.", r"$\sqrt[6]{28}$", [r"$\sqrt{2}$", r"$\sqrt{3}$", r"$\sqrt[3]{5}$"], r"$6$-darajali ildizga keltiramiz: $\sqrt{2}=\sqrt[6]{8}$, $\sqrt{3}=\sqrt[6]{27}$, $\sqrt[3]{5}=\sqrt[6]{25}$. Eng kattasi $\sqrt[6]{28}$.", lambda: norm(max(28**(1/6), 2**.5, 3**.5, 5**(1/3)))),
])

TOPICS = [T40, T41, T42, T43]
