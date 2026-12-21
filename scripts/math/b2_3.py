# 2-bo'lim, 31–35-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

def R(*xs): return [{'x': F(x)} for x in xs]

T31 = topic(31, "Sonning moduli. Modulli chiziqli tenglamalar", [
  H("Modul nima"),
  P(r"$|a|$ — son o'qida $a$ dan $0$ gacha bo'lgan **masofa**. Musbat son va nolning moduli o'ziga, manfiy sonniki qarama-qarshisiga teng: $|7|=7$, $|-7|=7$."),
  P(r"$|a-b|$ — $a$ va $b$ nuqtalar **orasidagi masofa**."),
  H("Xossalari"),
  FM(r"|a|\ge 0, \qquad |-a|=|a|, \qquad |ab|=|a|\cdot|b|, \qquad |a|^2=a^2"),
  W(r"$|a+b|$ har doim ham $|a|+|b|$ ga teng emas: $|5+(-3)|=2$, $|5|+|-3|=8$."),
  H("Modul belgisini ochish"),
  P(r"Modul ichidagi ifodaning ishorasiga qaraymiz. Masalan, $x<3$ bo'lsa, $x-3$ manfiy, demak $|x-3|$ o'rniga $3-x$ yozamiz."),
  H("Modulli tenglamalar"),
  TB(["Tenglama", "Yechish"], [
    [r"$|A|==c$, $c>0$", r"$A==c$ yoki $A==-c$"],
    [r"$|A|==0$", r"$A==0$"],
    [r"$|A|==c$, $c<0$", "ildizi yo'q"],
    [r"$|A|==|B|$", r"$A==B$ yoki $A==-B$"],
    [r"$|A|==B$", r"$A==B$ yoki $A==-B$, bunda $B\ge 0$ bo'lishi shart"],
  ]),
  W(r"Oxirgi turda topilgan ildizlarni **albatta tekshiring**: o'ng tomon manfiy chiqsa, bu ildiz chet ildiz."),
], [
  EX(r"Hisoblang: $|3-8|-|-2|\cdot|4|$", [r"$|3-8|=5$, $|-2|\cdot|4|=8$.", r"$5-8=-3$."], r"$-3$"),
  EX(r"Tenglamani yeching: $|2x-3|==7$", [r"$2x-3==7$ dan $x==5$.", r"$2x-3==-7$ dan $x==-2$."], r"$-2$ va $5$", R(5, -2)),
  EX(r"Tenglamani yeching: $|x-1|==2x-5$", [r"$x-1==2x-5$ dan $x==4$. Tekshiruv: $2\cdot 4-5=3$, musbat — mos.", r"$x-1==5-2x$ dan $3x==6$, $x$ ning qiymati $2$ chiqadi. Tekshiruv: $2\cdot 2-5=-1$, manfiy — chet ildiz."], r"$4$", R(4, 2)),
  EX(r"Tenglamani yeching: $|x+2|==|x-6|$", [r"Ishoralar bir xil bo'lsa, $x$ qisqarib, $2$ va $-6$ teng bo'lib qoladi — ildiz yo'q.", r"$x+2==-(x-6)$ dan $2x==4$, $x==2$.", r"Ma'nosi: $x$ nuqta $-2$ va $6$ dan bir xil uzoqlikda, ya'ni o'rtasida."], r"$2$", R(2)),
], [
  Q(r"Hisoblang: $|-9|-|2-7|+|-1|$", r"$5$", [r"$-5$", r"$3$", r"$15$"], r"$9-5+1=5$.", lambda: abs(-9)-abs(2-7)+abs(-1)),
  Q(r"$|x|==6$ tenglamaning ildizlarini toping.", r"$-6$ va $6$", [r"$0$ va $6$", r"Faqat $6$", "Ildizi yo'q"], r"Noldan $6$ birlik uzoqda ikkita nuqta bor: $-6$ va $6$.", lambda: va(roots("|x|==6")), R(6, -6)),
  Q(r"$|x-4|==3$ tenglamaning ildizlarini toping.", r"$1$ va $7$", [r"$-1$ va $7$", r"$-7$ va $-1$", r"Faqat $7$"], r"$x-4==3$ dan $x==7$; $x-4==-3$ dan $x==1$.", lambda: va(roots("|x-4|==3")), R(7, 1)),
  Q(r"$|3x+6|==0$ tenglamani yeching.", r"$-2$", [r"$0$", r"$2$", "Ildizi yo'q"], r"Modul nolga teng bo'lsa, ichi ham nol: $3x+6==0$, $x==-2$.", lambda: only(roots("|3x+6|==0")), R(-2)),
  Q(r"$|2x-5|==-3$ tenglamaning ildizlarini toping.", "Ildizi yo'q", [r"$1$", r"$1$ va $4$", r"$4$"], "Modul manfiy bo'la olmaydi, shuning uchun ildiz yo'q.", lambda: "Ildizi yo'q" if not roots("|2x-5|==-3") else None),
  Q(r"$|2x+1|==9$ tenglama ildizlarining yig'indisini toping.", r"$-1$", [r"$-9$", r"$1$", r"$9$"], r"$2x+1==9$ dan $x==4$; $2x+1==-9$ dan $x==-5$. Yig'indi: $4-5=-1$.", lambda: sum(roots("|2x+1|==9")), R(4, -5)),
  Q(r"$|x-2|==|x+8|$ tenglamani yeching.", r"$-3$", [r"$3$", r"$5$", "Ildizi yo'q"], r"$x-2==-(x+8)$, $2x==-6$, $x==-3$. Bu $2$ va $-8$ ning o'rtasi.", lambda: only(roots("|x-2|==|x+8|")), R(-3)),
  Q(r"$|x+3|==2x$ tenglamaning ildizlarini toping.", r"$3$", [r"$-1$ va $3$", r"$-1$", "Ildizi yo'q"], r"$x+3==2x$ dan $x==3$. $x+3==-2x$ dan $x==-1$, lekin unda o'ng tomon manfiy — chet ildiz.", lambda: only(roots("|x+3|==2x")), R(3, -1)),
  Q(r"$x<2$ bo'lsa, $|x-2|+x$ ni soddalashtiring.", r"$2$", [r"$-2$", r"$2x-2$", r"$2x+2$"], r"$x-2$ manfiy, shuning uchun modul $2-x$ ga teng: $2-x+x=2$.", lambda: only({abs(F(k, 4)-2)+F(k, 4) for k in range(-80, 8)}), sol=["$x<2$"]),
  Q(r"$|x-1|+|x-5|==4$ tenglamaning nechta butun ildizi bor?", r"$5$", [r"$1$", r"$2$", r"$4$"], r"$1$ va $5$ gacha masofalar yig'indisi $4$ — bu $1$ dan $5$ gacha bo'lgan hamma nuqtada bajariladi. Butunlari: $1$, $2$, $3$, $4$, $5$.", lambda: F(sum(abs(x-1)+abs(x-5) == 4 for x in range(-100, 100))), R(3)),
])

T32 = topic(32, "Modulli tengsizliklar. Modulli funksiya grafigi", [
  H("Asosiy qoida"),
  P(r"$|x|<a$ — noldan $a$ dan **yaqin** nuqtalar, $|x|>a$ — $a$ dan **uzoq** nuqtalar ($a>0$)."),
  TB(["Tengsizlik", "Yechim"], [
    [r"$|x|<3$", r"$-3<x<3$ — bitta oraliq"],
    [r"$|x|>3$", r"$x<-3$ yoki $x>3$ — ikkita oraliq"],
  ]),
  P(r"Modul ichida ifoda bo'lsa ham xuddi shunday: $|2x-1|\le 5$ o'rniga $-5\le 2x-1\le 5$ yozamiz."),
  H("O'ng tomon manfiy yoki nol bo'lsa"),
  L([r"$|x|<-2$ — yechimi yo'q, chunki modul manfiy bo'lmaydi.", r"$|x|>-2$ — istalgan son.", r"$|x-4|\le 0$ — faqat $x==4$."]),
  W(r"$|x|>3$ ni $-3>x>3$ deb yozmang: bir vaqtda $-3$ dan kichik va $3$ dan katta son yo'q. So'z bilan «yoki» yoziladi."),
  H(r"Modulli funksiya grafigi"),
  P(r"$y==|x|$ grafigi — uchi $(0;0)$ da bo'lgan burchak. $y==|x-a|+b$ grafigida burchak uchi $(a;b)$ nuqtaga suriladi."),
  G(["|x|", "|x-2|-1"], (-4, 5), (-2, 4), [(0, 0), (2, -1)]),
  P(r"Ikkinchi grafik $Ox$ o'qini $|x-2|==1$ tenglama ildizlarida — $1$ va $3$ da kesadi. Uchi — funksiyaning eng kichik qiymati, u $-1$ ga teng."),
], [
  EX(r"Tengsizlikni yeching: $|x-3|<5$", [r"$-5<x-3<5$.", r"$3$ ni qo'shamiz: $-2<x<8$."], r"$(-2;8)$", sol=["$-2<x<8$"]),
  EX(r"Tengsizlikni yeching: $|2x+1|\ge 7$", [r"$2x+1\ge 7$ dan $x\ge 3$.", r"$2x+1\le -7$ dan $x\le -4$."], r"$(-\infty;-4]\cup[3;+\infty)$", sol=[r"$x\le -4$ yoki $x\ge 3$", r"$x\ge 3$", r"$x\le -4$"]),
  EX(r"$|x+1|\le 3$ tengsizlikning nechta butun yechimi bor?", [r"$-3\le x+1\le 3$.", r"$-4\le x\le 2$.", r"Butun sonlar soni: $2-(-4)+1=7$."], r"$7$ ta", sol=[r"$-4\le x\le 2$"]),
  EX(r"$y==|x+3|-2$ funksiyaning eng kichik qiymatini va u qayerda erishilishini toping.", [r"Modulning eng kichik qiymati $0$, u $x==-3$ da.", r"$0-2=-2$."], r"$-2$, $x==-3$ da", {'x': -3, 'y': -2}),
], [
  IQ(r"Tengsizlikni yeching: $|x|<4$", r"$(-4;4)$", [r"$(-\infty;4)$", r"$(-\infty;-4)\cup(4;+\infty)$", r"$[-4;4]$"], r"$-4<x<4$.", "$|x|<4$"),
  IQ(r"Tengsizlikni yeching: $|x-2|\le 6$", r"$[-4;8]$", [r"$[-8;4]$", r"$(-\infty;8]$", r"$(-4;8)$"], r"$-6\le x-2\le 6$, demak $-4\le x\le 8$.", r"$|x-2|\le 6$"),
  IQ(r"Tengsizlikni yeching: $|x+1|>3$", r"$(-\infty;-4)\cup(2;+\infty)$", [r"$(-4;2)$", r"$(-\infty;-2)\cup(4;+\infty)$", r"$(2;+\infty)$"], r"$x+1>3$ dan $x>2$; $x+1<-3$ dan $x<-4$.", "$|x+1|>3$", ["$x>2$", "$x<-4$"]),
  IQ(r"Tengsizlikni yeching: $|3x-6|<9$", r"$(-1;5)$", [r"$(-5;1)$", r"$(-3;3)$", r"$(1;5)$"], r"$-9<3x-6<9$, $-3<3x<15$, $-1<x<5$.", "$|3x-6|<9$"),
  IQ(r"Tengsizlikni yeching: $|x-5|<-1$", "Yechimi yo'q", ["Istalgan son", r"$(4;6)$", r"$(-\infty;4)$"], "Modul manfiy sondan kichik bo'la olmaydi.", "$|x-5|<-1$"),
  IQ(r"Tengsizlikni yeching: $|2x-7|>-3$", "Istalgan son", ["Yechimi yo'q", r"$(2;5)$", r"$(5;+\infty)$"], "Modul doim manfiy emas, demak har qanday manfiy sondan katta.", "$|2x-7|>-3$"),
  Q(r"$|2x-1|\le 7$ tengsizlikning nechta butun yechimi bor?", r"$8$", [r"$6$", r"$7$", r"$9$"], r"$-7\le 2x-1\le 7$, $-6\le 2x\le 8$, $-3\le x\le 4$. Soni: $4-(-3)+1=8$.", lambda: F(sum(abs(2*x-1) <= 7 for x in range(-99, 99))), sol=[r"$-3\le x\le 4$"]),
  Q(r"$y==|x-5|+3$ funksiyaning eng kichik qiymatini toping.", r"$3$", [r"$-5$", r"$5$", r"$8$"], r"$x==5$ da modul nolga teng, qiymat $0+3=3$.", lambda: min(abs(F(k, 4)-5)+3 for k in range(-200, 200)), {'x': 5, 'y': 3}),
  Q(r"$y==|x+4|-1$ funksiya grafigining uchi qaysi nuqtada?", r"$(-4;-1)$", [r"$(-4;1)$", r"$(4;-1)$", r"$(4;1)$"], r"Modul $x==-4$ da nolga teng, bunda $y==-1$.", lambda: pt(*min(((F(k, 4), abs(F(k, 4)+4)-1) for k in range(-200, 200)), key=lambda p: p[1])), {'x': -4, 'y': -1}),
  Q(r"$2<|x|\le 5$ tengsizlikning nechta butun yechimi bor?", r"$6$", [r"$3$", r"$4$", r"$8$"], r"Moduli $3$, $4$ yoki $5$ bo'lgan sonlar: $-5$, $-4$, $-3$, $3$, $4$, $5$.", lambda: F(sum(2 < abs(x) <= 5 for x in range(-99, 99)))),
])

T33 = topic(33, "Kvadrat ildizlar", [
  H("Arifmetik kvadrat ildiz"),
  P(r"$\sqrt{a}$ — kvadrati $a$ ga teng bo'lgan **manfiy bo'lmagan** son: $\sqrt{49}=7$, $\sqrt{0{,}09}=0{,}3$. U faqat $a\ge 0$ da mavjud."),
  W(r"$\sqrt{49}=7$, $-7$ emas. $x^2==49$ tenglamaning esa ikkita ildizi bor: $7$ va $-7$. Bu ikki savolni adashtirmang."),
  H("Xossalari"),
  FM(r"\sqrt{ab}=\sqrt{a}\cdot\sqrt{b}, \qquad \sqrt{\frac{a}{b}}=\frac{\sqrt{a}}{\sqrt{b}}, \qquad \sqrt{a^2}=|a|"),
  P(r"Oxirgisida modul muhim: $\sqrt{(-5)^2}=5$."),
  W(r"Yig'indining ildizi ildizlar yig'indisiga teng emas: $\sqrt{9+16}=5$, $\sqrt{9}+\sqrt{16}=7$."),
  H("Ko'paytuvchini ildizdan chiqarish"),
  FM(r"\sqrt{72}=\sqrt{36\cdot 2}=6\sqrt{2}, \qquad 3\sqrt{5}=\sqrt{45}"),
  P(r"O'xshash ildizlar qo'shiladi: $5\sqrt{3}-2\sqrt{3}=3\sqrt{3}$. Ildizlarni taqqoslash uchun ko'paytuvchini ildiz ostiga kiritamiz."),
  H("Maxrajni ildizdan qutqarish"),
  FM(r"\frac{6}{\sqrt{3}}=\frac{6\sqrt{3}}{3}=2\sqrt{3}, \qquad \frac{1}{\sqrt{5}-2}=\frac{\sqrt{5}+2}{5-4}=\sqrt{5}+2"),
  P("Ikkinchisida surat va maxrajni **qo'shmasiga** ko'paytirib, kvadratlar ayirmasi formulasini qo'lladik."),
  H("Murakkab ildiz"),
  P(r"$\sqrt{7+4\sqrt{3}}$ da ildiz ostini to'la kvadratga keltiramiz: $7+4\sqrt{3}=(2+\sqrt{3})^2$, demak $\sqrt{7+4\sqrt{3}}=2+\sqrt{3}$."),
], [
  EX(r"Soddalashtiring: $\sqrt{50}+\sqrt{18}-\sqrt{8}$", [r"$\sqrt{50}=5\sqrt{2}$, $\sqrt{18}=3\sqrt{2}$, $\sqrt{8}=2\sqrt{2}$.", r"$5\sqrt{2}+3\sqrt{2}-2\sqrt{2}=6\sqrt{2}$."], r"$6\sqrt{2}$"),
  EX(r"Hisoblang: $(\sqrt{7}-\sqrt{3})(\sqrt{7}+\sqrt{3})$", [r"Kvadratlar ayirmasi: $(\sqrt{7})^2-(\sqrt{3})^2=7-3$.", r"$7-3=4$."], r"$4$"),
  EX(r"Maxrajni ildizdan qutqaring: $\frac{4}{3-\sqrt{5}}$", [r"Surat va maxrajni $3+\sqrt{5}$ ga ko'paytiramiz: $\frac{4(3+\sqrt{5})}{9-5}$.", r"$\frac{4(3+\sqrt{5})}{9-5}=3+\sqrt{5}$."], r"$3+\sqrt{5}$"),
  EX(r"Qaysi biri katta: $3\sqrt{5}$ mi yoki $2\sqrt{11}$ mi?", [r"$3\sqrt{5}=\sqrt{45}$, $2\sqrt{11}=\sqrt{44}$.", r"$\sqrt{45}>\sqrt{44}$."], r"$3\sqrt{5}$ katta"),
], [
  Q(r"Hisoblang: $\sqrt{0{,}64}+\sqrt{1{,}44}$", r"$2$", [r"$0{,}2$", r"$1{,}44$", r"$2{,}08$"], r"$0{,}8+1{,}2=2$.", lambda: E(r"\sqrt{0{,}64}+\sqrt{1{,}44}")),
  Q(r"Soddalashtiring: $\sqrt{75}-\sqrt{12}$", r"$3\sqrt{3}$", [r"$\sqrt{63}$", r"$7\sqrt{3}$", r"$5\sqrt{3}$"], r"$5\sqrt{3}-2\sqrt{3}=3\sqrt{3}$.", lambda: norm(75**.5-12**.5)),
  Q(r"Hisoblang: $\sqrt{8}\cdot\sqrt{18}$", r"$12$", [r"$6$", r"$26$", r"$144$"], r"$\sqrt{8\cdot 18}=\sqrt{144}=12$.", lambda: root2(8*18)),
  Q(r"Hisoblang: $(2\sqrt{3})^2-\sqrt{(-4)^2}$", r"$8$", [r"$2$", r"$16$", r"$32$"], r"$(2\sqrt{3})^2=4\cdot 3=12$, $\sqrt{(-4)^2}=4$; $12-4=8$.", lambda: 12-root2(16)),
  Q(r"Hisoblang: $(\sqrt{5}+1)^2-2\sqrt{5}$", r"$6$", [r"$4$", r"$5$", r"$26$"], r"$5+2\sqrt{5}+1-2\sqrt{5}=6$.", lambda: (5**.5+1)**2-2*5**.5),
  Q(r"Maxrajni ildizdan qutqaring: $\frac{10}{\sqrt{5}}$", r"$2\sqrt{5}$", [r"$\sqrt{5}$", r"$5\sqrt{2}$", r"$10\sqrt{5}$"], r"$\frac{10\sqrt{5}}{5}=2\sqrt{5}$.", lambda: norm(10/5**.5)),
  Q(r"Hisoblang: $\frac{1}{\sqrt{3}-\sqrt{2}}-\sqrt{3}$", r"$\sqrt{2}$", [r"$-\sqrt{2}$", r"$1$", r"$2\sqrt{3}$"], r"$\frac{1}{\sqrt{3}-\sqrt{2}}=\sqrt{3}+\sqrt{2}$, $\sqrt{3}$ ni ayirsak, $\sqrt{2}$ qoladi.", lambda: norm(1/(3**.5-2**.5)-3**.5)),
  Q(r"$a<0$ bo'lsa, $\sqrt{a^2}+a$ ni soddalashtiring.", r"$0$", [r"$-2a$", r"$2a$", r"$a^2+a$"], r"$\sqrt{a^2}=|a|$. Manfiy $a$ da modul $-a$ ga teng: $-a+a=0$.", lambda: only({root2(F(a*a))+a for a in range(-20, 0)})),
  Q(r"Hisoblang: $\sqrt{9-4\sqrt{5}}$", r"$\sqrt{5}-2$", [r"$2-\sqrt{5}$", r"$3-2\sqrt{5}$", r"$\sqrt{5}+2$"], r"$9-4\sqrt{5}=(\sqrt{5}-2)^2$. $\sqrt{5}>2$, shuning uchun ildiz $\sqrt{5}-2$ ga teng (ildiz manfiy bo'lmaydi).", lambda: norm((9-4*5**.5)**.5)),
  Q(r"$x$ ning qanday qiymatlarida $\sqrt{2x-6}$ ma'noga ega?", r"$[3;+\infty)$", [r"$(3;+\infty)$", r"$(-\infty;3]$", r"$[-3;+\infty)$"], r"$2x-6\ge 0$, demak $x\ge 3$.",
    lambda: only(o for o in (r"$[3;+\infty)$", r"$(3;+\infty)$", r"$(-\infty;3]$", r"$[-3;+\infty)$") if xset(o) == tuple(at(r"\sqrt{2x-6}", {'x': x}) is not None for x in GRID)), sol=[r"$x\ge 3$"]),
])

T34 = topic(34, "Chala kvadrat tenglamalar", [
  H("Ta'rif"),
  P(r"$ax^2+bx+c==0$ ($a\ne 0$) — **kvadrat tenglama**. $b$ yoki $c$ (yoki ikkalasi) nolga teng bo'lsa, u **chala** deyiladi va formulasiz yechiladi."),
  H("Uch tur"),
  TB(["Turi", "Yechish"], [
    [r"$ax^2==0$", r"$x==0$"],
    [r"$ax^2+c==0$", r"$x^2==-\frac{c}{a}$; o'ng tomon musbat bo'lsa ikkita ildiz, manfiy bo'lsa ildizi yo'q"],
    [r"$ax^2+bx==0$", r"$x(ax+b)==0$; $x==0$ yoki $x==-\frac{b}{a}$"],
  ]),
  W(r"$x^2==9$ da ildizlar **ikkita**: $3$ va $-3$. Manfiysini unutmang."),
  W(r"$3x^2==12x$ ni $x$ ga bo'lib yubormang — $0$ ildizi yo'qoladi. Hammasini bir tomonga o'tkazib, $x$ ni qavsdan chiqaring."),
  H("Ildizlar haqida tez xulosalar"),
  L([r"$ax^2+c==0$ ning ildizlari **qarama-qarshi** sonlar, yig'indisi $0$.",
     r"$ax^2+bx==0$ ning bitta ildizi **doim** $0$, demak ildizlar ko'paytmasi $0$.",
     r"$(x-m)^2==k$ ko'rinishidagi tenglama ham shu usulda yechiladi: $x-m$ ildizdan chiqariladi."]),
], [
  EX(r"Tenglamani yeching: $2x^2-50==0$", [r"$2x^2==50$, $x^2==25$.", r"$x==5$ yoki $x==-5$."], r"$-5$ va $5$", R(5, -5)),
  EX(r"Tenglamani yeching: $3x^2==12x$", [r"$3x^2-12x==0$, $3x(x-4)==0$.", r"$x==0$ yoki $x==4$."], r"$0$ va $4$", R(0, 4)),
  EX(r"Tenglamani yeching: $x^2+16==0$", [r"$x^2==-16$.", "Sonning kvadrati manfiy bo'lmaydi."], "Haqiqiy ildizi yo'q"),
  EX(r"Tenglamani yeching: $(x-3)^2==16$", [r"$x-3==4$ dan $x==7$.", r"$x-3==-4$ dan $x==-1$."], r"$-1$ va $7$", R(7, -1)),
], [
  Q(r"$x^2-36==0$ tenglamani yeching.", r"$-6$ va $6$", [r"$-18$ va $18$", r"$0$ va $36$", r"Faqat $6$"], r"$x^2==36$, $x==6$ yoki $x==-6$.", lambda: va(quad("x^2-36==0")), R(6, -6)),
  Q(r"$x^2+7x==0$ tenglamani yeching.", r"$-7$ va $0$", [r"$-7$ va $7$", r"$0$ va $7$", r"Faqat $-7$"], r"$x(x+7)==0$, $x==0$ yoki $x==-7$.", lambda: va(quad("x^2+7x==0")), R(0, -7)),
  Q(r"$4x^2-9==0$ tenglamani yeching.", r"$-1{,}5$ va $1{,}5$", [r"$-2{,}25$ va $2{,}25$", r"$-3$ va $3$", r"Faqat $1{,}5$"], r"$x^2==\frac{9}{4}$, $x==1{,}5$ yoki $x==-1{,}5$.", lambda: va(quad("4x^2-9==0")), R('1.5', '-1.5')),
  Q("Qaysi tenglamaning haqiqiy ildizi yo'q?", r"$x^2+4==0$", [r"$x^2-4==0$", r"$x^2+4x==0$", r"$4x^2==0$"], r"$x^2==-4$ bo'lishi mumkin emas. Qolganlarining ildizi bor.", lambda: "$"+only(q for q in ("x^2+4==0", "x^2-4==0", "x^2+4x==0", "4x^2==0") if not quad(q))+"$"),
  Q(r"$5x^2==20x$ tenglama ildizlarining yig'indisini toping.", r"$4$", [r"$0$", r"$5$", r"$20$"], r"$5x(x-4)==0$: $x==0$ yoki $x==4$. Yig'indi: $0+4=4$.", lambda: sum(quad("5x^2==20x")), R(0, 4)),
  Q(r"$(x+2)^2==25$ tenglamani yeching.", r"$-7$ va $3$", [r"$-3$ va $7$", r"$-5$ va $5$", r"Faqat $3$"], r"$x+2==5$ dan $x==3$; $x+2==-5$ dan $x==-7$.", lambda: va(quad("(x+2)^2==25")), R(3, -7)),
  Q(r"$(x-1)(x+1)==2x^2-10$ tenglamani yeching.", r"$-3$ va $3$", [r"$-1$ va $1$", r"$-9$ va $9$", r"Faqat $3$"], r"$x^2-1==2x^2-10$, $x^2==9$: $x==3$ yoki $x==-3$.", lambda: va(quad("(x-1)(x+1)==2x^2-10")), R(3, -3)),
  Q(r"$3x^2-15==0$ tenglamaning musbat ildizini toping.", r"$\sqrt{5}$", [r"$\sqrt{3}$", r"$3\sqrt{5}$", r"$5$"], r"$x^2==5$, musbat ildizi $\sqrt{5}$.", lambda: max(quad("3x^2-15==0")), [{'x': 5**.5}]),
  Q(r"$a$ ning qanday qiymatida $x^2+(a-4)x-9==0$ tenglamaning ildizlari qarama-qarshi sonlar bo'ladi?", r"$4$", [r"$-4$", r"$0$", r"$9$"], r"$x$ li had bo'lmasligi kerak: $a-4==0$, $a==4$. Shunda $x^2==9$.", lambda: only(a for a in range(-20, 21) if sum(quad(f"x^2+({a}-4)x-9==0")) == 0), {'a': 4, 'x': 3}),
  Q(r"Kvadratning tomoni $2$ marta orttirilganda yuzi $48$ sm$^2$ ga ko'paydi. Dastlabki tomon necha sm?", r"$4$", [r"$6$", r"$8$", r"$12$"], r"$(2x)^2-x^2==48$, $3x^2==48$, $x^2==16$, $x==4$.", lambda: max(quad("(2x)^2-x^2==48")), R(4)),
])

T35 = topic(35, "Kvadrat tenglamalar", [
  H("Diskriminant va ildizlar formulasi"),
  P(r"$ax^2+bx+c==0$ tenglamada avval **diskriminant** hisoblanadi, keyin ildizlar topiladi:"),
  FM(r"D==b^2-4ac, \qquad x_{1,2}==\frac{-b\pm\sqrt{D}}{2a}"),
  TB(["Diskriminant", "Haqiqiy ildizlar"], [
    [r"$D>0$", "ikkita har xil"], [r"$D==0$", r"bitta (ikki karrali): $x==-\frac{b}{2a}$"], [r"$D<0$", "yo'q"],
  ]),
  H("Juft koeffitsiyent uchun qulay usul"),
  P(r"$b$ juft bo'lsa, yarmi bilan ishlash oson: $k==\frac{b}{2}$ deb olsak,"),
  FM(r"D_1==k^2-ac, \qquad x_{1,2}==\frac{-k\pm\sqrt{D_1}}{a}"),
  H("Og'zaki yechish"),
  L([r"Koeffitsiyentlar yig'indisi $a+b+c==0$ bo'lsa, bitta ildiz $1$, ikkinchisi $\frac{c}{a}$.",
     r"$a-b+c==0$ bo'lsa, bitta ildiz $-1$, ikkinchisi $-\frac{c}{a}$."]),
  W(r"Diskriminantda ishoraga ehtiyot bo'ling: $c$ manfiy bo'lsa, $-4ac$ **musbat** chiqadi. $2x^2-3x-5==0$ da $(-3)^2-4\cdot 2\cdot(-5)=9+40=49$."),
  P("Tenglama standart ko'rinishda bo'lmasa, avval qavslarni ochib, hammasini chap tomonga o'tkazing."),
], [
  EX(r"Tenglamani yeching: $x^2-5x+6==0$", [r"$D$ ning qiymati: $(-5)^2-4\cdot 1\cdot 6=1$.", r"$\frac{5+1}{2}=3$ va $\frac{5-1}{2}=2$."], r"$2$ va $3$", R(2, 3)),
  EX(r"Tenglamani yeching: $2x^2-3x-5==0$", [r"$(-3)^2-4\cdot 2\cdot(-5)=49$, ildizi $\sqrt{49}=7$.", r"$\frac{3+7}{4}=2{,}5$ va $\frac{3-7}{4}=-1$."], r"$-1$ va $2{,}5$", R(-1, '2.5')),
  EX(r"$m$ ning qanday qiymatida $x^2-6x+m==0$ tenglama bitta ildizga ega?", [r"$D==36-4m$ nolga teng bo'lishi kerak.", r"$36-4m==0$, $m==9$."], r"$m==9$", {'m': 9, 'x': 3, 'D': 0}),
  EX(r"Og'zaki yeching: $7x^2-10x+3==0$", [r"Koeffitsiyentlar yig'indisi: $7-10+3=0$, demak $x==1$.", r"Ikkinchi ildiz $x==\frac{3}{7}$."], r"$1$ va $\frac{3}{7}$", R(1, '3/7')),
], [
  Q(r"$x^2-7x+10==0$ tenglamani yeching.", r"$2$ va $5$", [r"$-5$ va $-2$", r"$1$ va $10$", r"$-2$ va $5$"], r"$49-40=9$: $\frac{7+3}{2}=5$, $\frac{7-3}{2}=2$.", lambda: va(quad("x^2-7x+10==0")), R(2, 5)),
  Q(r"$x^2+2x-15==0$ tenglamani yeching.", r"$-5$ va $3$", [r"$-3$ va $5$", r"$-15$ va $1$", r"$3$ va $5$"], r"$1+15=16$ (yarim koeffitsiyent bilan): $-1+4=3$, $-1-4=-5$.", lambda: va(quad("x^2+2x-15==0")), R(3, -5)),
  Q(r"$3x^2-5x+4==0$ tenglamaning diskriminantini toping.", r"$-23$", [r"$-7$", r"$23$", r"$73$"], r"$(-5)^2-4\cdot 3\cdot 4=25-48=-23$.", lambda: 25-48),
  Q(r"$2x^2+5x-3==0$ tenglamaning musbat ildizini toping.", r"$0{,}5$", [r"$1$", r"$1{,}5$", r"$3$"], r"$25+24=49$, $\frac{-5+7}{4}=0{,}5$.", lambda: max(quad("2x^2+5x-3==0")), R('0.5', -3)),
  Q("Qaysi tenglamaning haqiqiy ildizi yo'q?", r"$x^2-2x+5==0$", [r"$x^2-2x-5==0$", r"$x^2-2x+1==0$", r"$x^2+5x+2==0$"], r"$(-2)^2-4\cdot 5=-16$ — diskriminant manfiy.", lambda: "$"+only(q for q in ("x^2-2x+5==0", "x^2-2x-5==0", "x^2-2x+1==0", "x^2+5x+2==0") if not quad(q))+"$"),
  Q(r"$x^2+kx+25==0$ tenglama bitta ildizga ega bo'ladigan musbat $k$ ni toping.", r"$10$", [r"$5$", r"$20$", r"$25$"], r"$k^2-100==0$, musbat qiymat $k==10$.", lambda: F(only(k for k in range(1, 101) if len(quad(f"x^2+{k}x+25==0")) == 1)), {'k': 10, 'x': -5}),
  Q(r"$(x-2)(x+3)==6$ tenglamani yeching.", r"$-4$ va $3$", [r"$-3$ va $2$", r"$-3$ va $4$", r"$3$ va $8$"], r"$x^2+x-6==6$, $x^2+x-12==0$: $x==3$ yoki $x==-4$.", lambda: va(quad("(x-2)(x+3)==6")), R(3, -4)),
  Q(r"$x^2-4x+1==0$ tenglamaning katta ildizini toping.", r"$2+\sqrt{3}$", [r"$2-\sqrt{3}$", r"$2+\sqrt{5}$", r"$4+\sqrt{3}$"], r"Yarim koeffitsiyent bilan: $4-1=3$, ildizlar $2+\sqrt{3}$ va $2-\sqrt{3}$.", lambda: max(quad("x^2-4x+1==0")), [{'x': 2+3**.5}]),
  Q(r"Ketma-ket ikki natural sonning ko'paytmasi $132$. Ularning yig'indisini toping.", r"$23$", [r"$21$", r"$24$", r"$25$"], r"$x(x+1)==132$, $x^2+x-132==0$, $x==11$. $11+12=23$.", lambda: F(only(2*n+1 for n in range(1, 200) if n*(n+1) == 132)), R(11)),
  Q(r"To'g'ri to'rtburchakning bo'yi enidan $4$ sm uzun, yuzi $96$ sm$^2$. Perimetrini toping (sm).", r"$40$", [r"$20$", r"$36$", r"$44$"], r"$x(x+4)==96$, $x^2+4x-96==0$, $x==8$. Perimetr: $2\cdot(8+12)=40$.", lambda: 2*(2*max(quad("x(x+4)==96"))+4), R(8)),
])

TOPICS = [T31, T32, T33, T34, T35]
