# 5-bo'lim, 69–74-mavzular: burchak, sinus, kosinus, tangens. Yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from mathlib import *

def quarter(deg): return ['I', 'II', 'III', 'IV'][int(deg % 360 // 90)]
def rad(s): return norm(float(value(s)))

def values_table():
    """Asosiy burchaklar jadvali; har katak qiymati hisoblab tekshiriladi."""
    rows = [("0", "0", "0", "1", "0", None), ("30", r"\frac{\pi}{6}", r"\frac{1}{2}", r"\frac{\sqrt{3}}{2}", r"\frac{\sqrt{3}}{3}", r"\sqrt{3}"),
            ("45", r"\frac{\pi}{4}", r"\frac{\sqrt{2}}{2}", r"\frac{\sqrt{2}}{2}", "1", "1"), ("60", r"\frac{\pi}{3}", r"\frac{\sqrt{3}}{2}", r"\frac{1}{2}", r"\sqrt{3}", r"\frac{\sqrt{3}}{3}"),
            ("90", r"\frac{\pi}{2}", "1", "0", None, "0")]
    out = []
    for d, r, *vs in rows:
        assert rad(r) == rad(d + r"^\circ")
        for f, v in zip((r"\sin ", r"\cos ", r"\tg ", r"\ctg "), vs):
            assert at(f + d + r"^\circ", {}) == (None if v is None else at(v, {})), (f, d)
        out.append([f"${d}^\\circ$"] + ["—" if v is None else f"${v}$" for v in vs])
    return TB(["Burchak", r"$\sin$", r"$\cos$", r"$\tg$", r"$\ctg$"], out)

T69 = topic(69, "Burchakning radian o'lchovi. Nuqtani koordinata boshi atrofida aylantirish", [
  H("Radian"),
  P(r"Uzunligi radiusga teng yoyga tiralgan markaziy burchak — **1 radian**. To'liq aylana $2\pi$ radian, yoyilgan burchak $\pi$ radian:"),
  FM(r"180^\circ=\pi, \qquad 1^\circ=\frac{\pi}{180}"),
  L([r"Gradusdan radianga: $\frac{\pi}{180}$ ga **ko'paytiramiz**.", r"Radiandan gradusga: $\pi$ o'rniga $180^\circ$ qo'yamiz."]),
  C([(0, "0"), (30, "π/6"), (45, "π/4"), (60, "π/3"), (90, "π/2"), (120, "2π/3"), (150, "5π/6"), (180, "π"), (225, "5π/4"), (270, "3π/2"), (300, "5π/3")]),
  H("Yoy va sektor"),
  P(r"$\alpha$ — **radianda**, $r$ — radius bo'lsa:"),
  FM(r"l==\alpha r, \qquad S==\frac{\alpha r^2}{2}"),
  H("Nuqtani aylantirish"),
  P(r"Markazi koordinata boshida, radiusi $1$ bo'lgan aylana — **birlik aylana**. $(1;0)$ nuqta burchakka buriladi: musbat burchak — soat miliga **qarshi**, manfiy burchak — soat mili bo'yicha."),
  P(r"To'liq aylanish nuqtani joyiga qaytaradi, shuning uchun $\alpha$ va $\alpha+2\pi n$ burchaklar **bitta** nuqtaga mos keladi ($n$ — butun son)."),
  W(r"Yoy va sektor formulalariga burchakni gradusda qo'yish — eng ko'p xato. Avval radianga o'tkazing."),
], [
  EX(r"$75^\circ$ ni radianga o'tkazing.", [r"$75^\circ=75\cdot\frac{\pi}{180}$.", r"$15$ ga qisqartiramiz: $\frac{75\pi}{180}=\frac{5\pi}{12}$."], r"$\frac{5\pi}{12}$"),
  EX(r"$\frac{7\pi}{6}$ ni gradusga o'tkazing.", [r"$\pi$ o'rniga $180^\circ$: $\frac{7\pi}{6}=7\cdot 30^\circ=210^\circ$."], r"$210^\circ$"),
  EX(r"Radiusi $9$ sm aylanada $40^\circ$ li yoyning uzunligini toping.", [r"$40^\circ=\frac{2\pi}{9}$.", r"$\frac{2\pi}{9}\cdot 9=2\pi$."], r"$2\pi$ sm"),
  EX(r"$(1;0)$ nuqta $\frac{5\pi}{2}$ burchakka burildi. Hosil bo'lgan nuqta koordinatalarini toping.", [r"$\frac{5\pi}{2}=2\pi+\frac{\pi}{2}$ — bitta to'liq aylanish va yana $90^\circ$."], r"$(0;1)$"),
], [
  Q(r"$120^\circ$ necha radian?", r"$\frac{2\pi}{3}$", [r"$\frac{\pi}{3}$", r"$\frac{3\pi}{4}$", r"$\frac{5\pi}{6}$"], r"$120\cdot\frac{\pi}{180}=\frac{2\pi}{3}$.", lambda: norm(math.radians(120))),
  Q(r"$\frac{5\pi}{4}$ necha gradus?", r"$225^\circ$", [r"$135^\circ$", r"$210^\circ$", r"$240^\circ$"], r"$5\cdot 180^\circ:4=225^\circ$.", lambda: norm(5*math.pi/4)),
  Q(r"Radiusi $6$ sm aylanada $60^\circ$ li markaziy burchak tiralgan yoy uzunligini toping (sm).", r"$2\pi$", [r"$\pi$", r"$3\pi$", r"$6\pi$"], r"$60^\circ=\frac{\pi}{3}$, $\frac{\pi}{3}\cdot 6=2\pi$.", lambda: norm(2*math.pi*6*60/360)),
  Q(r"Radiusi $4$ sm bo'lgan $45^\circ$ li sektor yuzini toping (sm$^2$).", r"$2\pi$", [r"$\pi$", r"$4\pi$", r"$8\pi$"], r"$45^\circ=\frac{\pi}{4}$, $\frac{\pi}{4}\cdot\frac{4^2}{2}=2\pi$.", lambda: norm(math.pi*16*45/360)),
  Q("Bir radian taxminan necha gradus (butungacha yaxlitlang)?", r"$57$", [r"$45$", r"$60$", r"$90$"], r"$180:3{,}14$ taxminan $57{,}3$ ga teng.", lambda: F(round(math.degrees(1)))),
  Q(r"$500^\circ$ burchak qaysi chorakda yotadi?", "II", ["I", "III", "IV"], r"$500^\circ-360^\circ=140^\circ$ — ikkinchi chorak.", lambda: quarter(500)),
  Q(r"$(1;0)$ nuqta $\frac{7\pi}{2}$ burchakka burilsa, qaysi nuqtaga o'tadi?", r"$(0;-1)$", [r"$(-1;0)$", r"$(0;1)$", r"$(1;0)$"], r"$\frac{7\pi}{2}=2\pi+\frac{3\pi}{2}$, ya'ni $270^\circ$ ga burilgandek.", lambda: pt(round(math.cos(3.5*math.pi)), round(math.sin(3.5*math.pi)))),
  Q(r"Qaysi burchak birlik aylanada $30^\circ$ bilan bir xil nuqtani beradi?", r"$750^\circ$", [r"$210^\circ$", r"$330^\circ$", r"$570^\circ$"], r"$750^\circ=30^\circ+2\cdot 360^\circ$.", lambda: norm(math.radians(only(d for d in (750, 210, 330, 570) if (d-30) % 360 == 0)))),
  Q(r"Uchburchak burchaklari $2:3:4$ nisbatda. Eng katta burchakni radianda toping.", r"$\frac{4\pi}{9}$", [r"$\frac{2\pi}{9}$", r"$\frac{\pi}{3}$", r"$\frac{4\pi}{3}$"], r"Burchaklar yig'indisi $\pi$, qismlar soni $9$: kattasi $\frac{4\pi}{9}$.", lambda: norm(math.pi*4/(2+3+4))),
  Q(r"Soatning minut mili $20$ minutda qancha burchakka buriladi (radian, moduli)?", r"$\frac{2\pi}{3}$", [r"$\frac{\pi}{3}$", r"$\frac{\pi}{2}$", r"$\frac{\pi}{9}$"], r"$60$ minutda $2\pi$, $20$ minutda uning uchdan biri: $2\pi:3=\frac{2\pi}{3}$.", lambda: norm(2*math.pi*20/60)),
])

T70 = topic(70, "Burchakning sinusi, kosinusi, tangensi va kotangensi", [
  H("Ta'rif"),
  P(r"$(1;0)$ nuqta $\alpha$ burchakka burilganda $(x;y)$ nuqtaga o'tsin. Shunda:"),
  L([r"$\cos\alpha$ — nuqtaning **abssissasi** ($x$),", r"$\sin\alpha$ — nuqtaning **ordinatasi** ($y$)."]),
  FM(r"\tg\alpha=\frac{\sin\alpha}{\cos\alpha}, \qquad \ctg\alpha=\frac{\cos\alpha}{\sin\alpha}"),
  P(r"Nuqta birlik aylanada yotgani uchun $-1\le\sin\alpha\le 1$ va $-1\le\cos\alpha\le 1$. Tangens va kotangens esa istalgan son bo'lishi mumkin."),
  H("To'g'ri burchakli uchburchakda"),
  P("O'tkir burchak uchun: sinus — qarshi katetning gipotenuzaga, kosinus — yopishgan katetning gipotenuzaga, tangens — qarshi katetning yopishgan katetga nisbati."),
  H("Asosiy qiymatlar"),
  values_table(),
  P(r"To'g'ri burchaklar uchun: $\sin 180^\circ=0$, $\cos 180^\circ=-1$, $\sin 270^\circ=-1$, $\cos 270^\circ=0$."),
  H("Davriylik"),
  P(r"To'liq aylanish qiymatni o'zgartirmaydi: $\sin(\alpha+2\pi n)=\sin\alpha$, $\cos(\alpha+2\pi n)=\cos\alpha$. Tangens va kotangens yarim aylanishda takrorlanadi: $\tg(\alpha+\pi n)=\tg\alpha$."),
  W(r"$\tg 90^\circ$ va $\ctg 0^\circ$ mavjud emas — maxraj nolga aylanadi."),
], [
  EX(r"Hisoblang: $2\sin 30^\circ+\sqrt{3}\tg 60^\circ-\cos 0^\circ$", [r"$2\cdot\frac{1}{2}+\sqrt{3}\cdot\sqrt{3}-1$.", r"$1+3-1=3$."], r"$3$"),
  EX(r"Hisoblang: $\sin 750^\circ$", [r"$750^\circ=30^\circ+2\cdot 360^\circ$.", r"$\sin 750^\circ=\sin 30^\circ=\frac{1}{2}$."], r"$\frac{1}{2}$"),
  EX(r"Katetlari $5$ va $12$ bo'lgan uchburchakda kichik o'tkir burchakning sinusini toping.", [r"Gipotenuza: $\sqrt{5^2+12^2}=13$.", r"Kichik burchak qarshisida $5$ yotadi: $\frac{5}{13}$."], r"$\frac{5}{13}$"),
  EX(r"$3-2\sin\alpha$ ifodaning eng katta qiymatini toping.", [r"$\sin\alpha$ ning eng kichik qiymati $-1$.", r"$3-2\cdot(-1)=5$."], r"$5$"),
], [
  EQ(r"\sin 60^\circ\cdot\cos 30^\circ", r"$\frac{3}{4}$", [r"$\frac{1}{4}$", r"$\frac{\sqrt{3}}{2}$", r"$1$"], r"$\frac{\sqrt{3}}{2}\cdot\frac{\sqrt{3}}{2}=\frac{3}{4}$."),
  EQ(r"2\cos 60^\circ+\tg 45^\circ", r"$2$", [r"$1$", r"$1{,}5$", r"$\sqrt{3}+1$"], r"$2\cdot\frac{1}{2}+1=2$."),
  EQ(r"\sin\frac{\pi}{2}-\cos\pi+\tg\pi", r"$2$", [r"$0$", r"$1$", r"$-1$"], r"$1-(-1)+0=2$."),
  EQ(r"\cos 780^\circ", r"$\frac{1}{2}$", [r"$-\frac{1}{2}$", r"$\frac{\sqrt{3}}{2}$", r"$1$"], r"$780^\circ=2\cdot 360^\circ+60^\circ$, $\cos 60^\circ=\frac{1}{2}$."),
  EQ(r"\sin^2 45^\circ+\ctg^2 30^\circ", r"$3{,}5$", [r"$1{,}5$", r"$2{,}5$", r"$3$"], r"$\left(\frac{\sqrt{2}}{2}\right)^2+(\sqrt{3})^2=\frac{1}{2}+3=3{,}5$."),
  Q(r"To'g'ri burchakli uchburchakda gipotenuza $10$, o'tkir burchakning sinusi $0{,}6$. Shu burchakka yopishgan katetni toping.", r"$8$", [r"$4$", r"$6$", r"$7{,}5$"], r"Qarshi katet $10\cdot 0{,}6=6$, yopishgan katet $\sqrt{10^2-6^2}=8$.", lambda: root2(F(100)-(10*F(3, 5))**2)),
  Q(r"$5+3\cos\alpha$ ifodaning eng kichik qiymatini toping.", r"$2$", [r"$-3$", r"$3$", r"$8$"], r"$\cos\alpha$ ning eng kichik qiymati $-1$: $5-3=2$.", lambda: norm(vrange(r"5+3\cos x")[0])),
  Q("Qaysi tenglik bajarilishi mumkin emas?", r"$\sin\alpha==\frac{5}{4}$", [r"$\cos\alpha==-\frac{4}{5}$", r"$\tg\alpha==10$", r"$\ctg\alpha==-7$"], r"Sinus $1$ dan katta bo'lmaydi, $\frac{5}{4}>1$.",
    lambda: only(o for o, ok in ((r"$\sin\alpha==\frac{5}{4}$", abs(F(5, 4)) <= 1), (r"$\cos\alpha==-\frac{4}{5}$", abs(F(4, 5)) <= 1), (r"$\tg\alpha==10$", True), (r"$\ctg\alpha==-7$", True)) if not ok)),
  EQ(r"\frac{\tg 60^\circ}{\ctg 60^\circ}", r"$3$", [r"$1$", r"$\sqrt{3}$", r"$\frac{1}{3}$"], r"$\sqrt{3}:\frac{\sqrt{3}}{3}=3$."),
  EQ(r"\sin 0^\circ+\cos 90^\circ+\sin 270^\circ+\cos 180^\circ", r"$-2$", [r"$-1$", r"$0$", r"$2$"], r"$0+0-1-1=-2$."),
])

T71 = topic(71, "Sinus, kosinus va tangensning ishoralari", [
  H("Choraklar bo'yicha ishoralar"),
  P(r"Kosinus — abssissa, sinus — ordinata. Shuning uchun ishoralar nuqta qaysi chorakda turganiga bog'liq:"),
  TB(["Chorak", r"$\sin$", r"$\cos$", r"$\tg$, $\ctg$"], [["I", "+", "+", "+"], ["II", "+", "−", "−"], ["III", "−", "−", "+"], ["IV", "−", "+", "−"]]),
  P(r"Tangens va kotangens — sinus va kosinusning nisbati: ishoralari bir xil bo'lsa musbat, har xil bo'lsa manfiy."),
  H("Chorak chegaralari"),
  TB(["Chorak", "Gradusda", "Radianda"], [
    ["I", r"$0^\circ$ dan $90^\circ$ gacha", r"$0$ dan $\frac{\pi}{2}$ gacha"], ["II", r"$90^\circ$ dan $180^\circ$ gacha", r"$\frac{\pi}{2}$ dan $\pi$ gacha"],
    ["III", r"$180^\circ$ dan $270^\circ$ gacha", r"$\pi$ dan $\frac{3\pi}{2}$ gacha"], ["IV", r"$270^\circ$ dan $360^\circ$ gacha", r"$\frac{3\pi}{2}$ dan $2\pi$ gacha"],
  ]),
  H("Ish tartibi"),
  L([r"Katta yoki manfiy burchakka $360^\circ$ ni ayirib yoki qo'shib, $0^\circ$ va $360^\circ$ orasiga keltiring.", "Chorakni aniqlang.", "Jadvaldan ishorani oling."]),
  W(r"$\sin 3$ da burchak $3$ **radian**, gradus emas. $\pi$ taxminan $3{,}14$, demak $3$ radian II chorakda va $\sin 3>0$."),
], [
  EX(r"$\cos 200^\circ$ ning ishorasini aniqlang.", [r"$200^\circ$ III chorakda.", r"U yerda kosinus manfiy: $\cos 200^\circ<0$."], "Manfiy"),
  EX(r"$\sin(-100^\circ)$ ning ishorasini aniqlang.", [r"$-100^\circ+360^\circ=260^\circ$ — III chorak.", r"$\sin(-100^\circ)<0$."], "Manfiy"),
  EX(r"$\sin\alpha>0$ va $\cos\alpha<0$ bo'lsa, $\alpha$ qaysi chorakda?", ["Ordinata musbat, abssissa manfiy.", "Bunday nuqtalar II chorakda."], "II chorakda", AN(2, sin='1/2')),
  EX(r"$\sin 2\cdot\cos 4$ ko'paytmaning ishorasini aniqlang.", [r"$2$ radian — II chorak ($1{,}57$ va $3{,}14$ orasida): $\sin 2>0$.", r"$4$ radian — III chorak: $\cos 4<0$.", r"Ko'paytma: $\sin 2\cdot\cos 4<0$."], "Manfiy"),
], [
  Q(r"$\alpha==310^\circ$ bo'lsa, qaysi biri musbat?", r"$\cos\alpha$", [r"$\sin\alpha$", r"$\tg\alpha$", r"$\ctg\alpha$"], r"$310^\circ$ — IV chorak, u yerda faqat kosinus musbat.",
    lambda: E(only(o for o in (r"\cos\alpha", r"\sin\alpha", r"\tg\alpha", r"\ctg\alpha") if value(o, {'α': math.radians(310)}) > 0)), {'α': math.radians(310)}),
  Q(r"$\sin\alpha<0$ va $\tg\alpha>0$ bo'lsa, $\alpha$ qaysi chorakda?", "III", ["I", "II", "IV"], r"Tangens musbat: I yoki III. Sinus manfiy: III yoki IV. Umumiysi — III.",
    lambda: quarter(only(d for d in (45, 135, 225, 315) if math.sin(math.radians(d)) < 0 < math.tan(math.radians(d)))), AN(3, sin='-1/2')),
  Q("Qaysi son manfiy?", r"$\cos 100^\circ$", [r"$\sin 100^\circ$", r"$\cos 300^\circ$", r"$\tg 200^\circ$"], r"$100^\circ$ II chorakda: kosinus manfiy. Qolganlari musbat.", lambda: E(only(o for o in (r"\cos 100^\circ", r"\sin 100^\circ", r"\cos 300^\circ", r"\tg 200^\circ") if value(o) < 0))),
  Q("Qaysi son musbat?", r"$\sin 3$", [r"$\cos 3$", r"$\tg 2$", r"$\sin 4$"], r"$3$ radian II chorakda, sinus musbat. $\cos 3$, $\tg 2$ (II chorak) va $\sin 4$ (III chorak) manfiy.", lambda: E(only(o for o in (r"\sin 3", r"\cos 3", r"\tg 2", r"\sin 4") if value(o) > 0))),
  Q(r"$\sin\alpha\cdot\cos\alpha<0$ bo'lsa, $\alpha$ qaysi choraklarda bo'lishi mumkin?", "II va IV", ["I va II", "I va III", "III va IV"], r"Ishoralar har xil bo'lishi kerak: II chorakda sinus, IV chorakda kosinus musbat.",
    lambda: " va ".join(quarter(d) for d in (45, 135, 225, 315) if math.sin(math.radians(d))*math.cos(math.radians(d)) < 0), AN(2, sin='1/2')),
  Q("Qaysi ko'paytma musbat?", r"$\sin 200^\circ\cdot\cos 200^\circ$", [r"$\sin 100^\circ\cdot\cos 100^\circ$", r"$\sin 300^\circ\cdot\cos 300^\circ$", r"$\tg 100^\circ\cdot\sin 100^\circ$"], r"III chorakda sinus ham, kosinus ham manfiy — ko'paytmasi musbat.",
    lambda: E(only(o for o in (r"\sin 200^\circ\cdot\cos 200^\circ", r"\sin 100^\circ\cdot\cos 100^\circ", r"\sin 300^\circ\cdot\cos 300^\circ", r"\tg 100^\circ\cdot\sin 100^\circ") if value(o) > 0))),
  Q(r"$\frac{11\pi}{6}$ burchak qaysi chorakda yotadi?", "IV", ["I", "II", "III"], r"$\frac{11\pi}{6}=330^\circ$, u $270^\circ$ va $360^\circ$ orasida.", lambda: quarter(180*11/6)),
  Q(r"$\sin 1$, $\sin 2$, $\sin 3$, $\sin 4$, $\sin 5$, $\sin 6$ sonlardan nechtasi manfiy?", r"$3$", [r"$1$", r"$2$", r"$4$"], r"$3{,}14$ dan $6{,}28$ gacha sinus manfiy: $4$, $5$, $6$ — $3$ ta.", lambda: F(sum(math.sin(k) < 0 for k in range(1, 7)))),
  Q(r"$\alpha$ — III chorak burchagi. $|\sin\alpha|+\sin\alpha$ ni soddalashtiring.", r"$0$", [r"$2\sin\alpha$", r"$-2\sin\alpha$", r"$1$"], r"III chorakda sinus manfiy: $|\sin\alpha|==-\sin\alpha$, yig'indi $0$.", lambda: norm(abs(math.sin(4))+math.sin(4)), {'α': 4.0}),
  Q(r"$\alpha$ — II chorak burchagi. $\sqrt{\cos^2\alpha}$ nimaga teng?", r"$-\cos\alpha$", [r"$\cos\alpha$", r"$\sin\alpha$", r"$1$"], r"$\sqrt{\cos^2\alpha}=|\cos\alpha|$. II chorakda kosinus manfiy, demak modul $-\cos\alpha$.",
    lambda: E(only(o for o in (r"-\cos\alpha", r"\cos\alpha", r"\sin\alpha", "1") if all(abs(value(o, {'α': a}) - abs(math.cos(a))) < 1e-9 for a in (1.7, 2.2, 3.0))))),
])

T72 = topic(72, "Bir burchakning sinusi, kosinusi va tangensi orasidagi munosabat", [
  H("Asosiy trigonometrik ayniyat"),
  P(r"Birlik aylanada $x^2+y^2==1$, demak:"),
  FM(r"\sin^2\alpha+\cos^2\alpha=1"),
  H("Undan kelib chiqadigan formulalar"),
  FM(r"\tg\alpha\cdot\ctg\alpha=1"),
  FM(r"1+\tg^2\alpha=\frac{1}{\cos^2\alpha}, \qquad 1+\ctg^2\alpha=\frac{1}{\sin^2\alpha}"),
  H("Bir qiymatdan qolganlarini topish"),
  L([r"$\sin\alpha$ berilsa: $\cos^2\alpha=1-\sin^2\alpha$.", r"$\tg\alpha$ berilsa: $\cos^2\alpha=\frac{1}{1+\tg^2\alpha}$.", "Ildiz chiqarilganda ishorani **chorakka qarab** tanlaymiz."]),
  W(r"$\sin\alpha==0{,}6$ dan darrov $\cos\alpha==0{,}8$ deb yozmang. II chorakda javob $-0{,}8$ bo'ladi."),
  H("Tangens orqali hisoblash"),
  P(r"$\frac{a\sin\alpha+b\cos\alpha}{c\sin\alpha+d\cos\alpha}$ kabi kasrda surat va maxrajni $\cos\alpha$ ga **bo'lsak**, faqat $\tg\alpha$ qoladi."),
  P(r"$\sin\alpha+\cos\alpha$ berilsa, kvadratga ko'taramiz: $(\sin\alpha+\cos\alpha)^2=1+2\sin\alpha\cos\alpha$."),
], [
  EX(r"$\sin\alpha==\frac{3}{5}$, $90^\circ<\alpha<180^\circ$ bo'lsa, $\cos\alpha$ ni toping.", [r"$\cos^2\alpha==1-\frac{9}{25}$, ya'ni $\frac{16}{25}$.", r"II chorakda kosinus manfiy: $\cos\alpha==-\frac{4}{5}$."], r"$-\frac{4}{5}$", AN(2, sin='3/5')),
  EX(r"$\tg\alpha==2$, $\alpha$ — o'tkir burchak. $\cos\alpha$ ni toping.", [r"$\frac{1}{\cos^2\alpha}==1+4$, $\cos^2\alpha==\frac{1}{5}$.", r"O'tkir burchakda musbat: $\cos\alpha==\frac{\sqrt{5}}{5}$."], r"$\frac{\sqrt{5}}{5}$", AN(1, tg='2')),
  EX(r"$\tg\alpha==3$ bo'lsa, $\frac{2\sin\alpha+\cos\alpha}{\sin\alpha-\cos\alpha}$ ni toping.", [r"Surat va maxrajni $\cos\alpha$ ga bo'lamiz: $\frac{2\tg\alpha+1}{\tg\alpha-1}$.", r"$\frac{2\cdot 3+1}{3-1}=3{,}5$."], r"$3{,}5$", AN(1, tg='3')),
  EX(r"$\sin\alpha+\cos\alpha==\frac{1}{2}$ bo'lsa, $\sin\alpha\cos\alpha$ ni toping.", [r"Kvadratga ko'taramiz: $1+2\sin\alpha\cos\alpha==\frac{1}{4}$.", r"$\sin\alpha\cos\alpha==-\frac{3}{8}$."], r"$-\frac{3}{8}$", {'α': math.pi/4 + math.acos(.5/math.sqrt(2))}),
], [
  CQ(r"$\cos\alpha==\frac{5}{13}$, $\alpha$ — o'tkir burchak. $\sin\alpha$ ni toping.", r"$\frac{12}{13}$", [r"$\frac{8}{13}$", r"$-\frac{12}{13}$", r"$\frac{5}{12}$"], r"$\sin^2\alpha==1-\frac{25}{169}$, ya'ni $\frac{144}{169}$. O'tkir burchakda $\sin\alpha==\frac{12}{13}$.", AN(1, cos='5/13'), r"\sin\alpha"),
  CQ(r"$\sin\alpha==-\frac{4}{5}$, $180^\circ<\alpha<270^\circ$ bo'lsa, $\cos\alpha$ ni toping.", r"$-\frac{3}{5}$", [r"$\frac{3}{5}$", r"$-\frac{1}{5}$", r"$\frac{4}{5}$"], r"$\cos^2\alpha==\frac{9}{25}$. III chorakda kosinus manfiy.", AN(3, sin='-4/5'), r"\cos\alpha"),
  CQ(r"$\sin\alpha==\frac{8}{17}$, $90^\circ<\alpha<180^\circ$ bo'lsa, $\tg\alpha$ ni toping.", r"$-\frac{8}{15}$", [r"$\frac{8}{15}$", r"$-\frac{15}{8}$", r"$-\frac{15}{17}$"], r"$\cos\alpha==-\frac{15}{17}$, $\frac{8}{17}:\left(-\frac{15}{17}\right)=-\frac{8}{15}$.", AN(2, sin='8/17'), r"\tg\alpha"),
  CQ(r"$\tg\alpha==-\frac{3}{4}$, $\alpha$ — IV chorakda. $\cos\alpha$ ni toping.", r"$0{,}8$", [r"$-0{,}8$", r"$0{,}6$", r"$-0{,}6$"], r"$1+\frac{9}{16}=\frac{25}{16}$, $\cos^2\alpha==\frac{16}{25}$. IV chorakda kosinus musbat.", AN(4, tg='-3/4'), r"\cos\alpha"),
  CQ(r"$\tg\alpha==4$ bo'lsa, $\frac{3\sin\alpha-2\cos\alpha}{\sin\alpha+\cos\alpha}$ ni toping.", r"$2$", [r"$1$", r"$2{,}5$", r"$2{,}8$"], r"$\cos\alpha$ ga bo'lamiz: $\frac{3\cdot 4-2}{4+1}=2$.", AN(1, tg='4'), r"\frac{3\sin\alpha-2\cos\alpha}{\sin\alpha+\cos\alpha}"),
  CQ(r"$\sin\alpha+\cos\alpha==\frac{4}{3}$ bo'lsa, $\sin\alpha\cos\alpha$ ni toping.", r"$\frac{7}{18}$", [r"$\frac{7}{9}$", r"$\frac{8}{9}$", r"$\frac{1}{6}$"], r"$1+2\sin\alpha\cos\alpha==\frac{16}{9}$, demak $2\sin\alpha\cos\alpha==\frac{7}{9}$.", {'α': math.pi/4 + math.acos(4/3/math.sqrt(2))}, r"\sin\alpha\cos\alpha"),
  CQ(r"$\ctg\alpha==0{,}4$ bo'lsa, $\tg\alpha$ ni toping.", r"$2{,}5$", [r"$0{,}6$", r"$-0{,}4$", r"$4$"], r"$\tg\alpha=\frac{1}{\ctg\alpha}$, $1:0{,}4=2{,}5$.", AN(1, tg='5/2'), r"\tg\alpha"),
  CQ(r"$\sin^2\alpha==0{,}3$ bo'lsa, $5-2\cos^2\alpha$ ni toping.", r"$3{,}6$", [r"$4{,}4$", r"$3{,}4$", r"$4{,}3$"], r"$\cos^2\alpha==0{,}7$, $5-2\cdot 0{,}7=3{,}6$.", {'α': math.asin(math.sqrt(.3))}, r"5-2\cos^2\alpha"),
  CQ(r"$\tg\alpha+\ctg\alpha==3$ bo'lsa, $\tg^2\alpha+\ctg^2\alpha$ ni toping.", r"$7$", [r"$9$", r"$11$", r"$5$"], r"Kvadratga ko'taramiz: $\tg^2\alpha+2+\ctg^2\alpha==9$.", {'α': math.atan((3+math.sqrt(5))/2)}, r"\tg^2\alpha+\ctg^2\alpha"),
  CQ(r"$\tg\alpha==2$ bo'lsa, $\sin\alpha\cos\alpha$ ni toping.", r"$0{,}4$", [r"$0{,}2$", r"$0{,}5$", r"$0{,}8$"], r"$\sin\alpha\cos\alpha=\tg\alpha\cdot\cos^2\alpha=\frac{\tg\alpha}{1+\tg^2\alpha}$, $\frac{2}{1+4}=0{,}4$.", AN(1, tg='2'), r"\sin\alpha\cos\alpha"),
])

T73 = topic(73, "Trigonometrik ayniyatlar", [
  H("Soddalashtirish usullari"),
  L([r"**Bir funksiyaga keltirish:** $\tg$ va $\ctg$ ni $\sin$ va $\cos$ orqali yozing.",
     r"**Bir ni almashtirish:** $1=\sin^2\alpha+\cos^2\alpha$.",
     "**Qisqa ko'paytirish formulalari:** kvadratlar ayirmasi, yig'indining kvadrati.",
     "**Umumiy maxraj** yoki qavsdan chiqarish."]),
  H("Ko'p uchraydigan shakllar"),
  FM(r"1-\sin^2\alpha=\cos^2\alpha, \qquad 1-\cos^2\alpha=\sin^2\alpha"),
  FM(r"(1-\sin\alpha)(1+\sin\alpha)=\cos^2\alpha"),
  FM(r"\sin^4\alpha-\cos^4\alpha=\sin^2\alpha-\cos^2\alpha"),
  FM(r"\sin^4\alpha+\cos^4\alpha=1-2\sin^2\alpha\cos^2\alpha"),
  FM(r"\sin^6\alpha+\cos^6\alpha=1-3\sin^2\alpha\cos^2\alpha"),
  H("Ayniyatni isbotlash"),
  P("Odatda murakkabroq tomonni soddalashtirib, ikkinchi tomonga keltiramiz. Yoki ikkala tomonni alohida bir xil ifodaga olib kelamiz."),
  W(r"Testda javobni tez tekshirish uchun qulay burchak qo'ying, masalan, $\alpha==60^\circ$. Lekin $0^\circ$ va $45^\circ$ da turli variantlar bir xil qiymat berib qolishi mumkin."),
], [
  EX(r"Soddalashtiring: $\frac{\cos^2\alpha}{1-\sin\alpha}$", [r"$\cos^2\alpha=1-\sin^2\alpha=(1-\sin\alpha)(1+\sin\alpha)$.", r"Qisqartiramiz: $1+\sin\alpha$."], r"$1+\sin\alpha$"),
  EX(r"Soddalashtiring: $(\tg\alpha+\ctg\alpha)\sin\alpha\cos\alpha$", [r"$\tg\alpha\sin\alpha\cos\alpha=\sin^2\alpha$, $\ctg\alpha\sin\alpha\cos\alpha=\cos^2\alpha$.", r"$\sin^2\alpha+\cos^2\alpha=1$."], r"$1$"),
  EX(r"Soddalashtiring: $\frac{1}{1+\sin\alpha}+\frac{1}{1-\sin\alpha}$", [r"Umumiy maxraj: $\frac{1-\sin\alpha+1+\sin\alpha}{1-\sin^2\alpha}$.", r"$\frac{2}{\cos^2\alpha}$."], r"$\frac{2}{\cos^2\alpha}$"),
  EX(r"Soddalashtiring: $\sin^4\alpha+\sin^2\alpha\cos^2\alpha+\cos^2\alpha$", [r"Dastlabki ikki haddan: $\sin^2\alpha(\sin^2\alpha+\cos^2\alpha)=\sin^2\alpha$.", r"$\sin^2\alpha+\cos^2\alpha=1$."], r"$1$"),
], [
  SQ(r"(1-\cos^2\alpha)\ctg^2\alpha", r"$\cos^2\alpha$", [r"$\sin^2\alpha$", r"$1$", r"$\tg^2\alpha$"], r"$\sin^2\alpha\cdot\frac{\cos^2\alpha}{\sin^2\alpha}=\cos^2\alpha$."),
  SQ(r"\frac{1-\sin^2\alpha}{1-\cos^2\alpha}", r"$\ctg^2\alpha$", [r"$\tg^2\alpha$", r"$1$", r"$\cos^2\alpha$"], r"$\frac{\cos^2\alpha}{\sin^2\alpha}=\ctg^2\alpha$."),
  SQ(r"(\sin\alpha+\cos\alpha)^2-2\sin\alpha\cos\alpha", r"$1$", [r"$0$", r"$2$", r"$\sin\alpha$"], r"$\sin^2\alpha+2\sin\alpha\cos\alpha+\cos^2\alpha-2\sin\alpha\cos\alpha=1$."),
  SQ(r"\frac{\sin^2\alpha}{1+\cos\alpha}", r"$1-\cos\alpha$", [r"$1+\cos\alpha$", r"$1-\sin\alpha$", r"$\cos\alpha$"], r"$\sin^2\alpha=(1-\cos\alpha)(1+\cos\alpha)$."),
  SQ(r"\tg^2\alpha-\sin^2\alpha\tg^2\alpha", r"$\sin^2\alpha$", [r"$\cos^2\alpha$", r"$\tg^2\alpha$", r"$1$"], r"$\tg^2\alpha(1-\sin^2\alpha)=\tg^2\alpha\cos^2\alpha=\sin^2\alpha$."),
  SQ(r"\sin^4\alpha-\cos^4\alpha+2\cos^2\alpha", r"$1$", [r"$0$", r"$2$", r"$\cos^2\alpha$"], r"$\sin^2\alpha-\cos^2\alpha+2\cos^2\alpha=1$."),
  SQ(r"\frac{\cos\alpha}{1+\sin\alpha}+\tg\alpha", r"$\frac{1}{\cos\alpha}$", [r"$\frac{1}{\sin\alpha}$", r"$\cos\alpha$", r"$1$"], r"$\frac{\cos^2\alpha+\sin\alpha+\sin^2\alpha}{\cos\alpha(1+\sin\alpha)}=\frac{1+\sin\alpha}{\cos\alpha(1+\sin\alpha)}=\frac{1}{\cos\alpha}$."),
  SQ(r"\frac{\tg\alpha}{1+\tg^2\alpha}", r"$\sin\alpha\cos\alpha$", [r"$\sin^2\alpha$", r"$\cos^2\alpha$", r"$\frac{\sin\alpha}{\cos\alpha}$"], r"$\tg\alpha\cdot\cos^2\alpha=\sin\alpha\cos\alpha$."),
  SQ(r"(1+\ctg^2\alpha)(1-\cos^2\alpha)", r"$1$", [r"$\sin^2\alpha$", r"$\ctg^2\alpha$", r"$2$"], r"$\frac{1}{\sin^2\alpha}\cdot\sin^2\alpha=1$."),
  CQ(r"$\sin\alpha\cos\alpha==\frac{1}{3}$ bo'lsa, $\sin^4\alpha+\cos^4\alpha$ ni toping.", r"$\frac{7}{9}$", [r"$\frac{8}{9}$", r"$\frac{1}{3}$", r"$\frac{2}{9}$"], r"$1-2\cdot\frac{1}{9}=\frac{7}{9}$.", {'α': math.asin(2/3)/2}, r"\sin^4\alpha+\cos^4\alpha"),
])

T74 = topic(74, "α va −α burchaklarning sinusi, kosinusi, tangensi va kotangensi", [
  H("Simmetriya"),
  P(r"$\alpha$ va $-\alpha$ burchaklarga mos nuqtalar $Ox$ o'qiga nisbatan simmetrik: abssissalari bir xil, ordinatalari qarama-qarshi."),
  C([(0, "0"), (50, "α"), (310, "−α")]),
  H("Formulalar"),
  FM(r"\cos(-\alpha)=\cos\alpha, \qquad \sin(-\alpha)=-\sin\alpha"),
  FM(r"\tg(-\alpha)=-\tg\alpha, \qquad \ctg(-\alpha)=-\ctg\alpha"),
  P("Ya'ni kosinus minusni **yutadi**, qolgan uchtasi uni tashqariga chiqaradi. Shuning uchun kosinus — juft, qolganlari — toq funksiya."),
  H("Ayirmaning tartibi"),
  P(r"$\sin(\alpha-\beta)=-\sin(\beta-\alpha)$, lekin $\cos(\alpha-\beta)=\cos(\beta-\alpha)$."),
  H("Juft daraja"),
  P(r"Kvadratda minus yo'qoladi: $\sin^2(-\alpha)=\sin^2\alpha$. Toq darajada qoladi: $\sin^3(-\alpha)=-\sin^3\alpha$."),
  W(r"$\cos(-60^\circ)$ manfiy emas: $\cos(-60^\circ)=\cos 60^\circ=\frac{1}{2}$. Burchakning minusi funksiya qiymatining minusi degani emas."),
], [
  EX(r"Hisoblang: $\sin(-30^\circ)+\cos(-60^\circ)$", [r"$-\sin 30^\circ+\cos 60^\circ=-\frac{1}{2}+\frac{1}{2}=0$."], r"$0$"),
  EX(r"Soddalashtiring: $\cos(-\alpha)+\sin(-\alpha)\tg(-\alpha)$", [r"Ikki minus ko'paytmasi musbat: $\cos\alpha+\sin\alpha\tg\alpha$.", r"$\frac{\cos^2\alpha+\sin^2\alpha}{\cos\alpha}=\frac{1}{\cos\alpha}$."], r"$\frac{1}{\cos\alpha}$"),
  EX(r"Hisoblang: $\tg(-405^\circ)$", [r"$-\tg 405^\circ=-\tg(360^\circ+45^\circ)=-\tg 45^\circ$.", r"$-\tg 45^\circ=-1$."], r"$-1$"),
  EX(r"$\sin\alpha==0{,}7$ bo'lsa, $3\sin(-\alpha)+5$ ni toping.", [r"$3\sin(-\alpha)=-3\sin\alpha$.", r"$-3\cdot 0{,}7+5=2{,}9$."], r"$2{,}9$", {'α': math.asin(.7)}),
], [
  EQ(r"\cos(-45^\circ)\cdot\sin(-45^\circ)", r"$-\frac{1}{2}$", [r"$\frac{1}{2}$", r"$-1$", r"$0$"], r"$\frac{\sqrt{2}}{2}\cdot\left(-\frac{\sqrt{2}}{2}\right)=-\frac{1}{2}$."),
  EQ(r"\tg(-60^\circ)\cdot\ctg(-30^\circ)", r"$3$", [r"$-3$", r"$1$", r"$-1$"], r"$-\sqrt{3}\cdot(-\sqrt{3})=3$."),
  EQ(r"2\sin\left(-\frac{\pi}{6}\right)+\cos(-\pi)", r"$-2$", [r"$0$", r"$-1$", r"$2$"], r"$2\cdot\left(-\frac{1}{2}\right)-1=-2$."),
  SQ(r"\sin(-\alpha)\ctg(-\alpha)", r"$\cos\alpha$", [r"$-\cos\alpha$", r"$\sin\alpha$", r"$-\sin\alpha$"], r"$\sin\alpha\ctg\alpha=\cos\alpha$ — ikkita minus yo'qoladi."),
  SQ(r"1-\sin(-\alpha)\sin\alpha-2\sin^2\alpha", r"$\cos^2\alpha$", [r"$\sin^2\alpha$", r"$1$", r"$1-3\sin^2\alpha$"], r"$1+\sin^2\alpha-2\sin^2\alpha=1-\sin^2\alpha=\cos^2\alpha$."),
  SQ(r"\frac{\cos(-\alpha)}{\sin(-\alpha)}", r"$-\ctg\alpha$", [r"$\ctg\alpha$", r"$\tg\alpha$", r"$-\tg\alpha$"], r"$\frac{\cos\alpha}{-\sin\alpha}=-\ctg\alpha$."),
  CQ(r"$\tg\alpha==5$ bo'lsa, $\tg(-\alpha)+\ctg(-\alpha)$ ni toping.", r"$-5{,}2$", [r"$5{,}2$", r"$-4{,}8$", r"$0$"], r"$-5-\frac{1}{5}=-5{,}2$.", AN(1, tg='5'), r"\tg(-\alpha)+\ctg(-\alpha)"),
  CQ(r"$\sin(-\alpha)==\frac{3}{5}$ va $\cos\alpha>0$ bo'lsa, $\cos(-\alpha)$ ni toping.", r"$\frac{4}{5}$", [r"$-\frac{4}{5}$", r"$\frac{3}{5}$", r"$-\frac{3}{5}$"], r"$\sin\alpha==-\frac{3}{5}$, $\cos\alpha==\frac{4}{5}$, kosinus minusga befarq.", AN(4, sin='-3/5'), r"\cos(-\alpha)"),
  Q("Qaysi tenglik noto'g'ri?", r"$\cos(-70^\circ)==-\cos 70^\circ$", [r"$\sin(-70^\circ)==-\sin 70^\circ$", r"$\tg(-70^\circ)==-\tg 70^\circ$", r"$\cos(-70^\circ)==\cos 70^\circ$"], "Kosinus juft: burchakning ishorasi uning qiymatini o'zgartirmaydi.",
    lambda: only(o for o in (r"$\cos(-70^\circ)==-\cos 70^\circ$", r"$\sin(-70^\circ)==-\sin 70^\circ$", r"$\tg(-70^\circ)==-\tg 70^\circ$", r"$\cos(-70^\circ)==\cos 70^\circ$") if at(o.strip('$').split('==')[0], {}) != at(o.strip('$').split('==')[1], {}))),
  EQ(r"\sin^2(-60^\circ)+\cos^3(-60^\circ)", r"$\frac{7}{8}$", [r"$\frac{5}{8}$", r"$-\frac{7}{8}$", r"$1$"], r"$\frac{3}{4}+\frac{1}{8}=\frac{7}{8}$."),
])

TOPICS = [T69, T70, T71, T72, T73, T74]
