# 3-bo'lim, 49–52-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

def R(*xs): return [{'x': F(x)} for x in xs]

def rts(eq):
    """Irratsional/darajali tenglamaning GRID dagi ildizlari (aniqlanish sohasi hisobga olinadi)."""
    l, r = eq.split('==')
    return [x for x in GRID if at(l, {'x': x}) is not None and at(l, {'x': x}) == at(r, {'x': x})]

def parity(e):
    ps = [(at(e, {'x': x}), at(e, {'x': -x})) for x in GRID if x > 0]
    ps = [p for p in ps if None not in p]
    return 'juft' if all(a == b for a, b in ps) else 'toq' if all(a == -b for a, b in ps) else None

T49 = topic(49, "Aralashmaga oid masalalar", [
  H("Konsentratsiya"),
  P(r"Eritmaning **konsentratsiyasi** — undagi sof modda massasining butun eritma massasiga nisbati, odatda foizda beriladi. $200$ g eritmada $30$ g tuz bo'lsa: $\frac{30}{200}=15\%$."),
  FM(r"m==M\cdot\frac{p}{100}"),
  P(r"Bunda $M$ — eritma, $m$ — sof modda massasi, $p$ — foiz."),
  W("Butun massa — modda **va** erituvchi yig'indisi. $40$ g tuz $160$ g suvda eritilsa, eritma $200$ g, $160$ g emas."),
  H("Aralashtirish"),
  P("Ikki eritma aralashganda **massalar** ham, **sof moddalar** ham qo'shiladi. Foizlarni qo'shib yoki o'rtachasini olib bo'lmaydi."),
  H("Nima o'zgarmaydi"),
  L(["**Suv qo'shilsa yoki bug'lansa** — sof modda massasi o'zgarmaydi.", "**Sof modda qo'shilsa** — suv massasi o'zgarmaydi.", "**Quritishda** (meva, qo'ziqorin) — quruq modda massasi o'zgarmaydi."]),
  H("«Krest» usuli"),
  P(r"$p_1$ va $p_2$ foizli eritmalardan $p$ foizli eritma olish uchun ularni quyidagi nisbatda olamiz ($p_1<p<p_2$):"),
  FM(r"\frac{m_1}{m_2}==\frac{p_2-p}{p-p_1}"),
  P(r"Masalan, $30\%$ va $50\%$ dan $35\%$ olish uchun: $(50-35):(35-30)=3$, ya'ni birinchisidan $3$ marta ko'p."),
], [
  EX(r"$200$ g $10\%$ li va $300$ g $20\%$ li eritmalar aralashtirildi. Yangi eritma necha foizli?", [r"Sof modda: $200\cdot 10\%+300\cdot 20\%=80$ g.", r"Massa: $200+300=500$ g.", r"$\frac{80}{500}=16\%$."], r"$16\%$"),
  EX(r"$400$ g $15\%$ li eritmani $10\%$ li qilish uchun necha gramm suv qo'shish kerak?", [r"Tuz: $400\cdot 0{,}15=60$ g, u o'zgarmaydi.", r"Yangi massa: $60:0{,}1=600$ g.", r"$600-400=200$."], r"$200$ g"),
  EX(r"$30\%$ va $50\%$ li qotishmalardan $20$ kg $35\%$ li qotishma tayyorlash uchun har biridan necha kg olish kerak?", [r"Nisbat $15:5=3$: birinchisidan $3$ qism, ikkinchisidan $1$ qism.", r"Bir qism: $20:4=5$; $5\cdot 3=15$."], r"$15$ kg va $5$ kg"),
  EX(r"Uzumda $80\%$, mayizda $20\%$ suv bor. $100$ kg uzumdan necha kg mayiz chiqadi?", [r"Quruq modda: $100\cdot 0{,}2=20$ kg.", r"Mayizda quruq modda $80\%$: $20:0{,}8=25$."], r"$25$ kg"),
], [
  Q(r"$40$ g tuz $160$ g suvda eritildi. Eritma necha foizli?", r"$20\%$", [r"$16\%$", r"$25\%$", r"$40\%$"], r"$\frac{40}{40+160}=20\%$.", lambda: F(40, 200)),
  Q(r"$500$ g $12\%$ li eritmada necha gramm tuz bor?", r"$60$", [r"$12$", r"$42$", r"$120$"], r"$500\cdot 0{,}12=60$.", lambda: 500*F(12, 100)),
  Q(r"$300$ g $20\%$ li va $200$ g $30\%$ li eritmalar aralashtirildi. Yangi eritma necha foizli?", r"$24\%$", [r"$22\%$", r"$25\%$", r"$26\%$"], r"Sof modda $60+60=120$ g, massa $500$ g: $\frac{120}{500}=24\%$.", lambda: (300*F(1, 5)+200*F(3, 10))/500),
  Q(r"$600$ g $5\%$ li eritma $8\%$ li bo'lishi uchun necha gramm suv bug'lanishi kerak?", r"$225$", [r"$180$", r"$200$", r"$375$"], r"Tuz $600\cdot 0{,}05=30$ g. Yangi massa $30:0{,}08=375$ g; $600-375=225$.", lambda: solve(r"0{,}08(600-x)==30")),
  Q(r"$180$ g $10\%$ li eritmaga $20$ g tuz qo'shildi. Yangi eritma necha foizli?", r"$19\%$", [r"$11\%$", r"$20\%$", r"$30\%$"], r"Tuz $18+20=38$ g, massa $180+20=200$ g: $\frac{38}{200}=19\%$.", lambda: (180*F(1, 10)+20)/200),
  Q(r"$10\%$ li va $30\%$ li eritmalardan $25\%$ li eritma olish uchun ularni qanday nisbatda olish kerak?", r"$1:3$", [r"$1:2$", r"$2:3$", r"$3:1$"], r"$(30-25):(25-10)=\frac{1}{3}$.", lambda: only(F(a, b) for a in range(1, 6) for b in range(1, 6) if 10*a+30*b == 25*(a+b))),
  Q(r"Yangi qo'ziqorinda $90\%$, quritilganida $20\%$ suv bor. $24$ kg yangi qo'ziqorindan necha kg quritilgani chiqadi?", r"$3$", [r"$2{,}4$", r"$4{,}8$", r"$12$"], r"Quruq modda $24\cdot 0{,}1=2{,}4$ kg; $2{,}4:0{,}8=3$.", lambda: solve(r"0{,}8x==24\cdot 0{,}1")),
  Q(r"Qotishmada mis va rux $5:3$ nisbatda. $40$ kg qotishmada necha kg mis bor?", r"$25$", [r"$15$", r"$20$", r"$24$"], r"$40:8=5$ kg — bir qism; $5\cdot 5=25$.", lambda: F(40*5, 8)),
  Q(r"$10$ litr $40\%$ li eritmadan $2{,}5$ litri to'kib tashlanib, o'rniga suv quyildi. Yangi eritma necha foizli?", r"$30\%$", [r"$10\%$", r"$32\%$", r"$37{,}5\%$"], r"Qolgan sof modda $7{,}5\cdot 0{,}4=3$ litr, hajm yana $10$ litr: $\frac{3}{10}=30\%$.", lambda: (10-F(5, 2))*F(2, 5)/10),
  Q(r"Kilogrammi $30\,000$ so'mlik konfetdan $2$ kg, $20\,000$ so'mlikdan $3$ kg aralashtirildi. Aralashmaning $1$ kg i necha so'm?", r"$24\,000$", [r"$23\,000$", r"$25\,000$", r"$26\,000$"], r"$\frac{2\cdot 30\,000+3\cdot 20\,000}{5}=24\,000$.", lambda: F(2*30000+3*20000, 5)),
])

T50 = topic(50, "Funksiyaning aniqlanish sohasi. Juft va toq funksiyalar", [
  H("Aniqlanish sohasi"),
  P(r"**Aniqlanish sohasi** — funksiya formulasi ma'noga ega bo'ladigan hamma $x$ lar. Ikki narsani tekshiramiz:"),
  TB(["Formulada", "Shart"], [
    [r"kasr $\frac{A}{B}$", r"$B\ne 0$"],
    [r"juft darajali ildiz $\sqrt{A}$", r"$A\ge 0$"],
    [r"ildiz maxrajda $\frac{1}{\sqrt{A}}$", r"$A>0$"],
    [r"toq darajali ildiz $\sqrt[3]{A}$", "cheklov yo'q"],
  ]),
  P("Bir nechta shart bo'lsa, ular **birga** bajarilishi kerak — tengsizliklar sistemasi yechiladi."),
  H("Qiymatlar to'plami"),
  P(r"Funksiya qabul qiladigan hamma $y$ lar. $y==\sqrt{x}$ uchun bu $[0;+\infty)$, $y==x^2+3$ uchun $[3;+\infty)$."),
  H("Juft va toq funksiyalar"),
  L([r"**Juft:** $f(-x)==f(x)$, grafigi $Oy$ o'qiga nisbatan simmetrik. Masalan, $x^2$, $x^4$, $|x|$.",
     r"**Toq:** $f(-x)==-f(x)$, grafigi koordinata boshiga nisbatan simmetrik. Masalan, $x$, $x^3$, $\frac{1}{x}$."]),
  G(["x^2-1", "\\frac{1}{4}x^3"], (-3, 3), (-3, 4), [(1, 0), (-1, 0), (2, 2), (-2, -2)]),
  P("Ikki juft funksiya ko'paytmasi — juft, ikki toq funksiya ko'paytmasi ham juft, juft va toqniki — toq."),
  W(r"Ko'p funksiyalar na juft, na toq: $y==x^2+x$. Shuningdek, aniqlanish sohasi $0$ ga nisbatan simmetrik bo'lmasa, funksiya juft ham, toq ham bo'la olmaydi."),
], [
  EX(r"$y==\frac{x+1}{x^2-9}$ ning aniqlanish sohasini toping.", [r"$x^2-9==0$ bo'lmasligi kerak, ya'ni $x\ne 3$ va $x\ne -3$."], r"$(-\infty;-3)\cup(-3;3)\cup(3;+\infty)$", sol=[r"$(-\infty;-3)\cup(-3;3)\cup(3;+\infty)$"]),
  EX(r"$y==\sqrt{x-2}+\sqrt{7-x}$ ning aniqlanish sohasini toping.", [r"$x-2\ge 0$ dan $x\ge 2$.", r"$7-x\ge 0$ dan $x\le 7$."], r"$[2;7]$", sol=[r"$2\le x\le 7$", r"$x\ge 2$", r"$x\le 7$"]),
  EX(r"$y==\frac{1}{\sqrt{6-2x}}$ ning aniqlanish sohasini toping.", [r"Ildiz maxrajda, demak $6-2x>0$.", r"$-2x>-6$, $x<3$."], r"$(-\infty;3)$", sol=["$x<3$"]),
  EX(r"$f(x)==x^3-5x$ funksiya juftmi yoki toqmi?", [r"$f(-x)==(-x)^3-5\cdot(-x)$.", r"$(-x)^3-5\cdot(-x)=-(x^3-5x)$, ya'ni $f(-x)==-f(x)$."], "Toq"),
], [
  DQ(r"$y==\frac{5}{x-4}$ ning aniqlanish sohasini toping.", r"$(-\infty;4)\cup(4;+\infty)$", [r"$(4;+\infty)$", r"$[4;+\infty)$", "Istalgan son"], r"Maxraj nol bo'lmasligi kerak: $x\ne 4$.", r"\frac{5}{x-4}"),
  DQ(r"$y==\sqrt{12-3x}$ ning aniqlanish sohasini toping.", r"$(-\infty;4]$", [r"$[4;+\infty)$", r"$(-\infty;4)$", r"$(-\infty;-4]$"], r"$12-3x\ge 0$, $-3x\ge -12$, $x\le 4$.", r"\sqrt{12-3x}"),
  DQ(r"$y==\sqrt{x^2-16}$ ning aniqlanish sohasini toping.", r"$(-\infty;-4]\cup[4;+\infty)$", [r"$[-4;4]$", r"$[4;+\infty)$", r"$(-\infty;-4)\cup(4;+\infty)$"], r"$x^2-16\ge 0$ — yechim ildizlar tashqarisida, chegaralar kiradi.", r"\sqrt{x^2-16}"),
  DQ(r"$y==\frac{\sqrt{x+2}}{x-1}$ ning aniqlanish sohasini toping.", r"$[-2;1)\cup(1;+\infty)$", [r"$[-2;+\infty)$", r"$(1;+\infty)$", r"$(-2;1)\cup(1;+\infty)$"], r"Ikki shart: $x+2\ge 0$ va $x\ne 1$.", r"\frac{\sqrt{x+2}}{x-1}", [r"$x\ge -2$"]),
  DQ(r"$y==\frac{1}{\sqrt{9-x^2}}$ ning aniqlanish sohasini toping.", r"$(-3;3)$", [r"$[-3;3]$", r"$(-\infty;3)$", r"$(-\infty;-3)\cup(3;+\infty)$"], r"$9-x^2>0$, ya'ni $x^2<9$, $-3<x<3$.", r"\frac{1}{\sqrt{9-x^2}}"),
  Q(r"$y==\sqrt{x+5}+\sqrt{2-x}$ ning aniqlanish sohasida nechta butun son bor?", r"$8$", [r"$6$", r"$7$", r"$9$"], r"$x\ge -5$ va $x\le 2$. Soni: $2-(-5)+1=8$.", lambda: F(sum(at(r"\sqrt{x+5}+\sqrt{2-x}", {'x': F(x)}) is not None for x in range(-50, 50))), sol=[r"$x\ge -5$", r"$x\le 2$"]),
  Q("Qaysi funksiya juft?", r"$y==x^4-3x^2+1$", [r"$y==x^3+1$", r"$y==x^2+x$", r"$y==\frac{2}{x}$"], r"Faqat juft darajalar va son qatnashgan: $x$ o'rniga $-x$ qo'yilsa, qiymat o'zgarmaydi.",
    lambda: only(f"$y=={e}$" for e in ("x^4-3x^2+1", "x^3+1", "x^2+x", r"\frac{2}{x}") if parity(e) == 'juft')),
  Q("Qaysi funksiya toq?", r"$y==\frac{x^3}{x^2+1}$", [r"$y==x^3+x^2$", r"$y==|x|+1$", r"$y==x^3-2$"], r"Surat toq, maxraj juft: $\frac{(-x)^3}{(-x)^2+1}=-\frac{x^3}{x^2+1}$.",
    lambda: only(f"$y=={e}$" for e in (r"\frac{x^3}{x^2+1}", "x^3+x^2", "|x|+1", "x^3-2") if parity(e) == 'toq')),
  Q(r"$f(x)$ toq funksiya va $f(3)==-7$. $f(-3)-2f(3)$ ni toping.", r"$21$", [r"$-21$", r"$-7$", r"$7$"], r"$f(-3)==7$, demak $7-2\cdot(-7)=21$.", lambda: (lambda f: f(-3)-2*f(3))(lambda x: F(-7, 3)*x)),
  Q(r"$y==\sqrt{x-1}+4$ funksiyaning qiymatlar to'plamini toping.", r"$[4;+\infty)$", [r"$[1;+\infty)$", r"$[0;+\infty)$", r"$(4;+\infty)$"], r"Ildizning eng kichik qiymati $0$, unga $4$ qo'shiladi: $0+4=4$.", lambda: r"$[{};+\infty)$".format(min(v for x in GRID if (v := at(r"\sqrt{x-1}+4", {'x': x})) is not None))),
])

T51 = topic(51, "Teskari proporsionallik. y = c/(kx + b) funksiya", [
  H("Teskari proporsionallik"),
  P(r"$y==\frac{c}{x}$ ($c\ne 0$) grafigi — **giperbola**. $c>0$ bo'lsa, tarmoqlari I va III choraklarda, $c<0$ bo'lsa, II va IV choraklarda yotadi. Funksiya toq."),
  H(r"$y==\frac{c}{kx+b}$ ning xossalari"),
  L([r"Aniqlanish sohasi: $kx+b\ne 0$, ya'ni $x\ne -\frac{b}{k}$.",
     r"Qiymatlar to'plami: $y\ne 0$, chunki $c\ne 0$ surat nol bo'lmaydi.",
     r"**Asimptotalar** — grafik cheksiz yaqinlashadigan chiziqlar: $x==-\frac{b}{k}$ va $y==0$.",
     r"$Oy$ o'qini $\left(0;\frac{c}{b}\right)$ nuqtada kesadi ($b\ne 0$), $Ox$ o'qini kesmaydi."]),
  G([r"\frac{4}{x}", r"\frac{4}{x-2}"], (-4, 6), (-5, 5), [(1, 4), (4, 1), (4, 2)], [2]),
  P(r"$y==\frac{4}{x-2}$ grafigi — $y==\frac{4}{x}$ ning $2$ birlik o'ngga surilgani. Uzuq chiziq — uning vertikal asimptotasi."),
  H("O'sish va kamayish"),
  P(r"$c\cdot k>0$ bo'lsa, funksiya aniqlanish sohasining **har bir oralig'ida** kamayadi, $c\cdot k<0$ bo'lsa — o'sadi."),
  W(r"Butun aniqlanish sohasida kamayadi deb bo'lmaydi: $y==\frac{4}{x}$ da $x==-1$ da qiymat $-4$, $x==1$ da esa $4$."),
  H("Kasr-chiziqli funksiya"),
  P(r"Suratda ham $x$ bo'lsa, butun qismini ajratamiz: $\frac{2x+1}{x-1}=2+\frac{3}{x-1}$. Gorizontal asimptota endi $y==2$ — $x$ lar koeffitsiyentlarining nisbati."),
], [
  EX(r"$y==\frac{6}{2x-4}$ funksiyaning asimptotalarini toping.", [r"Maxraj: $2x-4==0$, $x==2$ — vertikal asimptota.", r"Gorizontal asimptota: $y==0$."], r"$x==2$ va $y==0$", [{'x': 2}, {'y': 0}, {'x': 5, 'y': 1}]),
  EX(r"$y==\frac{c}{x+1}$ grafigi $(2;5)$ nuqtadan o'tadi. $c$ ni toping.", [r"$5==\frac{c}{2+1}$, demak $c==15$."], r"$15$", {'c': 15, 'x': 2, 'y': 5}),
  EX(r"$y==\frac{10}{x+3}$ grafigi $Oy$ o'qini qaysi nuqtada kesadi?", [r"$x==0$ da: $\frac{10}{0+3}=3\frac{1}{3}$."], r"$\left(0;3\frac{1}{3}\right)$", {'x': 0, 'y': F(10, 3)}),
  EX(r"$y==\frac{2x+1}{x-1}$ funksiyaning asimptotalarini toping.", [r"$2x+1=2(x-1)+3$.", r"$\frac{2x+1}{x-1}=2+\frac{3}{x-1}$.", r"Vertikal: $x==1$. Gorizontal: $y==2$."], r"$x==1$ va $y==2$", [{'x': 1}, {'y': 2}, {'x': 4, 'y': 3}]),
], [
  DQ(r"$y==\frac{3}{2x+6}$ ning aniqlanish sohasini toping.", r"$(-\infty;-3)\cup(-3;+\infty)$", [r"$(-3;+\infty)$", r"$(-\infty;3)\cup(3;+\infty)$", r"$(-\infty;0)\cup(0;+\infty)$"], r"$2x+6\ne 0$, demak $x\ne -3$.", r"\frac{3}{2x+6}"),
  Q(r"$y==\frac{7}{5-2x}$ funksiyaning vertikal asimptotasini toping.", r"$x==2{,}5$", [r"$x==-2{,}5$", r"$x==0{,}4$", r"$x==5$"], r"$5-2x==0$ dan $x==2{,}5$.", lambda: f'$x=={tx(solve("5-2x==0"))}$', [*R('2.5'), {'x': -1, 'y': 1}]),
  Q(r"$y==\frac{c}{x}$ grafigi $(-2;6)$ nuqtadan o'tadi. $c$ ni toping.", r"$-12$", [r"$-3$", r"$3$", r"$12$"], r"$c==xy$: $-2\cdot 6=-12$.", lambda: F(-2*6), {'x': -2, 'y': 6, 'c': -12}),
  Q(r"$y==\frac{8}{x+4}$ grafigi $Oy$ o'qini qaysi nuqtada kesadi?", r"$(0;2)$", [r"$(0;-4)$", r"$(0;8)$", r"$(2;0)$"], r"$x==0$ da $\frac{8}{4}=2$.", lambda: pt(0, value(r"\frac{8}{x+4}", {'x': F(0)})), {'x': 0, 'y': 2}),
  Q("Qaysi funksiya aniqlanish sohasining har bir oralig'ida kamayadi?", r"$y==\frac{3}{x}$", [r"$y==-\frac{2}{x}$", r"$y==\frac{5}{1-x}$", r"$y==-\frac{1}{x+2}$"], r"Surat va $x$ koeffitsiyentining ko'paytmasi musbat bo'lishi kerak: $3\cdot 1=3$. Qolganlarida u manfiy.",
    lambda: only(f"$y=={e}$" for e in (r"\frac{3}{x}", r"-\frac{2}{x}", r"\frac{5}{1-x}", r"-\frac{1}{x+2}") if all(value(e, {'x': F(p)}) > value(e, {'x': F(p+1)}) for p in (-9, -5, 3, 7)))),
  Q(r"$y==\frac{6}{x}$ va $y==x+1$ grafiklar kesishgan nuqtalarni toping.", r"$(-3;-2)$ va $(2;3)$", [r"$(-2;-3)$ va $(3;2)$", r"$(-6;-1)$ va $(1;6)$", r"Faqat $(2;3)$"], r"$x^2+x-6==0$: $x==2$, $y==3$ yoki $x==-3$, $y==-2$.", lambda: " va ".join(pt(x, x+1) for x in quad("x^2+x==6")), [{'x': 2, 'y': 3}, {'x': -3, 'y': -2}]),
  Q(r"$y==-\frac{5}{x}$ funksiya grafigi qaysi choraklarda yotadi?", "II va IV", ["I va II", "I va III", "III va IV"], r"$x$ musbat bo'lsa $y$ manfiy (IV chorak), $x$ manfiy bo'lsa $y$ musbat (II chorak).",
    lambda: " va ".join(sorted({{(1, 1): 'I', (0, 1): 'II', (0, 0): 'III', (1, 0): 'IV'}[(x > 0, -F(5)/x > 0)] for x in range(-9, 10) if x}))),
  Q(r"$y==\frac{12}{x}$ funksiyaning $[2;6]$ kesmadagi eng katta qiymatini toping.", r"$6$", [r"$2$", r"$4$", r"$12$"], r"Musbat oraliqda funksiya kamayadi, eng katta qiymat chap chegarada: $\frac{12}{2}=6$.", lambda: max(12/F(k, 6) for k in range(12, 37))),
  Q(r"$y==\frac{3x+5}{x-2}$ funksiyaning gorizontal asimptotasini toping.", r"$y==3$", [r"$y==-2{,}5$", r"$y==0$", r"$y==2$"], r"$\frac{3x+5}{x-2}=3+\frac{11}{x-2}$, demak $y==3$.", lambda: f"$y=={round(value(r'\frac{3x+5}{x-2}', {'x': F(10**6)}))}$"),
  Q(r"$y==\frac{6}{x-1}$ funksiya grafigida koordinatalari butun bo'lgan nechta nuqta bor?", r"$8$", [r"$4$", r"$6$", r"$12$"], r"$x-1$ soni $6$ ning bo'luvchisi bo'lishi kerak: $1$, $2$, $3$, $6$ va manfiylari — $8$ ta.", lambda: F(sum(x != 1 and 6 % (x-1) == 0 for x in range(-99, 99)))),
])

T52 = topic(52, "Daraja va ildiz qatnashgan tenglama va tengsizliklar", [
  H(r"$x^n==a$ tenglama"),
  TB([r"$n$", r"$a>0$", r"$a==0$", r"$a<0$"], [
    ["juft", r"ikki ildiz: $\sqrt[n]{a}$ va $-\sqrt[n]{a}$", r"$0$", "ildizi yo'q"],
    ["toq", r"bitta: $\sqrt[n]{a}$", r"$0$", r"bitta: $\sqrt[n]{a}$"],
  ]),
  H("Irratsional tenglamalar"),
  P(r"$\sqrt{A}==B$ tenglamaning ikkala tomonini kvadratga ko'taramiz: $A==B^2$. Kvadratga ko'tarish **chet ildiz** qo'shishi mumkin, shuning uchun $B\ge 0$ shartini yoki dastlabki tenglamani tekshiramiz."),
  W(r"$\sqrt{x-3}==-2$ ni yechib o'tirmang: arifmetik ildiz manfiy bo'lmaydi, ildiz yo'q."),
  H("Kasr ko'rsatkichli tenglama"),
  P(r"$x^{\frac{m}{n}}==a$ da ikkala tomonni $\frac{n}{m}$ darajaga ko'taramiz ($x>0$, $a>0$): $x==a^{\frac{n}{m}}$."),
  H("Ildizli tengsizliklar"),
  TB(["Tengsizlik", "Teng kuchli shartlar"], [
    [r"$\sqrt{A}<c$, $c>0$", r"$0\le A<c^2$"],
    [r"$\sqrt{A}>c$, $c\ge 0$", r"$A>c^2$"],
    [r"$\sqrt{A}>c$, $c<0$", r"$A\ge 0$"],
    [r"$\sqrt{A}<c$, $c\le 0$", "yechimi yo'q"],
  ]),
  W(r"$\sqrt{A}<c$ da ildiz osti **manfiy bo'lmasligi** kerakligini unutmang — eng ko'p xato shu yerda."),
  P(r"Toq darajada belgi saqlanadi: $x^3<8$ dan $x<2$. Juft darajada esa modul chiqadi: $x^4<16$ dan $|x|<2$."),
], [
  EX(r"Tenglamani yeching: $2x^5+64==0$", [r"$x^5==-32$.", r"Daraja toq, ildiz bitta: $\sqrt[5]{-32}=-2$."], r"$-2$", R(-2)),
  EX(r"Tenglamani yeching: $\sqrt{x+7}==x-5$", [r"Kvadratga ko'taramiz: $x+7==x^2-10x+25$.", r"$x^2-11x+18==0$, ildizlari $9$ va $2$.", r"$x==9$: $\sqrt{16}=4$ va $9-5=4$ — mos.", r"$x==2$ da o'ng tomon $-3$ — chet ildiz."], r"$9$", R(9, 2)),
  EX(r"Tengsizlikni yeching: $\sqrt{2x-1}<3$", [r"$0\le 2x-1<9$.", r"$1\le 2x<10$, demak $0{,}5\le x<5$."], r"$[0{,}5;5)$", sol=[r"$0{,}5\le x<5$"], sys=True),
  EX(r"Tenglamani yeching: $x^{\frac{2}{3}}==4$ ($x>0$)", [r"Ikkala tomonni $\frac{3}{2}$ darajaga ko'taramiz: $x==4^{\frac{3}{2}}$.", r"$4^{\frac{3}{2}}=2^3=8$."], r"$8$", R(8)),
], [
  Q(r"$x^3+8==0$ tenglamani yeching.", r"$-2$", [r"$-2$ va $2$", r"$2$", "Ildizi yo'q"], r"$x^3==-8$, daraja toq: $x==-2$.", lambda: only(rts("x^3+8==0")), R(-2)),
  Q(r"$x^4==81$ tenglamaning haqiqiy ildizlarini toping.", r"$-3$ va $3$", [r"$-9$ va $9$", r"Faqat $3$", r"Faqat $9$"], r"$\sqrt[4]{81}=3$, daraja juft: $x==3$ yoki $x==-3$.", lambda: va(rts("x^4==81")), R(3, -3)),
  Q(r"$\sqrt{3x+1}==4$ tenglamani yeching.", r"$5$", [r"$1$", r"$2$", r"$15$"], r"$3x+1==16$, $x==5$.", lambda: only(rts(r"\sqrt{3x+1}==4")), R(5)),
  Q(r"$\sqrt{x+2}==x$ tenglamani yeching.", r"$2$", [r"$-1$", r"$-1$ va $2$", "Ildizi yo'q"], r"$x^2-x-2==0$: $x==2$ yoki $x==-1$. Manfiysi chet ildiz: ildizning qiymati $-1$ bo'la olmaydi.", lambda: only(rts(r"\sqrt{x+2}==x")), R(2, -1)),
  Q(r"$\sqrt{x-3}==-2$ tenglamani yeching.", "Ildizi yo'q", [r"$-1$", r"$1$", r"$7$"], "Arifmetik kvadrat ildiz manfiy songa teng bo'lmaydi.", lambda: "Ildizi yo'q" if not rts(r"\sqrt{x-3}==-2") else None),
  Q(r"$\sqrt[3]{x-1}==2$ tenglamani yeching.", r"$9$", [r"$3$", r"$5$", r"$7$"], r"Kubga ko'taramiz: $x-1==8$, $x==9$.", lambda: only(rts(r"\sqrt[3]{x-1}==2")), R(9)),
  Q(r"$x^{\frac{3}{2}}==27$ tenglamani yeching.", r"$9$", [r"$3$", r"$18$", r"$81$"], r"$x==27^{\frac{2}{3}}$, $27^{\frac{2}{3}}=3^2=9$.", lambda: only(rts(r"x^{\frac{3}{2}}==27")), R(9)),
  IQ(r"Tengsizlikni yeching: $\sqrt{x-1}>2$", r"$(5;+\infty)$", [r"$(1;+\infty)$", r"$(3;+\infty)$", r"$[1;5)$"], r"$x-1>4$, demak $x>5$. Bunda ildiz osti o'z-o'zidan musbat.", r"$\sqrt{x-1}>2$"),
  IQ(r"Tengsizlikni yeching: $\sqrt{x+3}\le 2$", r"$[-3;1]$", [r"$(-\infty;1]$", r"$[-3;+\infty)$", r"$(-3;1)$"], r"Ikki shart: $x+3\ge 0$ va $x+3\le 4$. Demak $-3\le x\le 1$.", r"$\sqrt{x+3}\le 2$", [r"$x\ge -3$", r"$x\le 1$"]),
  IQ(r"Tengsizlikni yeching: $(x-1)^4\ge 16$", r"$(-\infty;-1]\cup[3;+\infty)$", [r"$[-1;3]$", r"$[3;+\infty)$", r"$[5;+\infty)$"], r"$|x-1|\ge 2$: $x-1\ge 2$ dan $x\ge 3$, $x-1\le -2$ dan $x\le -1$.", r"$(x-1)^4\ge 16$", [r"$x\ge 3$", r"$x\le -1$"]),
])

TOPICS = [T49, T50, T51, T52]
