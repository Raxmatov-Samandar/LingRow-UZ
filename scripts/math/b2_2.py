# 2-bo'lim, 26–30-mavzular. Yozuv qoidalari — b1.py va mathlib.py boshida.
from itertools import product
from mathlib import *

def span(f, *ranges):
    """Bir necha oraliqdagi (ochiq) sonlardan tuzilgan ifodaning chegaralari — burchak nuqtalar bo'yicha."""
    vs = [f(*p) for p in product(*ranges)]
    return min(vs), max(vs)

T26 = topic(26, "Protsent (foiz)", [
  H("Foiz nima"),
  P(r"**Foiz** — sonning yuzdan biri: $1\%=\frac{1}{100}=0{,}01$. Foizni o'nli kasrga aylantirish uchun $100$ ga bo'lamiz: $35\%=0{,}35$, $4\%=0{,}04$, $120\%=1{,}2$."),
  TB(["Foiz", "Kasr", "Foiz", "Kasr"], [
    [r"$50\%$", r"$\frac{1}{2}$", r"$20\%$", r"$\frac{1}{5}$"],
    [r"$25\%$", r"$\frac{1}{4}$", r"$10\%$", r"$\frac{1}{10}$"],
    [r"$75\%$", r"$\frac{3}{4}$", r"$12{,}5\%$", r"$\frac{1}{8}$"],
  ]),
  H("Uch asosiy masala"),
  L([r"**Sonning foizini topish** — songa ko'paytiramiz: $240$ ning $15\%$ i: $240\cdot 0{,}15=36$.",
     r"**Foiziga ko'ra sonni topish** — foizga bo'lamiz: $30\%$ i $60$ bo'lgan son: $60:0{,}3=200$.",
     r"**Necha foiz tashkil etadi** — nisbatni foizga aylantiramiz: $18$ soni $45$ ning $\frac{18}{45}=40\%$ i."]),
  H("Oshirish va kamaytirish"),
  P(r"$p$ foizga **oshirish** — $1+\frac{p}{100}$ ga, **kamaytirish** — $1-\frac{p}{100}$ ga ko'paytirish. Masalan, $20\%$ ga oshirish — $1{,}2$ ga, $20\%$ ga arzonlashtirish — $0{,}8$ ga ko'paytirish."),
  W(r"Ketma-ket foizlar **qo'shilmaydi**. Narx $20\%$ ga oshib, keyin $20\%$ ga tushsa: $1{,}2\cdot 0{,}8=0{,}96$, ya'ni $4\%$ ga arzonlashadi."),
  H("Murakkab foiz"),
  P(r"Omonatga har yili $p$ foiz **ustiga** qo'shilsa, $n$ yildan keyin summa quyidagicha bo'ladi:"),
  FM(r"S==S_0\cdot\left(1+\frac{p}{100}\right)^n"),
], [
  EX(r"$350$ ning $12\%$ ini toping.", [r"$12\%=0{,}12$.", r"$350\cdot 0{,}12=42$."], r"$42$"),
  EX(r"$15\%$ i $27$ ga teng bo'lgan sonni toping.", [r"$0{,}15x==27$.", r"$x==27:0{,}15$, $27:0{,}15=180$."], r"$180$", {'x': 180}),
  EX(r"Narxi $400\,000$ so'm bo'lgan tovar $25\%$ ga arzonlashdi. Yangi narxini toping.", [r"$100\%-25\%=75\%$ i qoladi.", r"$400\,000\cdot 0{,}75=300\,000$."], r"$300\,000$ so'm"),
  EX(r"Narx $30\%$ ga oshib, keyin $20\%$ ga kamaydi. Natijada narx qanday o'zgardi?", [r"$1{,}3\cdot 0{,}8=1{,}04$.", r"$1{,}04-1=4\%$."], r"$4\%$ ga oshdi"),
], [
  Q(r"$480$ ning $35\%$ ini toping.", r"$168$", [r"$144$", r"$158$", r"$312$"], r"$480\cdot 0{,}35=168$.", lambda: 480*F(35, 100)),
  Q(r"$24\%$ i $60$ ga teng bo'lgan sonni toping.", r"$250$", [r"$14{,}4$", r"$144$", r"$240$"], r"$60:0{,}24=250$.", lambda: 60/F(24, 100)),
  Q(r"$36$ soni $80$ ning necha foizini tashkil etadi?", r"$45\%$", [r"$36\%$", r"$44\%$", r"$55\%$"], r"$\frac{36}{80}=0{,}45=45\%$.", lambda: F(36, 80)),
  Q(r"Oylik $4\,000\,000$ so'm edi, $15\%$ ga oshirildi. Yangi oylik necha so'm?", r"$4\,600\,000$", [r"$4\,150\,000$", r"$4\,500\,000$", r"$5\,500\,000$"], r"$4\,000\,000\cdot 1{,}15=4\,600\,000$.", lambda: 4000000*F(115, 100)),
  Q(r"Tovar $20\%$ chegirma bilan $240\,000$ so'mga sotildi. Uning avvalgi narxi necha so'm edi?", r"$300\,000$", [r"$260\,000$", r"$288\,000$", r"$320\,000$"], r"$0{,}8x==240\,000$, $x==300\,000$. $20\%$ ni yangi narxdan emas, avvalgisidan hisoblaymiz.", lambda: solve(r"0{,}8x==240\,000"), {'x': 300000}),
  Q(r"Narx avval $10\%$ ga, keyin yana $10\%$ ga oshirildi. Jami necha foizga oshdi?", r"$21\%$", [r"$11\%$", r"$20\%$", r"$22\%$"], r"$1{,}1\cdot 1{,}1=1{,}21$, demak $21\%$ ga oshdi.", lambda: F(11, 10)**2-1),
  Q(r"Kvadratning tomoni $20\%$ ga uzaytirildi. Uning yuzi necha foizga ortdi?", r"$44\%$", [r"$20\%$", r"$40\%$", r"$48\%$"], r"$1{,}2^2=1{,}44$, demak $44\%$ ga ortdi.", lambda: F(12, 10)**2-1),
  Q(r"Bankka $10\,000\,000$ so'm yiliga $20\%$ murakkab foiz bilan qo'yildi. $2$ yildan keyin necha so'm bo'ladi?", r"$14\,400\,000$", [r"$12\,400\,000$", r"$14\,000\,000$", r"$14\,800\,000$"], r"$10\,000\,000\cdot 1{,}2^2=14\,400\,000$.", lambda: 10**7*F(12, 10)**2),
  Q(r"Sinfdagi $30$ o'quvchining $40\%$ i o'g'il bolalar. Nechta qiz bor?", r"$18$", [r"$12$", r"$15$", r"$20$"], r"Qizlar $100\%-40\%=60\%$: $30\cdot 0{,}6=18$.", lambda: 30*F(60, 100)),
  Q(r"$a$ soni $b$ dan $25\%$ ga katta. $b$ soni $a$ dan necha foiz kichik?", r"$20\%$", [r"$15\%$", r"$25\%$", r"$75\%$"], r"$a==1{,}25b$, demak $\frac{b}{a}==\frac{1}{1{,}25}$. $1:1{,}25=0{,}8$, ya'ni $20\%$ kichik.", lambda: 1-1/F(125, 100), {'a': 5, 'b': 4}),
])

T27 = topic(27, "Sonlarga oid masalalar. Sodda mushohada", [
  H("Sonning raqamlar orqali yozilishi"),
  P(r"Raqamlari $a$ va $b$ bo'lgan ikki xonali son $10a+b$ ga, uch xonali son $100a+10b+c$ ga teng. Birinchi raqam $0$ bo'la olmaydi."),
  P(r"Raqamlar o'rni almashsa: $10a+b-(10b+a)=9(a-b)$ — ayirma har doim $9$ ga bo'linadi. Yig'indi esa $11$ ga: $10a+b+(10b+a)=11(a+b)$."),
  H("Raqam qo'shib yozish"),
  L([r"Sonning **o'ng** tomoniga $5$ raqami yozilsa, son $10x+5$ bo'ladi.", r"Ikki xonali sonning **chap** tomoniga $5$ yozilsa, son $500+x$ bo'ladi."]),
  H("Qoldiqli bo'lish"),
  P(r"$a$ ni $b$ ga bo'lganda bo'linma $q$, qoldiq $r$ bo'lsa, $a==bq+r$. Haftaning kunlari $7$ kunda takrorlanadi, shuning uchun «$100$ kundan keyin qaysi kun» savoli $100=7\cdot 14+2$ — ya'ni $2$ kun oldinga suriladi."),
  H("Mushohada usullari"),
  L(["**Oxiridan boshlash:** natija ma'lum bo'lsa, amallarni teskari tartibda bajaring.",
     "**Eng yomon hol:** «kamida nechta olish kerak» savolida omad umuman kelmagan holatni tasavvur qiling va bitta qo'shing.",
     "**Oraliqlar:** bir qatorga ekilgan daraxtlar soni oraliqlar sonidan bitta ko'p."]),
  W(r"Yog'ochni $5$ bo'lakka bo'lish uchun $4$ marta arralanadi: kesishlar soni bo'laklar sonidan bitta kam."),
], [
  EX(r"Ikki xonali sonning raqamlari yig'indisi $9$. O'rinlari almashtirilsa, son $27$ ga ortadi. Sonni toping.", [r"$a+b==9$ va $9(b-a)==27$, ya'ni $b-a==3$.", r"$2b==12$, $b==6$, $a==3$."], r"$36$", {'a': 3, 'b': 6}),
  EX(r"Sonning o'ng tomoniga $4$ yozilsa, u $301$ ga ortadi. Sonni toping.", [r"Yangi son $10x+4$: $10x+4==x+301$.", r"$9x==297$, $x==33$."], r"$33$", {'x': 33}),
  EX(r"Bugun chorshanba. $100$ kundan keyin haftaning qaysi kuni bo'ladi?", [r"$100=7\cdot 14+2$.", r"Chorshanbadan $2$ kun keyin — juma."], "Juma"),
  EX(r"Qutida $5$ ta qizil va $7$ ta ko'k shar bor. Qaramasdan kamida nechta shar olinsa, orasida albatta qizili bo'ladi?", [r"Eng yomon holda avval $7$ ta ko'k shar chiqadi.", r"Keyingisi albatta qizil: $7+1=8$."], r"$8$ ta"),
], [
  Q(r"Ikki xonali sonning raqamlari yig'indisi $12$, o'nlar raqami birlar raqamidan $4$ ta katta. Sonni toping.", r"$84$", [r"$48$", r"$75$", r"$93$"], r"$a+b==12$, $a-b==4$: $a==8$, $b==4$.", lambda: F(only(10*a+b for a in range(1, 10) for b in range(10) if a+b == 12 and a-b == 4)), {'a': 8, 'b': 4}),
  Q(r"Ikki xonali son va uning raqamlari o'rni almashgani ayirmasi $45$. Raqamlar ayirmasini toping.", r"$5$", [r"$4$", r"$6$", r"$9$"], r"$9(a-b)==45$, demak $a-b==5$.", lambda: F(only({a-b for a in range(1, 10) for b in range(10) if 10*a+b-(10*b+a) == 45})), {'a': 7, 'b': 2}),
  Q(r"Ikki xonali sonning chap tomoniga $3$ raqami yozilsa, u $5$ marta ortadi. Sonni toping.", r"$75$", [r"$60$", r"$65$", r"$80$"], r"$300+x==5x$, $4x==300$, $x==75$.", lambda: F(only(x for x in range(10, 100) if 300+x == 5*x)), {'x': 75}),
  Q(r"Bugun seshanba. $60$ kundan keyin haftaning qaysi kuni bo'ladi?", "Shanba", ["Juma", "Payshanba", "Yakshanba"], r"$60=7\cdot 8+4$. Seshanbadan $4$ kun keyin — shanba.",
    lambda: ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"][(1+60) % 7]),
  Q(r"Bir son o'yladim, uni $3$ ga ko'paytirib, $7$ ni qo'shdim va $4$ ga bo'ldim — $10$ chiqdi. Qaysi sonni o'yladim?", r"$11$", [r"$9$", r"$10$", r"$13$"], r"Oxiridan boshlaymiz: $10\cdot 4=40$, $40-7=33$, $33:3=11$.", lambda: solve(r"\frac{3x+7}{4}==10")),
  Q(r"Uzunligi $120$ m bo'lgan yo'lakning bir tomoniga boshidan oxirigacha har $6$ m da daraxt ekildi. Nechta daraxt kerak bo'ldi?", r"$21$", [r"$19$", r"$20$", r"$22$"], r"Oraliqlar: $120:6=20$. Daraxtlar bitta ko'p: $20+1=21$.", lambda: F(len(range(0, 121, 6)))),
  Q(r"Yog'ochni bir marta arralashga $3$ daqiqa ketadi. Uni $8$ bo'lakka bo'lish uchun necha daqiqa kerak?", r"$21$", [r"$18$", r"$24$", r"$27$"], r"$8$ bo'lak uchun $7$ ta kesish: $7\cdot 3=21$.", lambda: F((8-1)*3)),
  Q(r"Qutida $4$ xil rangdagi paypoqlar aralash yotibdi. Qaramasdan kamida nechta paypoq olinsa, ikkitasi albatta bir xil rangda bo'ladi?", r"$5$", [r"$2$", r"$4$", r"$8$"], r"Eng yomon holda $4$ tasi $4$ xil rangda chiqadi, beshinchisi albatta takrorlanadi: $4+1=5$.", lambda: F(only(n for n in range(1, 9) if any(len(set(p)) == n-1 for p in product(range(4), repeat=n-1)) and all(len(set(p)) < n for p in product(range(4), repeat=n)) ))),
  Q(r"$1$ dan $100$ gacha sonlar yozilganda $7$ raqami necha marta ishlatiladi?", r"$20$", [r"$10$", r"$11$", r"$19$"], r"Birlar xonasida $10$ marta, o'nlar xonasida ($70$ dan $79$ gacha) yana $10$ marta: $10+10=20$.", lambda: F(sum(str(i).count('7') for i in range(1, 101)))),
  Q(r"Natural sonni $12$ ga bo'lganda qoldiq $7$. Shu sonni $4$ ga bo'lganda qoldiq nechaga teng?", r"$3$", [r"$0$", r"$1$", r"$2$"], r"Son $12q+7$ ga teng: $12q+7=4(3q+1)+3$, qoldiq $3$.", lambda: F(only({n % 4 for n in range(1, 2000) if n % 12 == 7}))),
])

T28 = topic(28, "Tengsizliklarni isbotlash va ular ustida amallar", [
  H("Taqqoslash qoidasi"),
  P(r"$a>b$ degani — $a-b$ ayirma **musbat** degani. Shuning uchun ikki ifodani taqqoslashda ayirmasini tuzib, ishorasini aniqlaymiz."),
  H("Tengsizlikning xossalari"),
  L([r"Ikkala tomonga bir xil son qo'shilsa yoki ayrilsa, belgi **o'zgarmaydi**.",
     r"Ikkala tomon **musbat** songa ko'paytirilsa yoki bo'linsa, belgi o'zgarmaydi.",
     r"Ikkala tomon **manfiy** songa ko'paytirilsa yoki bo'linsa, belgi **teskarisiga almashadi**: $3>2$, lekin $-3<-2$."]),
  H("Ikki tengsizlik ustida amallar"),
  L([r"**Qo'shish:** bir xil belgili tengsizliklarni hadlab qo'shish mumkin.",
     r"**Ko'paytirish:** hamma tomonlari musbat bo'lsa, hadlab ko'paytirish mumkin.",
     r"**Ayirish:** hadlab ayirib **bo'lmaydi**. $a-b$ ni baholash uchun avval $-b$ ni topib, keyin qo'shamiz."]),
  P(r"$2<a<3$ va $4<b<5$ bo'lsin. $-5<-b<-4$ ni qo'shsak, $-3<a-b<-1$ chiqadi."),
  W(r"$a-b$ ni baholashda kichigidan kichigini ayirmang. Eng kichik qiymat — $a$ ning kichigidan $b$ ning **kattasini** ayirganda chiqadi."),
  H("Isbotlashda foydali tengsizliklar"),
  FM(r"a^2\ge 0, \qquad a^2+b^2\ge 2ab"),
  P(r"Ikkinchisi birinchisidan kelib chiqadi: $a^2+b^2-2ab=(a-b)^2$, kvadrat esa manfiy emas."),
  P(r"**Koshi tengsizligi:** musbat sonlarning o'rta arifmetigi o'rta geometrigidan kichik emas. Xususan, musbat $a$ uchun $a+\frac{1}{a}$ kamida $2$ ga teng."),
], [
  EX(r"Isbotlang: istalgan $a$ da $a^2+9\ge 6a$", [r"Ayirmani tuzamiz: $a^2+9-6a=(a-3)^2$.", r"$(a-3)^2\ge 0$, demak $a^2+9\ge 6a$."], "Isbotlandi"),
  EX(r"$1<a<4$ va $2<b<3$ bo'lsa, $2a+b$ qaysi oraliqda?", [r"$2<2a<8$.", r"$2<b<3$ ni qo'shamiz: $4<2a+b<11$."], r"$4<2a+b<11$"),
  EX(r"$3<a<5$ va $1<b<2$ bo'lsa, $a-b$ qaysi oraliqda?", [r"$-2<-b<-1$.", r"Qo'shamiz: $3+(-2)=1$ va $5+(-1)=4$."], r"$1<a-b<4$"),
  EX(r"$x>0$ bo'lsa, $x+\frac{9}{x}$ ning eng kichik qiymatini toping.", [r"$x+\frac{9}{x}-6=\frac{(x-3)^2}{x}$ — manfiy emas.", r"Demak ifoda $6$ dan kichik bo'lmaydi, $x==3$ da aynan $6$ ga teng: $3+\frac{9}{3}=6$."], r"$6$", {'x': 3}),
], [
  Q(r"$a>b$ bo'lsa, qaysi tengsizlik doim to'g'ri?", r"$-2a<-2b$", [r"$-2a>-2b$", r"$2a<2b$", r"$a-2<b-2$"], r"$-2$ manfiy son, ko'paytirganda belgi almashadi: $-2a<-2b$.",
    lambda: only(o for o in ("$-2a<-2b$", "$-2a>-2b$", "$2a<2b$", "$a-2<b-2$") if all(holds(o, {'a': a, 'b': b}) for a in range(-9, 10) for b in range(-9, a)))),
  Q(r"$2<a<5$, $3<b<4$ bo'lsa, $a+b$ qaysi oraliqda?", r"$5<a+b<9$", [r"$2<a+b<4$", r"$5<a+b<8$", r"$6<a+b<20$"], r"Hadlab qo'shamiz: $2+3=5$ va $5+4=9$.", lambda: "${}<a+b<{}$".format(*span(lambda a, b: a+b, (2, 5), (3, 4)))),
  Q(r"$2<a<5$, $3<b<4$ bo'lsa, $a-b$ qaysi oraliqda?", r"$-2<a-b<2$", [r"$-1<a-b<1$", r"$-1<a-b<2$", r"$1<a-b<2$"], r"Eng kichigi $2-4=-2$, eng kattasi $5-3=2$.", lambda: "${}<a-b<{}$".format(*span(lambda a, b: a-b, (2, 5), (3, 4)))),
  Q(r"$2<a<3$, $4<b<6$ bo'lsa, $ab$ qaysi oraliqda?", r"$8<ab<18$", [r"$6<ab<9$", r"$8<ab<12$", r"$12<ab<18$"], r"Hamma tomon musbat, hadlab ko'paytiramiz: $2\cdot 4=8$ va $3\cdot 6=18$.", lambda: "${}<ab<{}$".format(*span(lambda a, b: a*b, (2, 3), (4, 6)))),
  Q(r"$-1<x<4$ bo'lsa, $3-2x$ qaysi oraliqda?", r"$-5<3-2x<5$", [r"$-8<3-2x<2$", r"$1<3-2x<5$", r"$5<3-2x<11$"], r"$-2$ ga ko'paytirsak: $-8<-2x<2$. $3$ ni qo'shamiz: $-5<3-2x<5$.", lambda: "${}<3-2x<{}$".format(*span(lambda x: 3-2*x, (-1, 4))), sol=["$-1<x<4$"]),
  Q(r"$6<a<12$, $2<b<3$ bo'lsa, $\frac{a}{b}$ qaysi oraliqda?", r"$2<\frac{a}{b}<6$", [r"$3<\frac{a}{b}<4$", r"$2<\frac{a}{b}<4$", r"$12<\frac{a}{b}<36$"], r"Eng kichigi: $6:3=2$. Eng kattasi: $12:2=6$.", lambda: r"${}<\frac{{a}}{{b}}<{}$".format(*span(lambda a, b: F(a, b), (6, 12), (2, 3)))),
  Q(r"$x>0$ bo'lsa, $x+\frac{16}{x}$ ning eng kichik qiymatini toping.", r"$8$", [r"$4$", r"$16$", r"$17$"], r"$x+\frac{16}{x}-8=\frac{(x-4)^2}{x}$ — manfiy emas. $x==4$ da qiymat $4+4=8$.", lambda: min(F(k, 10)+16/F(k, 10) for k in range(1, 2000)), {'x': 4}),
  Q(r"$a<b<0$ bo'lsa, qaysi tengsizlik noto'g'ri?", r"$a^2<b^2$", [r"$a+b<0$", r"$ab>0$", r"$-a>-b$"], r"$a$ ning moduli kattaroq, shuning uchun $a^2>b^2$. Masalan, $-3<-2$, lekin $9>4$.",
    lambda: only(o for o in ("$a^2<b^2$", "$a+b<0$", "$ab>0$", "$-a>-b$") if not all(holds(o, {'a': a, 'b': b}) for b in range(-9, 0) for a in range(-20, b)))),
  Q(r"Tomonlari $a$ va $b$ sm bo'lgan to'g'ri to'rtburchakda $3<a<4$, $5<b<7$. Perimetr $P$ qaysi oraliqda?", r"$16<P<22$", [r"$8<P<11$", r"$15<P<28$", r"$16<P<28$"], r"$8<a+b<11$, ikkala tomonni $2$ ga ko'paytiramiz.", lambda: "${}<P<{}$".format(*span(lambda a, b: 2*(a+b), (3, 4), (5, 7)))),
  Q(r"$a^2+b^2$ va $2ab$ ni taqqoslang.", r"$a^2+b^2\ge 2ab$", [r"$a^2+b^2\le 2ab$", r"$a^2+b^2>2ab$", r"$a^2+b^2<2ab$"], r"$a^2+b^2-2ab=(a-b)^2$, u manfiy emas. $a==b$ bo'lganda tenglik bajariladi, shuning uchun qat'iy belgi qo'yib bo'lmaydi.",
    lambda: only(o for o in (r"$a^2+b^2\ge 2ab$", r"$a^2+b^2\le 2ab$", "$a^2+b^2>2ab$", "$a^2+b^2<2ab$") if all(holds(o, {'a': a, 'b': b}) for a in range(-6, 7) for b in range(-6, 7)))),
])

T29 = topic(29, "Bir noma'lumli chiziqli tengsizliklar", [
  H("Yechish tartibi"),
  P("Chiziqli tengsizlik tenglama kabi yechiladi: qavslar ochiladi, noma'lumli hadlar bir tomonga, sonlar ikkinchi tomonga o'tkaziladi, keyin koeffitsiyentga bo'linadi."),
  W("Ikkala tomonni **manfiy** songa bo'lganda yoki ko'paytirganda belgi teskarisiga almashadi. Bu mavzudagi eng ko'p xato shu."),
  P(r"$-3x>12$ tengsizlikda $-3$ ga bo'lamiz va belgini almashtiramiz: $x<-4$."),
  H("Javobni oraliq bilan yozish"),
  TB(["Tengsizlik", "Oraliq"], [
    [r"$x>2$", r"$(2;+\infty)$"], [r"$x\ge 2$", r"$[2;+\infty)$"],
    [r"$x<2$", r"$(-\infty;2)$"], [r"$x\le 2$", r"$(-\infty;2]$"],
  ]),
  P(r"Qat'iy belgi ($<$, $>$) — dumaloq qavs, noqat'iy ($\le$, $\ge$) — kvadrat qavs. Cheksizlik yonida doim dumaloq qavs turadi."),
  H("Noma'lum yo'qolib ketsa"),
  L([r"$0\cdot x>-5$ — to'g'ri tengsizlik, yechim **istalgan son**.", r"$0\cdot x>5$ — noto'g'ri, **yechimi yo'q**."]),
  P(r"Kasr bo'lsa, ikkala tomonni umumiy maxrajga ko'paytiramiz. Maxraj musbat son bo'lgani uchun belgi o'zgarmaydi."),
], [
  EX(r"Tengsizlikni yeching: $5x-3>2x+9$", [r"$5x-2x>9+3$.", r"$3x>12$, demak $x>4$."], r"$(4;+\infty)$", sol=["$x>4$"]),
  EX(r"Tengsizlikni yeching: $4-3x\ge 10$", [r"$-3x\ge 6$.", r"$-3$ ga bo'lamiz, belgi almashadi: $x\le -2$."], r"$(-\infty;-2]$", sol=[r"$x\le -2$"]),
  EX(r"Tengsizlikni yeching: $\frac{x-1}{2}-\frac{x}{3}<1$", [r"$6$ ga ko'paytiramiz: $3(x-1)-2x<6$.", r"$x-3<6$, demak $x<9$."], r"$(-\infty;9)$", sol=["$x<9$"]),
  EX(r"$2(x+3)\ge 7x-14$ tengsizlikning nechta natural yechimi bor?", [r"$2x+6\ge 7x-14$.", r"$-5x\ge -20$, demak $x\le 4$.", r"Natural yechimlar: $1$, $2$, $3$, $4$."], r"$4$ ta", sol=[r"$x\le 4$"]),
], [
  IQ(r"Tengsizlikni yeching: $3x-5<7$", r"$(-\infty;4)$", [r"$(4;+\infty)$", r"$(-\infty;4]$", r"$(-\infty;\frac{2}{3})$"], r"$3x<12$, $x<4$.", "$3x-5<7$"),
  IQ(r"Tengsizlikni yeching: $-2x+1\le 9$", r"$[-4;+\infty)$", [r"$(-\infty;-4]$", r"$[4;+\infty)$", r"$(-\infty;4]$"], r"$-2x\le 8$, belgi almashadi: $x\ge -4$.", r"$-2x+1\le 9$"),
  IQ(r"Tengsizlikni yeching: $4(x-1)>6x+2$", r"$(-\infty;-3)$", [r"$(-3;+\infty)$", r"$(-\infty;3)$", r"$(3;+\infty)$"], r"$4x-4>6x+2$, $-2x>6$, $x<-3$.", "$4(x-1)>6x+2$"),
  IQ(r"Tengsizlikni yeching: $\frac{2x+1}{3}\ge x-1$", r"$(-\infty;4]$", [r"$[4;+\infty)$", r"$(-\infty;2]$", r"$[-4;+\infty)$"], r"$2x+1\ge 3x-3$, $-x\ge -4$, $x\le 4$.", r"$\frac{2x+1}{3}\ge x-1$"),
  Q(r"$5x-7<2x+8$ tengsizlikning eng katta butun yechimini toping.", r"$4$", [r"$3$", r"$5$", r"$6$"], r"$3x<15$, $x<5$. Eng katta butun son — $4$.", lambda: F(max(x for x in range(-50, 50) if 5*x-7 < 2*x+8)), sol=["$x<5$"]),
  Q(r"$7-2x\ge 1$ tengsizlikning nechta natural yechimi bor?", r"$3$", [r"$2$", r"$4$", r"Cheksiz ko'p"], r"$-2x\ge -6$, $x\le 3$: $1$, $2$, $3$.", lambda: F(sum(7-2*x >= 1 for x in range(1, 100))), sol=[r"$x\le 3$"]),
  IQ(r"Tengsizlikni yeching: $3(x+2)-2x>x+1$", "Istalgan son", ["Yechimi yo'q", r"$(5;+\infty)$", r"$(-5;+\infty)$"], r"$x+6>x+1$, ya'ni $6>1$ — doim to'g'ri.", "$3(x+2)-2x>x+1$"),
  IQ(r"Tengsizlikni yeching: $2(x-3)\ge 2x+1$", "Yechimi yo'q", ["Istalgan son", r"$[-7;+\infty)$", r"$(-\infty;7]$"], r"$2x-6\ge 2x+1$ da $x$ yo'qoladi, $-6$ esa $1$ dan katta emas.", r"$2(x-3)\ge 2x+1$"),
  IQ(r"$x$ ning qanday qiymatlarida $6-4x$ ifoda musbat?", r"$(-\infty;1{,}5)$", [r"$(1{,}5;+\infty)$", r"$(-\infty;-1{,}5)$", r"$(-\infty;1{,}5]$"], r"$6-4x>0$, $-4x>-6$, $x<1{,}5$.", "$6-4x>0$"),
  Q(r"Taksi chaqirish $6\,000$ so'm, har kilometr $2\,000$ so'm turadi. $25\,000$ so'mga ko'pi bilan necha butun kilometr yurish mumkin?", r"$9$", [r"$8$", r"$10$", r"$12$"], r"$6\,000+2\,000x\le 25\,000$, $2\,000x\le 19\,000$, $x\le 9{,}5$. Eng katta butun son $9$.", lambda: F(max(x for x in range(100) if 6000+2000*x <= 25000)), sol=[r"$x\le 9{,}5$"]),
])

T30 = topic(30, "Bir noma'lumli tengsizliklar sistemasi", [
  H("Sistemaning yechimi"),
  P("Sistemaning yechimi — **hamma** tengsizliklarni birdaniga qanoatlantiradigan sonlar. Har tengsizlikni alohida yechib, yechimlarining **umumiy qismini** (kesishmasini) olamiz."),
  H("To'rtta holat"),
  TB(["Sistema", "Yechim"], [
    [r"$x>2$, $x>5$", r"$(5;+\infty)$ — kattasidan katta"],
    [r"$x<2$, $x<5$", r"$(-\infty;2)$ — kichigidan kichik"],
    [r"$x>2$, $x<5$", r"$(2;5)$ — orasida"],
    [r"$x<2$, $x>5$", "yechimi yo'q"],
  ]),
  P("Yechimlarni son o'qida chizib, chiziqlar ustma-ust tushgan joyni olsangiz, adashmaysiz."),
  H("Qo'sh tengsizlik"),
  P(r"$-1<2x+3\le 7$ — aslida ikkita tengsizlik. Uni bo'lmasdan yechish ham mumkin: **uchala qismdan** $3$ ni ayiramiz, $2$ ga bo'lamiz."),
  W(r"Qo'sh tengsizlikni manfiy songa bo'lsangiz, **ikkala** belgi almashadi: $-6<-2x<4$ dan $-2<x<3$ chiqadi."),
  H("Butun yechimlar soni"),
  P(r"Chegaralarning kirish-kirmasligiga e'tibor bering: $[-2;3)$ oraliqdagi butun sonlar $-2$, $-1$, $0$, $1$, $2$ — jami $5$ ta."),
], [
  EX(r"Sistemani yeching: $2x-1>3$, $x-7<0$", [r"Birinchisi: $2x>4$, $x>2$.", r"Ikkinchisi: $x<7$.", r"Umumiy qism: $2<x<7$."], r"$(2;7)$", sol=["$2<x<7$", "$x>2$", "$x<7$"], sys=True),
  EX(r"Sistemani yeching: $3x+2\ge 5$, $4-x<1$", [r"Birinchisi: $3x\ge 3$, $x\ge 1$.", r"Ikkinchisi: $-x<-3$, $x>3$.", r"Ikkalasi ham bajarilishi uchun $x>3$."], r"$(3;+\infty)$", sol=["$x>3$", r"$x\ge 1$"], sys=True),
  EX(r"Tengsizlikni yeching: $-1<2x+3\le 7$", [r"$3$ ni ayiramiz: $-4<2x\le 4$.", r"$2$ ga bo'lamiz: $-2<x\le 2$."], r"$(-2;2]$", sol=[r"$-2<x\le 2$"], sys=True),
  EX(r"$5-x>1$, $2x+3\ge -3$ sistemaning nechta butun yechimi bor?", [r"Birinchisi: $-x>-4$, $x<4$.", r"Ikkinchisi: $2x\ge -6$, $x\ge -3$.", r"$-3\le x<4$: $-3$, $-2$, $-1$, $0$, $1$, $2$, $3$."], r"$7$ ta", sol=[r"$-3\le x<4$", "$x<4$", r"$x\ge -3$"], sys=True),
], [
  IQ(r"Sistemani yeching: $x+3>5$, $2x<14$", r"$(2;7)$", [r"$(-\infty;2)$", r"$(7;+\infty)$", r"$[2;7]$"], r"$x>2$ va $x<7$.", ["$x+3>5$", "$2x<14$"]),
  IQ(r"Sistemani yeching: $3x-1\ge 8$, $x-5>0$", r"$(5;+\infty)$", [r"$[3;5)$", r"$[3;+\infty)$", r"$[5;+\infty)$"], r"$x\ge 3$ va $x>5$. Umumiy qism: $x>5$.", [r"$3x-1\ge 8$", "$x-5>0$"]),
  IQ(r"Sistemani yeching: $2x+1<3$, $x-4>0$", "Yechimi yo'q", [r"$(1;4)$", r"$(4;+\infty)$", r"$(-\infty;1)$"], r"$x<1$ va $x>4$ — umumiy qism yo'q.", ["$2x+1<3$", "$x-4>0$"]),
  IQ(r"Tengsizlikni yeching: $-3\le 2x-1<5$", r"$[-1;3)$", [r"$(-1;3]$", r"$[-2;2)$", r"$[1;3)$"], r"$1$ ni qo'shamiz: $-2\le 2x<6$. $2$ ga bo'lamiz: $-1\le x<3$.", r"$-3\le 2x-1<5$"),
  IQ(r"Tengsizlikni yeching: $-4<1-x<3$", r"$(-2;5)$", [r"$(-5;2)$", r"$(-5;-2)$", r"$(2;5)$"], r"$1$ ni ayiramiz: $-5<-x<2$. $-1$ ga ko'paytiramiz: $-2<x<5$.", "$-4<1-x<3$"),
  Q(r"$2x-3\le 5$, $x+4>1$ sistemaning nechta butun yechimi bor?", r"$7$", [r"$5$", r"$6$", r"$8$"], r"$x\le 4$ va $x>-3$: $-2$ dan $4$ gacha $7$ ta son.", lambda: F(sum(2*x-3 <= 5 and x+4 > 1 for x in range(-50, 50))), sol=[r"$x\le 4$", "$x>-3$"]),
  Q(r"$4x-1<11$, $5-2x<9$ sistemaning butun yechimlari yig'indisini toping.", r"$2$", [r"$0$", r"$3$", r"$5$"], r"$x<3$ va $x>-2$: $-1+0+1+2=2$.", lambda: F(sum(x for x in range(-50, 50) if 4*x-1 < 11 and 5-2*x < 9)), sol=["$x<3$", "$x>-2$"]),
  IQ(r"Sistemani yeching: $\frac{x}{2}>1$, $\frac{x-1}{3}\le 2$", r"$(2;7]$", [r"$[2;7)$", r"$(2;5]$", r"$(-\infty;7]$"], r"$x>2$; $x-1\le 6$, $x\le 7$.", [r"$\frac{x}{2}>1$", r"$\frac{x-1}{3}\le 2$"], sol=[]),
  IQ(r"$x$ ning qanday qiymatlarida $x-2$ va $8-2x$ ifodalarning ikkalasi ham musbat?", r"$(2;4)$", [r"$(-4;2)$", r"$(-\infty;2)$", r"$(4;+\infty)$"], r"$x-2>0$ dan $x>2$; $8-2x>0$ dan $x<4$.", ["$x-2>0$", "$8-2x>0$"]),
  Q(r"$a$ ning qanday eng kichik butun qiymatida $x>3$, $x<a$ sistemaning kamida bitta butun yechimi bo'ladi?", r"$5$", [r"$3$", r"$4$", r"$6$"], r"$3$ dan katta eng kichik butun son $4$. U $a$ dan kichik bo'lishi kerak, demak eng kichik butun $a$ — $5$.", lambda: F(min(a for a in range(-20, 20) if any(3 < x < a for x in range(-50, 50))))),
])

TOPICS = [T26, T27, T28, T29, T30]
