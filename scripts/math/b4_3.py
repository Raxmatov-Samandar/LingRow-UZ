# 4-bo'lim, 63–68-mavzular: logarifmik ifoda, tenglama, tengsizliklar; teskari funksiya. Yozuv qoidalari — b1.py va mathlib.py boshida.
import math
from mathlib import *
from b4_2 import R, T, fx

def pick(target, env, *opts):
    """Harfiy variantlardan sonli qiymati target ga teng yagonasi (env — harflarning haqiqiy qiymati)."""
    return E(only(o for o in opts if abs(float(value(o, env)) - target) < 1e-9))

def inverse(f, *opts):
    """f ga teskari bo'lgan yagona variant: g(f(x)) = x hamma aniqlangan nuqtada."""
    def ok(o):
        ps = [(x, at(f, {'x': x})) for x in GRID]
        ps = [(x, at(fx(o), {'x': y})) for x, y in ps if y is not None]
        return len(ps) > 20 and all(z is not None and abs(float(x) - float(z)) < 1e-6 for x, z in ps)
    return only(o for o in opts if ok(o))

LG = {'a': math.log10(2), 'b': math.log10(3)}

T63 = topic(63, "Logarifmik ifodalarni shakl almashtirish", [
  H("Kerakli formulalar"),
  FM(r"\log_a b\cdot\log_b c=\log_a c"),
  FM(r"\log_{a^k}b^m=\frac{m}{k}\log_a b"),
  FM(r"a^{\log_c b}=b^{\log_c a}"),
  P(r"Oxirgisi asos va ostidagi son o'rnini almashtirishga imkon beradi: $4^{\log_2 3}=3^{\log_2 4}=9$."),
  H("Ko'paytuvchini logarifm ostiga kiritish"),
  FM(r"k\log_a b=\log_a b^k, \qquad k=\log_a a^k"),
  P(r"Masalan, $2+\log_3 5=\log_3 9+\log_3 5=\log_3 45$."),
  H("Bir logarifmni boshqasi orqali ifodalash"),
  L(["Berilgan va so'ralgan sonlarni **tub ko'paytuvchilarga** ajrating.", "Hamma logarifmni bir xil asosga keltiring.", "Xossalar bilan yoyib, berilgan belgilashlarni qo'ying."]),
  P(r"O'nli logarifmda foydali bog'lanish: $\lg 2+\lg 5=1$, demak $\lg 5=1-\lg 2$."),
  W(r"$\log_a^2 b$ va $\log_a b^2$ ni adashtirmang: birinchisi logarifmning kvadrati, ikkinchisi $2\log_a b$. $\log_2^2 8=9$, $\log_2 8^2=6$."),
], [
  EX(r"$\log_2 5==a$ bo'lsa, $\log_2 20$ ni $a$ orqali ifodalang.", [r"$20=2^2\cdot 5$.", r"$\log_2 20=2+\log_2 5$, demak $\log_2 20==a+2$."], r"$a+2$", {'a': math.log2(5)}),
  EX(r"$\lg 2==a$, $\lg 3==b$ bo'lsa, $\lg 72$ ni toping.", [r"$72=2^3\cdot 3^2$.", r"$\lg 72=3\lg 2+2\lg 3$, demak $\lg 72==3a+2b$."], r"$3a+2b$", LG),
  EX(r"Hisoblang: $\log_{\sqrt{2}}8$", [r"$\sqrt{2}=2^{\frac{1}{2}}$, ko'rsatkich teskarisi bilan chiqadi.", r"$\log_{\sqrt{2}}8=2\log_2 8=6$."], r"$6$"),
  EX(r"Hisoblang: $\frac{\log_3 8+\log_3 2}{\log_3 4}$", [r"Surat: $\log_3 8+\log_3 2=\log_3 16$.", r"$\frac{\log_3 16}{\log_3 4}=\log_4 16=2$."], r"$2$"),
], [
  Q(r"$\lg 2==a$, $\lg 3==b$ bo'lsa, $\lg 12$ ni toping.", r"$2a+b$", [r"$a+2b$", r"$2ab$", r"$a^2+b$"], r"$12=2^2\cdot 3$, $\lg 12=2\lg 2+\lg 3$.", lambda: pick(math.log10(12), LG, "2a+b", "a+2b", "2ab", "a^2+b"), LG),
  Q(r"$\log_2 3==a$ bo'lsa, $\log_2 18$ ni toping.", r"$2a+1$", [r"$a+2$", r"$2a+2$", r"$a^2+1$"], r"$18=2\cdot 3^2$, $\log_2 18=1+2\log_2 3$.", lambda: pick(math.log2(18), {'a': math.log2(3)}, "2a+1", "a+2", "2a+2", "a^2+1"), {'a': math.log2(3)}),
  Q(r"$\log_3 2==a$ bo'lsa, $\log_8 9$ ni toping.", r"$\frac{2}{3a}$", [r"$\frac{3a}{2}$", r"$\frac{2a}{3}$", r"$\frac{3}{2a}$"], r"$\log_8 9=\frac{\log_3 9}{\log_3 8}=\frac{2}{3\log_3 2}$.", lambda: pick(math.log(9, 8), {'a': math.log(2, 3)}, r"\frac{2}{3a}", r"\frac{3a}{2}", r"\frac{2a}{3}", r"\frac{3}{2a}"), {'a': math.log(2, 3)}),
  Q(r"Hisoblang: $\log_{16}8$", r"$0{,}75$", [r"$0{,}5$", r"$1\frac{1}{3}$", r"$2$"], r"$\log_{2^4}2^3=\frac{3}{4}=0{,}75$.", lambda: norm(math.log(8, 16))),
  Q(r"$\log_a b==3$ bo'lsa, $\log_{a^2}b^4$ ni toping.", r"$6$", [r"$1{,}5$", r"$12$", r"$24$"], r"$\log_{a^2}b^4=\frac{4}{2}\log_a b$, ya'ni $2\cdot 3=6$.", lambda: norm(math.log(8**4, 2**2)), {'a': 2, 'b': 8}),
  Q(r"Hisoblang: $\log_5 2\cdot\log_4 25$", r"$1$", [r"$2$", r"$\frac{1}{2}$", r"$\log_5 4$"], r"$\log_4 25=\log_2 5$, demak $\log_5 2\cdot\log_2 5=1$.", lambda: norm(math.log(2, 5)*math.log(25, 4))),
  Q(r"Hisoblang: $\frac{\lg 8+\lg 18}{2\lg 2+\lg 3}$", r"$2$", [r"$1$", r"$12$", r"$\lg 12$"], r"$\lg 8+\lg 18=\lg 144$, $2\lg 2+\lg 3=\lg 12$; $\frac{\lg 144}{\lg 12}=2$.", lambda: norm(math.log10(144)/math.log10(12))),
  Q(r"Hisoblang: $2^{3+\log_2 5}$", r"$40$", [r"$11$", r"$13$", r"$30$"], r"$2^3\cdot 2^{\log_2 5}=8\cdot 5=40$.", lambda: norm(2**(3+math.log2(5)))),
  Q(r"Hisoblang: $\log_2(\log_3 81)$", r"$2$", [r"$3$", r"$4$", r"$\log_2 27$"], r"$\log_3 81=4$, $\log_2 4=2$.", lambda: norm(math.log2(math.log(81, 3)))),
  Q(r"$\lg 5==a$ bo'lsa, $\lg 40$ ni toping.", r"$3-2a$", [r"$3a-2$", r"$3+a$", r"$8a$"], r"$\lg 2=1-\lg 5$, $\lg 40=3\lg 2+\lg 5$. Demak $3(1-a)+a=3-2a$.", lambda: pick(math.log10(40), {'a': math.log10(5)}, "3-2a", "3a-2", "3+a", "8a"), {'a': math.log10(5)}),
])

T64 = topic(64, "Logarifmik funksiya va uning grafigi", [
  H("Ta'rif"),
  P(r"$y==\log_a x$ ($a>0$, $a\ne 1$) — **logarifmik funksiya**. U $y==a^x$ ga teskari funksiya, grafiklari $y==x$ to'g'ri chiziqqa nisbatan simmetrik."),
  G([r"\log_2 x", r"\log_{\frac{1}{2}}x"], (-1, 8), (-3, 4), [(1, 0), (2, 1), (4, 2), (4, -2)]),
  H("Xossalari"),
  TB(["Xossa", r"$a>1$", r"$0<a<1$"], [
    ["Aniqlanish sohasi", r"$(0;+\infty)$", r"$(0;+\infty)$"],
    ["Qiymatlar to'plami", "hamma sonlar", "hamma sonlar"],
    ["O'zgarishi", "o'sadi", "kamayadi"],
    ["Umumiy nuqta", r"$(1;0)$", r"$(1;0)$"],
  ]),
  H("Aniqlanish sohasini topish"),
  P(r"$y==\log_a f(x)$ uchun $f(x)>0$ tengsizlikni yechamiz. Noma'lum **asosda** bo'lsa, asos musbat va $1$ dan farqli ekani ham talab qilinadi."),
  H("Logarifm ishorasi"),
  L([r"Asos va son $1$ ning **bir tomonida** bo'lsa, logarifm musbat: $\log_2 5>0$, $\log_{0{,}3}0{,}1>0$.",
     r"Ular $1$ ning **har xil tomonida** bo'lsa, manfiy: $\log_{0{,}5}3<0$, $\log_2 0{,}7<0$."]),
  W(r"Logarifm ostida $0$ ham bo'la olmaydi — shart qat'iy: $f(x)>0$, $f(x)\ge 0$ emas."),
], [
  EX(r"$y==\log_3(2x-8)$ ning aniqlanish sohasini toping.", [r"$2x-8>0$.", r"$x>4$."], r"$(4;+\infty)$", sol=["$x>4$"]),
  EX(r"$y==\lg(9-x^2)$ ning aniqlanish sohasini toping.", [r"$9-x^2>0$, ya'ni $x^2<9$.", r"$-3<x<3$."], r"$(-3;3)$", sol=["$-3<x<3$"]),
  EX(r"Taqqoslang: $\log_{0{,}5}3$ va $\log_{0{,}5}5$", [r"Asos $1$ dan kichik — funksiya kamayadi.", r"$3<5$, demak $\log_{0{,}5}3>\log_{0{,}5}5$."], "Birinchisi katta"),
  EX(r"$y==\log_a x$ grafigi $(9;2)$ nuqtadan o'tadi. $a$ ni toping.", [r"$\log_a 9==2$, ya'ni $a^2==9$.", r"Asos musbat: $a==3$."], r"$3$", {'a': 3, 'x': 9, 'y': 2}),
], [
  DQ(r"$y==\log_5(x+7)$ ning aniqlanish sohasini toping.", r"$(-7;+\infty)$", [r"$[-7;+\infty)$", r"$(7;+\infty)$", r"$(0;+\infty)$"], r"$x+7>0$, $x>-7$.", r"\log_5(x+7)"),
  DQ(r"$y==\log_2(x^2-4x)$ ning aniqlanish sohasini toping.", r"$(-\infty;0)\cup(4;+\infty)$", [r"$(0;4)$", r"$(4;+\infty)$", r"$(-\infty;0]\cup[4;+\infty)$"], r"$x^2-4x>0$, ildizlar $0$ va $4$ — yechim tashqarisida.", r"\log_2(x^2-4x)"),
  Q(r"$y==\log_a x$ grafigi $(8;3)$ nuqtadan o'tadi. $a$ ni toping.", r"$2$", [r"$3$", r"$4$", r"$\frac{8}{3}$"], r"$a^3==8$, $a==2$.", lambda: only(F(a) for a in range(2, 50) if a**3 == 8), {'a': 2, 'x': 8, 'y': 3}),
  Q("Qaysi funksiya kamayuvchi?", r"$y==\log_{\frac{1}{3}}x$", [r"$y==\log_2 x$", r"$y==\lg x$", r"$y==\log_{\frac{5}{4}}x$"], r"Faqat birinchisida asos $1$ dan kichik: $\frac{1}{3}<1$.",
    lambda: only(o for o in (r"$y==\log_{\frac{1}{3}}x$", r"$y==\log_2 x$", r"$y==\lg x$", r"$y==\log_{\frac{5}{4}}x$") if value(fx(o), {'x': F(5)}) < value(fx(o), {'x': F(4)}))),
  DQ(r"$y==\frac{1}{\lg(x-2)}$ ning aniqlanish sohasini toping.", r"$(2;3)\cup(3;+\infty)$", [r"$(2;+\infty)$", r"$(3;+\infty)$", r"$[2;3)\cup(3;+\infty)$"], r"Ikki shart: $x-2>0$ va $\lg(x-2)\ne 0$, ya'ni $x-2\ne 1$, $x\ne 3$.", r"\frac{1}{\lg(x-2)}", ["$x>2$"]),
  Q("Eng katta sonni toping.", r"$\log_2 5$", [r"$2$", r"$\log_3 8$", r"$\log_4 15$"], r"$\log_2 5>\log_2 4$, ya'ni $2$ dan katta. $\log_3 8<\log_3 9$ va $\log_4 15<\log_4 16$, ya'ni $2$ dan kichik.", lambda: norm(max(math.log2(5), 2, math.log(8, 3), math.log(15, 4)))),
  Q(r"$y==\log_3(x-2)$ grafigi $Ox$ o'qini qaysi nuqtada kesadi?", r"$(3;0)$", [r"$(0;3)$", r"$(1;0)$", r"$(2;0)$"], r"$\log_3(x-2)==0$, $x-2==1$, $x==3$.", lambda: pt(only(rts(r"\log_3(x-2)==0")), 0), {'x': 3, 'y': 0}),
  Q(r"$y==\log_2 x$ funksiyaning $[0{,}5;8]$ kesmadagi eng katta qiymatini toping.", r"$3$", [r"$-1$", r"$4$", r"$8$"], r"Funksiya o'sadi, eng katta qiymat o'ng uchida: $\log_2 8=3$.", lambda: norm(max(value(r"\log_2 x", {'x': F(k, 6)}) for k in range(3, 49)))),
  Q("Qaysi son manfiy?", r"$\log_{0{,}5}3$", [r"$\log_2 3$", r"$\log_{0{,}3}0{,}1$", r"$\lg 5$"], r"$0{,}5$ va $3$ soni $1$ ning har xil tomonida — logarifm manfiy.", lambda: E(only(o for o in (r"\log_{0{,}5}3", r"\log_2 3", r"\log_{0{,}3}0{,}1", r"\lg 5") if value(o) < 0))),
  DQ(r"$y==\log_2(5-x)+\log_3(x+1)$ ning aniqlanish sohasini toping.", r"$(-1;5)$", [r"$[-1;5]$", r"$(-\infty;5)$", r"$(-5;1)$"], r"$5-x>0$ dan $x<5$; $x+1>0$ dan $x>-1$.", r"\log_2(5-x)+\log_3(x+1)", ["$x<5$", "$x>-1$"]),
])

T65 = topic(65, "Logarifmik tenglamalar", [
  H("Eng sodda tenglama"),
  P(r"$\log_a f(x)==c$ dan $f(x)==a^c$. Bu holda $f(x)$ o'z-o'zidan musbat chiqadi, chunki $a^c>0$."),
  H("Bir xil asosli logarifmlar"),
  P(r"$\log_a f(x)==\log_a g(x)$ dan $f(x)==g(x)$, bunda $f(x)>0$ va $g(x)>0$ bo'lishi shart."),
  W(r"Logarifmlarni qo'shib bitta qilganda **chet ildiz** paydo bo'lishi mumkin. Topilgan har bir $x$ ni **dastlabki** tenglamaga qo'yib, logarifm ostidagi ifodalar musbatligini tekshiring."),
  H("Yangi o'zgaruvchi"),
  P(r"$\log_2^2 x-5\log_2 x+6==0$ da $t==\log_2 x$. Bu yerda $t$ istalgan son bo'lishi mumkin — manfiy $t$ ni tashlamang!"),
  H("Boshqa usullar"),
  L([r"**Har xil asoslar:** bir asosga o'ting: $\log_4 x=\frac{1}{2}\log_2 x$.",
     r"**Noma'lum asosda:** $\log_x b==c$ dan $x^c==b$, $x>0$, $x\ne 1$.",
     r"**Noma'lum ham asosda, ham ko'rsatkichda** ($x^{\log_a x}==b$): ikkala tomonni logarifmlang.",
     r"$a^x==b$ ning yechimi: $x==\log_a b$."]),
], [
  EX(r"Tenglamani yeching: $\log_2(x-3)==4$", [r"$x-3==2^4$.", r"$x==19$."], r"$19$", R(19)),
  EX(r"Tenglamani yeching: $\log_3 x+\log_3(x-6)==3$", [r"$x(x-6)==27$, $x^2-6x-27==0$.", r"Ildizlari $9$ va $-3$. Manfiysida $\log_3 x$ ma'noga ega emas."], r"$9$", R(9)),
  EX(r"Tenglamani yeching: $\log_2^2 x-5\log_2 x+6==0$", [r"$t==\log_2 x$: $t^2-5t+6==0$, $t==2$ yoki $t==3$.", r"$x==2^2$ yoki $x==2^3$."], r"$4$ va $8$", T(r"\log_2 x", 4, 8)),
  EX(r"Tenglamani yeching: $x^{\log_2 x}==16$", [r"Ikkala tomonni $2$ asosga ko'ra logarifmlaymiz: $\log_2 x\cdot\log_2 x==4$.", r"$\log_2 x==2$ dan $x==4$; $\log_2 x==-2$ dan $x==\frac{1}{4}$."], r"$\frac{1}{4}$ va $4$", R(4, '1/4')),
], [
  Q(r"Tenglamani yeching: $\log_5(2x+1)==2$", r"$12$", [r"$4{,}5$", r"$13$", r"$15{,}5$"], r"$2x+1==25$, $x==12$.", lambda: only(rts(r"\log_5(2x+1)==2")), R(12)),
  Q(r"Tenglamani yeching: $\log_{\frac{1}{3}}x==-2$", r"$9$", [r"$-9$", r"$\frac{1}{9}$", r"$6$"], r"$x==\left(\frac{1}{3}\right)^{-2}$, ya'ni $9$.", lambda: only(rts(r"\log_{\frac{1}{3}}x==-2")), R(9)),
  Q(r"Tenglamani yeching: $\lg(x+3)==\lg(2x-5)$", r"$8$", [r"$-2$", r"$2$", "Ildizi yo'q"], r"$x+3==2x-5$, $x==8$. Logarifm ostida $11$ — musbat.", lambda: only(rts(r"\lg(x+3)==\lg(2x-5)")), R(8)),
  Q(r"Tenglamani yeching: $\log_2 x+\log_2(x+2)==3$", r"$2$", [r"$-4$", r"$-4$ va $2$", r"$4$"], r"$x(x+2)==8$, $x^2+2x-8==0$. Ildizlari $2$ va $-4$, manfiysi mos emas.", lambda: only(rts(r"\log_2 x+\log_2(x+2)==3")), R(2)),
  Q(r"Tenglamani yeching: $\log_3^2 x-\log_3 x-2==0$", r"$\frac{1}{3}$ va $9$", [r"$-1$ va $2$", r"Faqat $9$", r"$3$ va $9$"], r"$t==\log_3 x$: $t^2-t-2==0$, $t==2$ yoki $t==-1$. $x==9$ yoki $x==\frac{1}{3}$.", lambda: va(rts(r"\log_3^2 x-\log_3 x-2==0")), T(r"\log_3 x", 9, F(1, 3))),
  Q(r"Tenglamani yeching: $\log_x(x+6)==2$", r"$3$", [r"$-2$", r"$-2$ va $3$", r"$6$"], r"$x^2==x+6$, ildizlari $3$ va $-2$. Asos musbat bo'lishi kerak: $x==3$.", lambda: only(rts(r"\log_x(x+6)==2")), R(3)),
  Q(r"Tenglamani yeching: $\log_2(x^2-1)==3$", r"$-3$ va $3$", [r"Faqat $3$", r"$-2$ va $2$", r"$-9$ va $9$"], r"$x^2-1==8$, $x^2==9$. Ikkala ildizda ham logarifm ostida $8$ — musbat.", lambda: va(rts(r"\log_2(x^2-1)==3")), R(3, -3)),
  Q(r"Tenglamani yeching: $\log_4 x+\log_2 x==6$", r"$16$", [r"$4$", r"$8$", r"$64$"], r"$\frac{1}{2}\log_2 x+\log_2 x==6$, $\log_2 x==4$, $x==16$.", lambda: only(rts(r"\log_4 x+\log_2 x==6")), R(16)),
  Q(r"Tenglamani yeching: $\log_3(\log_2 x)==1$", r"$8$", [r"$6$", r"$9$", r"$5$"], r"$\log_2 x==3$, $x==8$.", lambda: only(rts(r"\log_3(\log_2 x)==1")), R(8)),
  Q(r"$2^x==7$ tenglamaning yechimini toping.", r"$\log_2 7$", [r"$\log_7 2$", r"$3{,}5$", r"$\sqrt{7}$"], r"Logarifm ta'rifiga ko'ra $x==\log_2 7$.", lambda: norm(math.log2(7)), [{'x': math.log2(7)}]),
])

T66 = topic(66, "Logarifmik tengsizliklar", [
  H("Asosiy qoida"),
  P(r"Ikkala tomonni bir xil asosli logarifm qilib yozamiz va logarifm belgisini tashlaymiz:"),
  TB(["Asos", r"$\log_a f(x)>\log_a g(x)$ dan"], [
    [r"$a>1$", r"$f(x)>g(x)$ va $g(x)>0$"], [r"$0<a<1$", r"$f(x)<g(x)$ va $f(x)>0$"],
  ]),
  P(r"Sonni ham logarifm qilib yozish mumkin: $3=\log_2 8$, $-2=\log_{0{,}5}4$."),
  W(r"Logarifm ostidagi ifodaning **musbatligi** shartini qo'shishni unutmang. $\log_2 x<3$ ning yechimi $x<8$ emas, $0<x<8$."),
  H("Ish tartibi"),
  L(["Aniqlanish sohasini yozing.", "Bir xil asosga keltirib, logarifmni tashlang (asos $1$ dan kichik bo'lsa, belgi almashadi).", "Natijani aniqlanish sohasi bilan **kesishtiring**."]),
  H("Kvadrat tengsizlikka keltirish"),
  P(r"$t==\log_a x$ deymiz, $t$ ning oralig'ini topamiz va $x$ ga qaytamiz: $1\le\log_2 x\le 2$ dan $2\le x\le 4$."),
], [
  EX(r"Tengsizlikni yeching: $\log_2(x-1)<3$", [r"Aniqlanish sohasi: $x-1$ musbat bo'lishi kerak.", r"$0<x-1<8$, demak $1<x<9$."], r"$(1;9)$", sol=["$1<x<9$"], sys=True),
  EX(r"Tengsizlikni yeching: $\log_{0{,}5}(x+2)\ge -2$", [r"$-2=\log_{0{,}5}4$. Asos $1$ dan kichik — belgi almashadi.", r"$0<x+2\le 4$, demak $-2<x\le 2$."], r"$(-2;2]$", sol=[r"$-2<x\le 2$"], sys=True),
  EX(r"Tengsizlikni yeching: $\log_3 x+\log_3(x-2)<1$", [r"Aniqlanish sohasi: $x>2$.", r"$x(x-2)<3$, ya'ni $x^2-2x-3<0$: $-1<x<3$.", r"Kesishma: $2<x<3$."], r"$(2;3)$", sol=["$2<x<3$", "$x>2$", "$-1<x<3$"], sys=True),
  EX(r"Tengsizlikni yeching: $\log_2^2 x-3\log_2 x+2\le 0$", [r"$t==\log_2 x$: $t^2-3t+2\le 0$, $1\le t\le 2$.", r"$2\le x\le 4$."], r"$[2;4]$", sol=[r"$2\le x\le 4$"], sys=True),
], [
  IQ(r"Tengsizlikni yeching: $\log_3 x>2$", r"$(9;+\infty)$", [r"$(6;+\infty)$", r"$(0;9)$", r"$(8;+\infty)$"], r"$2=\log_3 9$, asos $1$ dan katta: $x>9$.", r"$\log_3 x>2$"),
  IQ(r"Tengsizlikni yeching: $\log_2 x<3$", r"$(0;8)$", [r"$(-\infty;8)$", r"$(0;6)$", r"$(8;+\infty)$"], r"$3=\log_2 8$ va $x$ musbat: $0<x<8$.", r"$\log_2 x<3$"),
  IQ(r"Tengsizlikni yeching: $\log_{\frac{1}{3}}x>-1$", r"$(0;3)$", [r"$(3;+\infty)$", r"$(-\infty;3)$", r"$(0;\frac{1}{3})$"], r"$-1=\log_{\frac{1}{3}}3$, belgi almashadi: $0<x<3$.", r"$\log_{\frac{1}{3}}x>-1$"),
  IQ(r"Tengsizlikni yeching: $\log_5(x-4)\le 1$", r"$(4;9]$", [r"$(-\infty;9]$", r"$[4;9]$", r"$(4;5]$"], r"$0<x-4\le 5$, demak $4<x\le 9$.", r"$\log_5(x-4)\le 1$"),
  IQ(r"Tengsizlikni yeching: $\lg(2x-1)>\lg(x+3)$", r"$(4;+\infty)$", [r"$(0{,}5;+\infty)$", r"$(0{,}5;4)$", r"$(-3;+\infty)$"], r"$2x-1>x+3$, $x>4$. Bunda ikkala ifoda ham musbat.", r"$\lg(2x-1)>\lg(x+3)$"),
  IQ(r"Tengsizlikni yeching: $\log_{0{,}5}(x-1)>\log_{0{,}5}(5-x)$", r"$(1;3)$", [r"$(3;5)$", r"$(-\infty;3)$", r"$(1;5)$"], r"Belgi almashadi: $x-1<5-x$, $x<3$. Aniqlanish sohasi $1<x<5$ bilan kesishma: $1<x<3$.", r"$\log_{0{,}5}(x-1)>\log_{0{,}5}(5-x)$", ["$x<3$", "$1<x<5$"]),
  Q(r"$\log_2(x+1)\le 3$ tengsizlikning nechta butun yechimi bor?", r"$8$", [r"$7$", r"$9$", "Cheksiz ko'p"], r"$0<x+1\le 8$, $-1<x\le 7$: $0$ dan $7$ gacha $8$ ta.", lambda: F(sum(x+1 > 0 and math.log2(x+1) <= 3 for x in range(-50, 50))), sol=[r"$-1<x\le 7$"]),
  IQ(r"Tengsizlikni yeching: $\log_2^2 x<4$", r"$(0{,}25;4)$", [r"$(0;4)$", r"$(-2;2)$", r"$(4;+\infty)$"], r"$-2<\log_2 x<2$, demak $\frac{1}{4}<x<4$.", r"$\log_2^2 x<4$"),
  IQ(r"Tengsizlikni yeching: $\log_2(x^2-2x)\ge 3$", r"$(-\infty;-2]\cup[4;+\infty)$", [r"$[4;+\infty)$", r"$[-2;4]$", r"$(-\infty;0)\cup(2;+\infty)$"], r"$x^2-2x\ge 8$, $x^2-2x-8\ge 0$, ildizlar $-2$ va $4$ — yechim tashqarisida.", r"$\log_2(x^2-2x)\ge 3$"),
  IQ(r"Tengsizlikni yeching: $\lg(x-3)<0$", r"$(3;4)$", [r"$(-\infty;4)$", r"$(-\infty;3)$", r"$(4;+\infty)$"], r"$0=\lg 1$: $0<x-3<1$, demak $3<x<4$.", r"$\lg(x-3)<0$"),
])

T67 = topic(67, "Teskari funksiya", [
  H("Ta'rif"),
  P(r"$y==f(x)$ har bir $y$ ni **faqat bitta** $x$ da qabul qilsa, $x$ ni $y$ orqali ifodalash mumkin — bu **teskari funksiya**, $f^{-1}$. U asl funksiyaning ishini «orqaga qaytaradi»."),
  H("Topish tartibi"),
  L([r"$y==f(x)$ tenglamadan $x$ ni $y$ orqali ifodalang.", r"$x$ va $y$ harflarini almashtiring.", "Aniqlanish sohasini yozing: u asl funksiyaning qiymatlar to'plamiga teng."]),
  TB(["Funksiya", "Teskarisi"], [
    [r"$y==kx+b$", r"$y==\frac{x-b}{k}$"], [r"$y==a^x$", r"$y==\log_a x$"], [r"$y==x^3$", r"$y==\sqrt[3]{x}$"], [r"$y==x^2$, $x\ge 0$", r"$y==\sqrt{x}$"],
  ]),
  H("Xossalari"),
  L([r"$f$ ning aniqlanish sohasi — $f^{-1}$ ning qiymatlar to'plami va aksincha.", r"$(a;b)$ nuqta $f$ grafigida bo'lsa, $(b;a)$ nuqta $f^{-1}$ grafigida yotadi.", r"Grafiklar $y==x$ to'g'ri chiziqqa nisbatan simmetrik."]),
  G(["2^x", r"\log_2 x", "x"], (-3, 6), (-3, 6), [(1, 2), (2, 1), (2, 4), (4, 2)]),
  W(r"$f^{-1}(x)$ — bu $\frac{1}{f(x)}$ **emas**. $f(x)==2x$ uchun teskari funksiya $\frac{x}{2}$, $\frac{1}{2x}$ esa boshqa ifoda."),
  P(r"$f^{-1}(5)$ so'ralsa, teskari funksiyani topish shart emas: $f(x)==5$ tenglamani yechish kifoya."),
], [
  EX(r"$y==3x-6$ ga teskari funksiyani toping.", [r"$3x==y+6$, $x==\frac{y}{3}+2$.", r"Harflarni almashtiramiz."], r"$y==\frac{x}{3}+2$", [{'x': 4, 'y': 6}, {'x': 6, 'y': 4}]),
  EX(r"$y==\frac{2}{x-1}$ ga teskari funksiyani toping.", [r"$x-1==\frac{2}{y}$, $x==\frac{2}{y}+1$.", r"Harflarni almashtiramiz."], r"$y==\frac{2}{x}+1$", [{'x': 3, 'y': 1}, {'x': 1, 'y': 3}]),
  EX(r"$f(x)==2x+5$ bo'lsa, $f^{-1}(11)$ ni toping.", [r"$2x+5==11$.", r"$x==3$."], r"$3$"),
  EX(r"$y==2^x+1$ ga teskari funksiyani toping.", [r"$2^x==y-1$, $x==\log_2(y-1)$.", r"Harflarni almashtiramiz, bunda $x>1$."], r"$y==\log_2(x-1)$", [{'x': 3, 'y': 9}, {'x': 9, 'y': 3}]),
], [
  Q(r"$y==2x+8$ ga teskari funksiyani toping.", r"$y==\frac{1}{2}x-4$", [r"$y==\frac{1}{2}x+4$", r"$y==-2x-8$", r"$y==\frac{1}{2}x-8$"], r"$x==\frac{y-8}{2}$, ya'ni $\frac{y}{2}-4$. Harflarni almashtiramiz.", lambda: inverse("2x+8", r"$y==\frac{1}{2}x-4$", r"$y==\frac{1}{2}x+4$", r"$y==-2x-8$", r"$y==\frac{1}{2}x-8$"), {'x': 1, 'y': 10}),
  Q(r"$y==\frac{x-3}{5}$ ga teskari funksiyani toping.", r"$y==5x+3$", [r"$y==5x-3$", r"$y==5x+15$", r"$y==\frac{5}{x-3}$"], r"$x-3==5y$, $x==5y+3$.", lambda: inverse(r"\frac{x-3}{5}", "$y==5x+3$", "$y==5x-3$", "$y==5x+15$", r"$y==\frac{5}{x-3}$"), {'x': 13, 'y': 2}),
  Q(r"$f(x)==4x-7$ bo'lsa, $f^{-1}(5)$ ni toping.", r"$3$", [r"$-0{,}5$", r"$13$", r"$\frac{1}{13}$"], r"$4x-7==5$, $x==3$.", lambda: solve("4x-7==5"), None),
  Q(r"$y==\frac{3}{x+2}$ ga teskari funksiyani toping.", r"$y==\frac{3}{x}-2$", [r"$y==\frac{3}{x}+2$", r"$y==\frac{x+2}{3}$", r"$y==\frac{3}{x-2}$"], r"$x+2==\frac{3}{y}$, $x==\frac{3}{y}-2$.", lambda: inverse(r"\frac{3}{x+2}", r"$y==\frac{3}{x}-2$", r"$y==\frac{3}{x}+2$", r"$y==\frac{x+2}{3}$", r"$y==\frac{3}{x-2}$"), {'x': 1, 'y': 1}),
  Q(r"$y==5^x$ ga teskari funksiyani toping.", r"$y==\log_5 x$", [r"$y==x^5$", r"$y==\sqrt[5]{x}$", r"$y==5^{-x}$"], r"$5^x==y$ dan $x==\log_5 y$.", lambda: only(o for o in (r"$y==\log_5 x$", "$y==x^5$", r"$y==\sqrt[5]{x}$", "$y==5^{-x}$") if all(same([float(value(fx(o), {'x': F(5)**k})), float(k)]) for k in (-2, 1, 2, 3))), {'x': 2, 'y': 25}),
  Q(r"$y==\log_3(x-1)$ ga teskari funksiyani toping.", r"$y==3^x+1$", [r"$y==3^{x+1}$", r"$y==3^x-1$", r"$y==(x-1)^3$"], r"$x-1==3^y$, $x==3^y+1$.", lambda: inverse(r"\log_3(x-1)", "$y==3^x+1$", "$y==3^{x+1}$", "$y==3^x-1$", "$y==(x-1)^3$"), {'x': 10, 'y': 2}),
  Q(r"$y==\sqrt{x-4}$ ga teskari funksiyani toping ($x\ge 0$).", r"$y==x^2+4$", [r"$y==x^2-4$", r"$y==(x+4)^2$", r"$y==(x-4)^2$"], r"$x-4==y^2$, $x==y^2+4$. Teskari funksiya $x\ge 0$ da aniqlangan.", lambda: inverse(r"\sqrt{x-4}", "$y==x^2+4$", "$y==x^2-4$", "$y==(x+4)^2$", "$y==(x-4)^2$"), {'x': 13, 'y': 3}),
  Q(r"$f(x)==ax+5$ ga teskari funksiya grafigi $(3;-1)$ nuqtadan o'tadi. $a$ ni toping.", r"$2$", [r"$-2$", r"$-\frac{4}{3}$", r"$8$"], r"Asl funksiya grafigi $(-1;3)$ nuqtadan o'tadi: $-a+5==3$, $a==2$.", lambda: solve("-x+5==3")),
  Q(r"$y==\sqrt{x}+2$ ga teskari funksiyaning aniqlanish sohasini toping.", r"$[2;+\infty)$", [r"$[0;+\infty)$", r"$(2;+\infty)$", r"$[-2;+\infty)$"], r"U asl funksiyaning qiymatlar to'plamiga teng: eng kichik qiymat $0+2=2$.", lambda: r"$[{};+\infty)$".format(min(v for x in GRID if (v := at(r"\sqrt{x}+2", {'x': x})) is not None))),
  Q(r"$y==\frac{2x+1}{x-3}$ ga teskari funksiyani toping.", r"$y==\frac{3x+1}{x-2}$", [r"$y==\frac{x-3}{2x+1}$", r"$y==\frac{3x-1}{x+2}$", r"$y==\frac{2x-1}{x+3}$"], r"$y(x-3)==2x+1$, $x(y-2)==3y+1$, $x==\frac{3y+1}{y-2}$.", lambda: inverse(r"\frac{2x+1}{x-3}", r"$y==\frac{3x+1}{x-2}$", r"$y==\frac{x-3}{2x+1}$", r"$y==\frac{3x-1}{x+2}$", r"$y==\frac{2x-1}{x+3}$"), {'x': 4, 'y': 9}),
])

def ints(cond, n=40):
    return [(x, y) for x in range(-n, n+1) for y in range(-n, n+1) if cond(x, y)]

T68 = topic(68, "Murakkab tenglama, tengsizlik va sistemalar", [
  H("Ko'paytma nolga teng"),
  P(r"$A\cdot B==0$ bo'lsa, $A==0$ yoki $B==0$ — lekin ikkinchi ko'paytuvchi shu nuqtada **ma'noga ega** bo'lishi kerak."),
  P(r"$(x^2-4)\sqrt{x-1}==0$ da $x==-2$ ildiz emas: u yerda $\sqrt{x-1}$ mavjud emas."),
  H("Aralash tengsizliklar — intervallar usuli"),
  L(["Aniqlanish sohasini toping.", "Har bir ko'paytuvchining nollarini son o'qiga qo'ying.", "Har oraliqda ishorani sinov nuqtasi bilan aniqlang."]),
  H("Funksiya xossalaridan foydalanish"),
  L([r"**Baholash:** chap tomon $c$ dan katta emas, o'ng tomon $c$ dan kichik emas bo'lsa, ikkalasi ham $c$ ga teng bo'ladi.",
     r"**Manfiy bo'lmagan sonlar yig'indisi** nol bo'lsa, har biri nol: $A^2+B^2==0$ dan $A==0$ va $B==0$.",
     r"**Aniqlanish sohasi** bitta nuqtadan iborat bo'lsa, shu nuqtani tekshirish yetadi."]),
  H("Ko'rsatkichli va logarifmik sistemalar"),
  P(r"Har bir tenglamani soddalashtirib, odatdagi algebraik sistemaga keltiramiz: $2^x\cdot 2^y==32$ dan $x+y==5$, $\log_2 x+\log_2 y==5$ dan $xy==32$ ($x$ va $y$ musbat)."),
  W("Sistemada topilgan har bir juftlikni **dastlabki** tenglamalarga qo'yib ko'ring: logarifm va ildiz shartlari buzilmasin."),
], [
  EX(r"Tenglamani yeching: $(x^2-4)\sqrt{x-1}==0$", [r"$\sqrt{x-1}==0$ dan $x==1$.", r"$x^2-4==0$ ning ildizlari $2$ va $-2$, lekin $-2$ da ildiz osti manfiy."], r"$1$ va $2$", R(1, 2)),
  EX(r"Sistemani yeching: $x+y==5$, $2^x+2^y==12$", [r"$2^x\cdot 2^y==32$, $2^x+2^y==12$ — bu sonlar $4$ va $8$.", r"$x==2$, $y==3$ yoki $x==3$, $y==2$."], r"$(2;3)$ va $(3;2)$", [{'x': 2, 'y': 3}, {'x': 3, 'y': 2}]),
  EX(r"Sistemani yeching: $x+y==12$, $\log_2 x+\log_2 y==5$", [r"$xy==32$, $x+y==12$.", r"$t^2-12t+32==0$: $t==4$ yoki $t==8$."], r"$(4;8)$ va $(8;4)$", [{'x': 4, 'y': 8, 't': 4}, {'x': 8, 'y': 4, 't': 8}]),
  EX(r"Tengsizlikni yeching: $\frac{2^x-8}{x+1}\le 0$", [r"Surat $3$ da nol, maxraj $-1$ da nol (kirmaydi).", r"$x$ ning $0$ qiymatida kasr $-7$ — manfiy, demak yechim shu ikki nuqta orasida: $-1<x\le 3$."], r"$(-1;3]$", sol=[r"$-1<x\le 3$"], sys=True),
], [
  Q(r"Tenglamani yeching: $(x^2-9)\sqrt{x-2}==0$", r"$2$ va $3$", [r"$-3$ va $3$", r"$-3$, $2$ va $3$", r"Faqat $3$"], r"$x==2$ yoki $x^2==9$. $-3$ da ildiz osti manfiy, u mos emas.", lambda: va(rts(r"(x^2-9)\sqrt{x-2}==0")), R(2, 3)),
  Q(r"$3^x\cdot 3^y==27$, $2^{x-y}==2$ bo'lsa, $xy$ ni toping.", r"$2$", [r"$1$", r"$3$", r"$4$"], r"$x+y==3$, $x-y==1$: $x==2$, $y==1$.", lambda: F(only(x*y for x, y in ints(lambda x, y: F(3)**(x+y) == 27 and F(2)**(x-y) == 2))), {'x': 2, 'y': 1}),
  Q(r"$\lg x+\lg y==2$, $x+y==25$ bo'lsa, $|x-y|$ ni toping.", r"$15$", [r"$5$", r"$10$", r"$20$"], r"$xy==100$, $x+y==25$: sonlar $5$ va $20$, ayirmasi $15$.", lambda: F(only({abs(x-y) for x, y in ints(lambda x, y: x > 0 and y > 0 and x*y == 100 and x+y == 25)})), {'x': 5, 'y': 20}),
  IQ(r"Tengsizlikni yeching: $(x-4)\sqrt{x-1}\le 0$", r"$[1;4]$", [r"$(-\infty;4]$", r"$(1;4)$", r"$[4;+\infty)$"], r"Ildiz manfiy emas, demak $x-4$ musbat bo'lmasligi kerak: $x\le 4$. Ildiz mavjud bo'lishi uchun $x\ge 1$.", r"$(x-4)\sqrt{x-1}\le 0$", [r"$x\le 4$", r"$x\ge 1$"]),
  IQ(r"Tengsizlikni yeching: $(2^x-4)(x-5)<0$", r"$(2;5)$", [r"$(-\infty;2)$", r"$(4;5)$", r"$(-\infty;2)\cup(5;+\infty)$"], r"Nollari $2$ va $5$. Orasida birinchi qavs musbat, ikkinchisi manfiy: $2<x<5$.", "$(2^x-4)(x-5)<0$"),
  Q(r"$|x^2-5x|==6$ tenglamaning nechta ildizi bor?", r"$4$", [r"$1$", r"$2$", r"$3$"], r"$x^2-5x==6$ dan $6$ va $-1$; $x^2-5x==-6$ dan $2$ va $3$.", lambda: F(len(rts("|x^2-5x|==6"))), R(6, -1, 2, 3)),
  Q(r"Tenglamani yeching: $\sqrt{x-3}+\sqrt{3-x}==x-3$", r"$3$", [r"$0$", r"$-3$ va $3$", "Ildizi yo'q"], r"Aniqlanish sohasi: $x\ge 3$ va $x\le 3$, ya'ni faqat $x==3$. Bu nuqtada ikkala tomon ham nol.", lambda: only(rts(r"\sqrt{x-3}+\sqrt{3-x}==x-3")), R(3), [r"$x\ge 3$", r"$x\le 3$"]),
  Q(r"$x^2+y^2-2x+4y+5==0$ bo'lsa, $x+y$ ni toping.", r"$-1$", [r"$-3$", r"$1$", r"$3$"], r"$(x-1)^2+(y+2)^2==0$ — ikkala kvadrat ham nol: $x==1$, $y==-2$.", lambda: F(only(x+y for x, y in ints(lambda x, y: x*x+y*y-2*x+4*y+5 == 0))), {'x': 1, 'y': -2}),
  Q(r"Tenglamani yeching: $2^{\sqrt{x}}==8$", r"$9$", [r"$3$", r"$6$", r"$64$"], r"$\sqrt{x}==3$, $x==9$.", lambda: only(rts(r"2^{\sqrt{x}}==8")), R(9)),
  IQ(r"Tengsizlikni yeching: $\frac{\log_2 x-1}{x-5}<0$", r"$(2;5)$", [r"$(0;5)$", r"$(0;2)\cup(5;+\infty)$", r"$(1;5)$"], r"Surat $2$ da, maxraj $5$ da nol. Bu nuqtalar orasida surat musbat, maxraj manfiy: $2<x<5$.", r"$\frac{\log_2 x-1}{x-5}<0$"),
])

TOPICS = [T63, T64, T65, T66, T67, T68]
