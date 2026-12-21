# 4-bo'lim, 53–57-mavzular: progressiyalar. Yozuv qoidalari — b1.py va mathlib.py boshida.
from mathlib import *

def _idx(c, k): return f'{c}_{k}' if k < 10 else f'{c}_{{{k}}}'
def _env(c, terms, n, **kw):
    env, s = dict(kw), F(0)
    for k, t in enumerate(terms, 1):
        s += t; env[_idx(c, k)] = t; env[_idx('S', k)] = s
        if k == n: env.update({'n': F(n), c + '_n': t, 'S_n': s})
    return env
def AP(a1, d, n=None):
    """Arifmetik progressiyaning hamma belgilari: a_1, a_{10}, S_5, d, n..."""
    return _env('a', [F(a1) + F(d) * k for k in range(60)], n, d=F(d))
def GP(b1, q, n=None):
    e = _env('b', [F(b1) * F(q) ** k for k in range(20)], n, q=F(q))
    return {**e, 'S': F(b1) / (1 - F(q))} if abs(F(q)) < 1 else e
def inf(b1, q):
    """Cheksiz kamayuvchi progressiya yig'indisi; formula 200 ta had yig'indisi bilan solishtiriladi."""
    b1, q = F(b1), F(q); s = b1 / (1 - q)
    assert abs(sum(float(b1) * float(q) ** k for k in range(2000)) - float(s)) < 1e-9
    return s

T53 = topic(53, "Arifmetik progressiya", [
  H("Ta'rif"),
  P(r"Har bir hadi oldingisiga **bir xil** son qo'shishdan hosil bo'ladigan ketma-ketlik — **arifmetik progressiya**. Qo'shiladigan son $d$ — progressiya **ayirmasi**: $d==a_{n+1}-a_n$."),
  P(r"$3$, $7$, $11$, $15$ ... da $d==4$. $d>0$ bo'lsa progressiya o'sadi, $d<0$ bo'lsa kamayadi."),
  H("n-had formulasi"),
  FM(r"a_n==a_1+(n-1)d"),
  P(r"Ixtiyoriy ikki had ma'lum bo'lsa, ayirma darhol topiladi:"),
  FM(r"d==\frac{a_m-a_n}{m-n}"),
  H("Xossalari"),
  L([r"Har bir had qo'shni hadlarning **o'rta arifmetigi**: $a_n==\frac{a_{n-1}+a_{n+1}}{2}$.",
     r"Nomerlari yig'indisi teng bo'lgan juftliklar teng: $a_2+a_9==a_4+a_7$.",
     r"$x$, $y$, $z$ sonlar arifmetik progressiya tashkil etadi, agar $2y==x+z$ bo'lsa."]),
  W(r"$a_{10}$ ni topishda $d$ ni $10$ ga emas, $9$ ga ko'paytiramiz: birinchi haddan o'ninchigacha $9$ ta qadam bor."),
], [
  EX(r"$5$, $9$, $13$ ... progressiyaning $10$-hadini toping.", [r"$a_1==5$, $d==4$.", r"$a_{10}==5+9\cdot 4$, demak $a_{10}==41$."], r"$41$", AP(5, 4)),
  EX(r"$a_3==7$, $a_8==22$ bo'lsa, $a_1$ va $d$ ni toping.", [r"$d==\frac{22-7}{8-3}$, $d==3$.", r"$a_1==a_3-2d$, demak $a_1==1$."], r"$a_1==1$, $d==3$", AP(1, 3)),
  EX(r"$99$ soni $3$, $7$, $11$ ... progressiyaning nechanchi hadi?", [r"$3+4(n-1)==99$.", r"$4(n-1)==96$, $n-1==24$, $n==25$."], r"$25$-hadi", AP(3, 4, 25)),
  EX(r"$x$ ning qanday qiymatida $x+1$, $2x+3$, $4x+1$ sonlar arifmetik progressiya tashkil etadi?", [r"$2(2x+3)==(x+1)+(4x+1)$.", r"$4x+6==5x+2$, $x==4$.", r"Tekshiruv: $5$, $11$, $17$ — ayirma $6$."], r"$4$", {'x': 4}),
], [
  Q(r"$a_1==7$, $d==-3$ bo'lsa, $a_6$ ni toping.", r"$-8$", [r"$-11$", r"$-5$", r"$22$"], r"$a_6==7+5\cdot(-3)$, ya'ni $-8$.", lambda: AP(7, -3)['a_6'], AP(7, -3)),
  Q(r"$2$, $9$, $16$ ... arifmetik progressiyaning $12$-hadini toping.", r"$79$", [r"$72$", r"$77$", r"$86$"], r"$d==7$, $a_{12}==2+11\cdot 7$, ya'ni $79$.", lambda: AP(2, 7)['a_{12}'], AP(2, 7)),
  Q(r"$a_4==11$, $a_{10}==29$ bo'lsa, $d$ ni toping.", r"$3$", [r"$1{,}8$", r"$2$", r"$6$"], r"$d==\frac{29-11}{10-4}$, $\frac{18}{6}=3$.", lambda: only(F(d) for d in range(-20, 20) if 11+6*d == 29), AP(2, 3)),
  Q(r"$a_1==40$, $d==-3$. Progressiyaning birinchi manfiy hadi nechanchi?", r"$15$", [r"$13$", r"$14$", r"$16$"], r"$a_{14}==40-13\cdot 3$, ya'ni $1$; keyingi had $-2$ — manfiy. Demak $15$-hadi.", lambda: F(min(k for k in range(1, 60) if 40-3*(k-1) < 0)), AP(40, -3)),
  Q(r"Arifmetik progressiyada $a_5+a_9==30$ bo'lsa, $a_7$ ni toping.", r"$15$", [r"$10$", r"$14$", r"$30$"], r"$a_7$ — $a_5$ va $a_9$ ning o'rtasi: $30:2=15$.", lambda: only({AP(F(30-12*d, 2), d)['a_7'] for d in range(-5, 6)}), AP(3, 2)),
  Q(r"$103$ soni $4$, $7$, $10$ ... progressiyaning nechanchi hadi?", r"$34$", [r"$33$", r"$35$", r"$99$"], r"$4+3(n-1)==103$, $n-1==33$, $n==34$.", lambda: F(list(range(4, 500, 3)).index(103)+1), AP(4, 3, 34)),
  Q(r"$5$ va $20$ sonlari orasiga $4$ ta son shunday qo'yildiki, hammasi arifmetik progressiya tashkil etdi. Uning ayirmasini toping.", r"$3$", [r"$2{,}5$", r"$3{,}75$", r"$4$"], r"Jami $6$ ta had, $5$ ta qadam: $(20-5):5=3$.", lambda: F(20-5, 6-1)),
  Q(r"$x-2$, $8$, $2x$ sonlar arifmetik progressiya tashkil etsa, $x$ ni toping.", r"$6$", [r"$4$", r"$5$", r"$10$"], r"$2\cdot 8==(x-2)+2x$, $3x==18$, $x==6$.", lambda: solve(r"2\cdot 8==(x-2)+2x"), {'x': 6}),
  Q(r"$7$ ga bo'linadigan nechta ikki xonali son bor?", r"$13$", [r"$12$", r"$14$", r"$15$"], r"$14$, $21$, ..., $98$: $14+7(n-1)==98$, $n==13$.", lambda: F(sum(k % 7 == 0 for k in range(10, 100))), {'n': 13}),
  Q(r"$a_2+a_5==17$, $a_3+a_7==26$ bo'lsa, $a_1$ ni toping.", r"$1$", [r"$2$", r"$3$", r"$4$"], r"$2a_1+5d==17$ va $2a_1+8d==26$. Ayirsak: $3d==9$, $d==3$, demak $a_1==1$.", lambda: sys2("2x+5y==17", "2x+8y==26")[0], AP(1, 3)),
])

T54 = topic(54, "Arifmetik progressiya yig'indisi", [
  H("Yig'indi formulasi"),
  P("Birinchi va oxirgi, ikkinchi va oxiridan ikkinchi hadlar yig'indisi teng. Shuning uchun hamma hadlar yig'indisi — shu juftlik yarmining hadlar soniga ko'paytmasi:"),
  FM(r"S_n==\frac{a_1+a_n}{2}\cdot n"),
  P(r"$a_n$ o'rniga formulasini qo'ysak:"),
  FM(r"S_n==\frac{2a_1+d(n-1)}{2}\cdot n"),
  H("Yig'indidan hadni topish"),
  FM(r"a_n==S_n-S_{n-1}, \qquad a_1==S_1"),
  P(r"$S_n$ — $n$ ga nisbatan **kvadrat** ifoda. $S_n==An^2+Bn$ bo'lsa, $d==2A$."),
  H("Foydali yig'indilar"),
  FM(r"1+2+3+\dots+n=\frac{n(n+1)}{2}"),
  FM(r"1+3+5+\dots+(2n-1)=n^2"),
  W(r"Hadlar sonini to'g'ri sanang: $12$ dan $99$ gacha $3$ ga karralilar $(99-12):3+1=30$ ta. $1$ ni qo'shish esdan chiqmasin."),
], [
  EX(r"$a_1==3$, $d==2$ bo'lsa, $S_{20}$ ni toping.", [r"$a_{20}==3+19\cdot 2$, ya'ni $41$.", r"$S_{20}==\frac{3+41}{2}\cdot 20$, ya'ni $440$."], r"$440$", AP(3, 2)),
  EX(r"$1$ dan $99$ gacha bo'lgan toq sonlar yig'indisini toping.", [r"Hadlar soni: $(99-1):2+1=50$.", r"$\frac{1+99}{2}\cdot 50=2500$."], r"$2500$"),
  EX(r"$S_n==n^2+3n$ bo'lsa, $a_5$ ni toping.", [r"$S_5==5^2+3\cdot 5$, ya'ni $40$.", r"$S_4==4^2+3\cdot 4$, ya'ni $28$.", r"$a_5==40-28$, ya'ni $12$."], r"$12$", [AP(4, 2, 5)]),
  EX(r"$a_6+a_{15}==30$ bo'lsa, $S_{20}$ ni toping.", [r"$6+15=1+20$, demak $a_1+a_{20}==30$.", r"$S_{20}==\frac{30}{2}\cdot 20$, ya'ni $300$."], r"$300$", AP(F(11, 2), 1)),
], [
  Q(r"$a_1==2$, $a_{15}==30$ bo'lsa, $S_{15}$ ni toping.", r"$240$", [r"$225$", r"$256$", r"$480$"], r"$\frac{2+30}{2}\cdot 15=240$.", lambda: AP(2, 2)['S_{15}'], AP(2, 2)),
  Q(r"$a_1==-4$, $d==3$ bo'lsa, $S_{10}$ ni toping.", r"$95$", [r"$85$", r"$110$", r"$190$"], r"$a_{10}==-4+9\cdot 3$, ya'ni $23$; $\frac{-4+23}{2}\cdot 10=95$.", lambda: AP(-4, 3)['S_{10}'], AP(-4, 3)),
  Q(r"$3$ ga bo'linadigan hamma ikki xonali sonlar yig'indisini toping.", r"$1665$", [r"$1566$", r"$1683$", r"$3330$"], r"$12$, $15$, ..., $99$ — $30$ ta: $\frac{12+99}{2}\cdot 30=1665$.", lambda: F(sum(k for k in range(10, 100) if k % 3 == 0))),
  Q(r"$S_n==2n^2-n$ bo'lsa, progressiya ayirmasini toping.", r"$4$", [r"$1$", r"$2$", r"$5$"], r"$S_1==1$, demak $a_1==1$. $S_2==6$, demak $a_2==5$. $d==4$.", lambda: (lambda S: (S(2)-S(1))-S(1))(lambda n: F(2*n*n-n)), AP(1, 4, 7)),
  Q(r"$a_1==5$, $d==2$, $S_n==140$ bo'lsa, $n$ ni toping.", r"$10$", [r"$9$", r"$12$", r"$14$"], r"$\frac{2\cdot 5+2(n-1)}{2}\cdot n==140$, $n^2+4n-140==0$, $n==10$.", lambda: F(only(k for k in range(1, 60) if AP(5, 2)[_idx('S', k)] == 140)), AP(5, 2, 10)),
  Q(r"$a_3+a_{18}==44$ bo'lsa, $S_{20}$ ni toping.", r"$440$", [r"$220$", r"$462$", r"$880$"], r"$3+18=1+20$, demak $a_1+a_{20}==44$ va $\frac{44}{2}\cdot 20=440$.", lambda: only({AP(F(44-19*d, 2), d)['S_{20}'] for d in range(-4, 5)}), AP(F(25, 2), 1)),
  Q(r"$S_4==26$, $S_8==100$ bo'lsa, $a_1$ ni toping.", r"$2$", [r"$1$", r"$3$", r"$5$"], r"$4a_1+6d==26$ va $8a_1+28d==100$. Birinchisini $2$ ga ko'paytirib ayiramiz: $16d==48$, $d==3$, $a_1==2$.", lambda: sys2("4x+6y==26", "8x+28y==100")[0], AP(2, 3)),
  Q(r"Zalda $20$ qator bor. Birinchi qatorda $18$ o'rin, har keyingisida $2$ ta ko'p. Zalda jami nechta o'rin bor?", r"$740$", [r"$720$", r"$760$", r"$1120$"], r"Oxirgi qatorda $18+19\cdot 2=56$ o'rin; $\frac{18+56}{2}\cdot 20=740$.", lambda: AP(18, 2)['S_{20}']),
  Q(r"$S_n==3n^2$ bo'lsa, $a_{10}$ ni toping.", r"$57$", [r"$30$", r"$54$", r"$300$"], r"$a_{10}==S_{10}-S_9$, $300-243=57$.", lambda: F(3*100-3*81), AP(3, 6, 4)),
  Q(r"Tenglamani yeching: $(x+2)+(x+5)+(x+8)+\dots+(x+29)==175$", r"$2$", [r"$1$", r"$3$", r"$5$"], r"Qavslar soni $(29-2):3+1=10$. Sonlar yig'indisi $\frac{2+29}{2}\cdot 10=155$, demak $10x+155==175$, $x==2$.", lambda: F(only(x for x in range(-50, 50) if sum(x+k for k in range(2, 30, 3)) == 175)), {'x': 2}),
])

T55 = topic(55, "Geometrik progressiya", [
  H("Ta'rif"),
  P(r"Har bir hadi oldingisini **bir xil** songa ko'paytirishdan hosil bo'ladigan ketma-ketlik — **geometrik progressiya**. $q$ — uning **maxraji**: $q==\frac{b_{n+1}}{b_n}$. $b_1\ne 0$, $q\ne 0$."),
  P(r"$3$, $6$, $12$, $24$ ... da $q==2$; $27$, $-9$, $3$ ... da $q==-\frac{1}{3}$."),
  H("n-had formulasi"),
  FM(r"b_n==b_1\cdot q^{n-1}, \qquad \frac{b_m}{b_n}==q^{m-n}"),
  H("Xossalari"),
  L([r"Had kvadrati qo'shnilari ko'paytmasiga teng: $b_n^2==b_{n-1}\cdot b_{n+1}$.",
     r"Nomerlari yig'indisi teng juftliklar ko'paytmasi teng: $b_2\cdot b_7==b_4\cdot b_5$.",
     r"Hadlari musbat bo'lsa, har bir had qo'shnilarining **o'rta geometrigi**: $b_n==\sqrt{b_{n-1}\cdot b_{n+1}}$."]),
  TB(["", "Arifmetik", "Geometrik"], [
    ["Qoida", r"$+d$", r"$\cdot q$"],
    ["n-had", r"$a_1+(n-1)d$", r"$b_1q^{n-1}$"],
    [r"$x$, $y$, $z$ uchun shart", r"$2y==x+z$", r"$y^2==xz$"],
  ]),
  W(r"$q^2==4$ dan $q==2$ yoki $q==-2$. Shartda «hadlari musbat» deyilgan bo'lsagina manfiysi tashlanadi."),
], [
  EX(r"$3$, $6$, $12$ ... progressiyaning $7$-hadini toping.", [r"$b_1==3$, $q==2$.", r"$b_7==3\cdot 2^6$, ya'ni $192$."], r"$192$", GP(3, 2)),
  EX(r"$b_2==6$, $b_5==48$ bo'lsa, $b_1$ va $q$ ni toping.", [r"$q^3==\frac{48}{6}$, $q^3==8$, $q==2$.", r"$b_1==6:2$, ya'ni $3$."], r"$b_1==3$, $q==2$", GP(3, 2)),
  EX(r"$4$ va $9$ orasiga shunday musbat son qo'yingki, uchalasi geometrik progressiya tashkil etsin.", [r"$x^2==4\cdot 9$.", r"$x==\sqrt{36}$, ya'ni $6$."], r"$6$", {'x': 6}),
  EX(r"$x-1$, $x+2$, $3x$ — hadlari musbat geometrik progressiya. $x$ ni toping.", [r"$(x+2)^2==3x(x-1)$.", r"$2x^2-7x-4==0$, $x==4$ yoki $x==-0{,}5$.", r"$x==4$ da $3$, $6$, $12$ — musbat. Ikkinchi ildizda hadlar musbat emas."], r"$4$", [{'x': 4}, {'x': F(-1, 2)}]),
], [
  Q(r"$b_1==5$, $q==2$ bo'lsa, $b_5$ ni toping.", r"$80$", [r"$40$", r"$50$", r"$160$"], r"$b_5==5\cdot 2^4$, ya'ni $80$.", lambda: GP(5, 2)['b_5'], GP(5, 2)),
  Q(r"$81$, $27$, $9$ ... geometrik progressiyaning $6$-hadini toping.", r"$\frac{1}{3}$", [r"$\frac{1}{9}$", r"$1$", r"$3$"], r"$q==\frac{1}{3}$, $81\cdot\left(\frac{1}{3}\right)^5=\frac{1}{3}$.", lambda: GP(81, F(1, 3))['b_6'], GP(81, F(1, 3))),
  Q(r"$b_3==12$, $b_6==96$ bo'lsa, $q$ ni toping.", r"$2$", [r"$3$", r"$4$", r"$8$"], r"$q^3==\frac{96}{12}$, $q^3==8$, $q==2$.", lambda: only(F(q) for q in range(-20, 21) if 12*q**3 == 96), GP(3, 2)),
  Q(r"$b_1==2$, $q==-3$ bo'lsa, $b_4$ ni toping.", r"$-54$", [r"$-162$", r"$-18$", r"$54$"], r"$b_4==2\cdot(-3)^3$, ya'ni $-54$.", lambda: GP(2, -3)['b_4'], GP(2, -3)),
  Q(r"Hadlari musbat geometrik progressiyada $b_2\cdot b_6==36$. $b_4$ ni toping.", r"$6$", [r"$9$", r"$12$", r"$18$"], r"$2+6=4+4$, demak $b_4^2==36$, $b_4==6$.", lambda: only({root2(GP(F(6)/q**3, q)['b_2']*GP(F(6)/q**3, q)['b_6']) for q in (F(1, 2), F(2), F(3))}), GP(F(3, 4), 2)),
  Q(r"$486$ soni $2$, $6$, $18$ ... progressiyaning nechanchi hadi?", r"$6$", [r"$5$", r"$7$", r"$8$"], r"$2\cdot 3^{n-1}==486$, $3^{n-1}==243$, $n-1==5$, $n==6$.", lambda: F(only(n for n in range(1, 20) if 2*3**(n-1) == 486)), GP(2, 3, 6)),
  Q(r"$3$ va $48$ orasiga $3$ ta musbat son qo'yib, geometrik progressiya hosil qilindi. Uning maxrajini toping.", r"$2$", [r"$3$", r"$4$", r"$16$"], r"Jami $5$ ta had: $3q^4==48$, $q^4==16$, $q==2$.", lambda: only(F(q) for q in range(1, 20) if 3*q**4 == 48), {'q': 2}),
  Q(r"Bakteriya har $20$ daqiqada ikkiga bo'linadi. $1$ ta bakteriyadan $3$ soatda nechta hosil bo'ladi?", r"$512$", [r"$18$", r"$256$", r"$1024$"], r"$3$ soatda $180:20=9$ marta bo'linadi: $2^9=512$.", lambda: F(2**(180//20))),
  Q(r"Hadlari musbat geometrik progressiyada $b_2-b_1==4$, $b_4-b_1==52$. $q$ ni toping.", r"$3$", [r"$2$", r"$4$", r"$13$"], r"$\frac{b_1(q^3-1)}{b_1(q-1)}==13$, ya'ni $q^2+q+1==13$. $q^2+q-12==0$, musbat ildizi $q==3$.", lambda: only(F(q) for q in range(2, 50) if F(4, q-1)*(q**3-1) == 52), GP(2, 3)),
  Q(r"Geometrik progressiyaning dastlabki $5$ ta hadi ko'paytmasi $243$. Uchinchi hadini toping.", r"$3$", [r"$9$", r"$27$", r"$48{,}6$"], r"$b_1b_5==b_3^2$ va $b_2b_4==b_3^2$, demak ko'paytma $b_3^5==243$, $b_3==3$.", lambda: only(F(b) for b in range(1, 100) if b**5 == 243), GP(F(3, 4), 2)),
])

T56 = topic(56, "Geometrik progressiya yig'indisi", [
  H("Yig'indi formulasi"),
  P(r"$q\ne 1$ bo'lganda dastlabki $n$ ta had yig'indisi:"),
  FM(r"S_n==\frac{b_1(q^n-1)}{q-1}, \qquad S_n==\frac{b_nq-b_1}{q-1}"),
  P(r"$|q|<1$ bo'lsa, surat va maxrajning ishorasini almashtirgan qulay: $S_n==\frac{b_1(1-q^n)}{1-q}$. $q==1$ bo'lsa, $S_n==nb_1$."),
  H("Formula qayerdan chiqadi"),
  P(r"$S_n$ ni $q$ ga ko'paytirib, o'zini ayirsak, o'rtadagi hadlar qisqaradi va $qS_n-S_n==b_1q^n-b_1$ qoladi."),
  H("Yig'indidan hadni topish"),
  P(r"Arifmetik progressiyadagidek: $b_n==S_n-S_{n-1}$, $b_1==S_1$."),
  H("Foydali nisbat"),
  FM(r"\frac{S_{2n}}{S_n}==q^n+1"),
  W(r"Formulada $q$ ning darajasi **$n$**, $n-1$ emas. $n-1$ — had formulasida."),
  P("Hadlar sanog'i berilmasa, avval oxirgi haddan nechta had borligini toping yoki oxirgi had qatnashgan ikkinchi formulani qo'llang."),
], [
  EX(r"$b_1==3$, $q==2$ bo'lsa, $S_6$ ni toping.", [r"$S_6==\frac{3(2^6-1)}{2-1}$.", r"$3\cdot 63=189$."], r"$189$", GP(3, 2)),
  EX(r"Hisoblang: $1+2+2^2+\dots+2^9$", [r"$10$ ta had, $b_1==1$, $q==2$.", r"$2^{10}-1=1023$."], r"$1023$", GP(1, 2)),
  EX(r"Hadlari musbat geometrik progressiyada $b_1==5$, $S_3==65$. $q$ ni toping.", [r"$5(1+q+q^2)==65$, $q^2+q-12==0$.", r"$q==3$ yoki $q==-4$. Hadlar musbat, demak $q==3$."], r"$3$", [GP(5, 3), GP(5, -4)]),
  EX(r"$b_1==2$, $q==3$, $S_n==242$ bo'lsa, $n$ ni toping.", [r"$\frac{2(3^n-1)}{3-1}==242$, ya'ni $3^n-1==242$.", r"$3^n==243$, $n==5$."], r"$5$", GP(2, 3, 5)),
], [
  Q(r"$b_1==4$, $q==3$ bo'lsa, $S_4$ ni toping.", r"$160$", [r"$108$", r"$156$", r"$320$"], r"$\frac{4(3^4-1)}{3-1}=160$.", lambda: GP(4, 3)['S_4'], GP(4, 3)),
  Q(r"$b_1==1$, $q==-2$ bo'lsa, $S_6$ ni toping.", r"$-21$", [r"$-63$", r"$21$", r"$63$"], r"$\frac{(-2)^6-1}{-2-1}=\frac{63}{-3}=-21$.", lambda: GP(1, -2)['S_6'], GP(1, -2)),
  Q(r"$b_1==64$, $q==\frac{1}{2}$ bo'lsa, $S_6$ ni toping.", r"$126$", [r"$124$", r"$127$", r"$128$"], r"$64+32+16+8+4+2=126$.", lambda: GP(64, F(1, 2))['S_6'], GP(64, F(1, 2))),
  Q(r"$S_n==3^n-1$ bo'lsa, $b_3$ ni toping.", r"$18$", [r"$8$", r"$9$", r"$26$"], r"$b_3==S_3-S_2$, $26-8=18$.", lambda: F((3**3-1)-(3**2-1)), GP(2, 3, 4)),
  Q(r"$b_1==3$, $b_n==96$, $q==2$ bo'lsa, $S_n$ ni toping.", r"$189$", [r"$99$", r"$186$", r"$192$"], r"$\frac{96\cdot 2-3}{2-1}=189$.", lambda: only(GP(3, 2, n)['S_n'] for n in range(1, 20) if GP(3, 2, n)['b_n'] == 96), GP(3, 2, 6)),
  Q(r"$1$, $2$, $4$ ... progressiyaning nechta hadi yig'indisi $511$ ga teng?", r"$9$", [r"$8$", r"$10$", r"$11$"], r"$2^n-1==511$, $2^n==512$, $n==9$.", lambda: F(only(n for n in range(1, 20) if sum(2**k for k in range(n)) == 511)), GP(1, 2, 9)),
  Q(r"Hadlari musbat geometrik progressiyada $b_1+b_2==12$, $b_3+b_4==108$. $b_1$ ni toping.", r"$3$", [r"$2$", r"$4$", r"$6$"], r"$b_3+b_4==q^2(b_1+b_2)$, $q^2==9$, $q==3$. $b_1+3b_1==12$, $b_1==3$.", lambda: only(F(12, 1+q) for q in range(1, 50) if q*q*12 == 108), GP(3, 3)),
  Q(r"Geometrik progressiyada $\frac{S_6}{S_3}==9$. $q$ ni toping.", r"$2$", [r"$3$", r"$8$", r"$\sqrt{3}$"], r"$\frac{q^6-1}{q^3-1}==q^3+1$, demak $q^3+1==9$, $q^3==8$, $q==2$.", lambda: only(F(q) for q in range(2, 30) if GP(1, q)['S_6'] == 9*GP(1, q)['S_3']), GP(1, 2)),
  Q(r"Bola birinchi kuni $1\,000$ so'm, har keyingi kuni oldingisidan ikki marta ko'p pul yig'di. $10$ kunda jami necha so'm yig'di?", r"$1\,023\,000$", [r"$512\,000$", r"$1\,000\,000$", r"$1\,024\,000$"], r"$1\,000\cdot(2^{10}-1)=1\,023\,000$.", lambda: GP(1000, 2)['S_{10}']),
  Q(r"Hisoblang: $2+6+18+\dots+1458$", r"$2186$", [r"$1484$", r"$2184$", r"$4372$"], r"$q==3$, oxirgi had $1458$: $\frac{1458\cdot 3-2}{3-1}=2186$.", lambda: F(sum(2*3**k for k in range(20) if 2*3**k <= 1458)), GP(2, 3)),
])

T57 = topic(57, "Cheksiz kamayuvchi geometrik progressiya", [
  H("Ta'rif"),
  P(r"$|q|<1$ bo'lgan geometrik progressiya — **cheksiz kamayuvchi**. Uning hadlari nolga yaqinlashadi, shuning uchun cheksiz ko'p hadining yig'indisi ham aniq son bo'ladi:"),
  FM(r"S==\frac{b_1}{1-q}"),
  P(r"Masalan, $1+\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\dots$ yig'indi $1:\left(1-\frac{1}{2}\right)=2$ ga teng."),
  W(r"Formula faqat $|q|<1$ da ishlaydi. $1+2+4+\dots$ uchun u $-1$ berardi — bu ma'nosiz."),
  H("Davriy kasrlar"),
  P(r"$0{,}(27)$ — bu $0{,}27+0{,}0027+\dots$, ya'ni $b_1==0{,}27$, $q==0{,}01$ bo'lgan progressiya: $\frac{0{,}27}{1-0{,}01}=\frac{27}{99}$."),
  H("Kvadratlar yig'indisi"),
  P(r"Hadlarning kvadratlari ham geometrik progressiya: birinchi hadi $b_1^2$, maxraji $q^2$. Yig'indisi $\frac{b_1^2}{1-q^2}$."),
  H("Cheksiz ifodalar"),
  P(r"$\sqrt{2\sqrt{2\sqrt{2\dots}}}$ da ko'rsatkichlar $\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\dots$ yig'indisi $1$ ga teng, demak ifoda $2^1=2$."),
], [
  EX(r"$12+4+\frac{4}{3}+\dots$ yig'indini toping.", [r"$b_1==12$, $q==\frac{1}{3}$.", r"$12:\left(1-\frac{1}{3}\right)=18$."], r"$18$", GP(12, F(1, 3))),
  EX(r"$0{,}(27)$ ni oddiy kasrga aylantiring.", [r"$b_1==0{,}27$, $q==0{,}01$.", r"$\frac{0{,}27}{0{,}99}=\frac{27}{99}=\frac{3}{11}$."], r"$\frac{3}{11}$", GP(F(27, 100), F(1, 100))),
  EX(r"$S==16$, $b_1==12$ bo'lsa, $q$ ni toping.", [r"$1-q==\frac{12}{16}$.", r"$q==1-\frac{3}{4}$, ya'ni $\frac{1}{4}$."], r"$\frac{1}{4}$", GP(12, F(1, 4))),
  EX(r"$|x|<1$ bo'lsa, tenglamani yeching: $x+x^2+x^3+\dots==4$", [r"$\frac{x}{1-x}==4$.", r"$x==4-4x$, $5x==4$, $x==0{,}8$ — shart bajariladi."], r"$0{,}8$", {'x': F(4, 5)}),
], [
  Q(r"$b_1==6$, $q==\frac{1}{3}$ bo'lsa, cheksiz yig'indini toping.", r"$9$", [r"$8$", r"$12$", r"$18$"], r"$6:\frac{2}{3}=9$.", lambda: inf(6, F(1, 3)), GP(6, F(1, 3))),
  Q(r"Yig'indini toping: $8-4+2-1+\dots$", r"$5\frac{1}{3}$", [r"$4$", r"$5$", r"$16$"], r"$q==-\frac{1}{2}$: $8:1\frac{1}{2}=5\frac{1}{3}$.", lambda: inf(8, F(-1, 2)), GP(8, F(-1, 2))),
  Q(r"$S==10$, $b_1==6$ bo'lsa, $q$ ni toping.", r"$0{,}4$", [r"$0{,}2$", r"$0{,}5$", r"$0{,}6$"], r"$1-q==\frac{6}{10}$, $q==0{,}4$.", lambda: only(F(k, 20) for k in range(-19, 20) if inf(6, F(k, 20)) == 10), GP(6, F(2, 5))),
  Q(r"$S==24$, $q==\frac{1}{4}$ bo'lsa, $b_1$ ni toping.", r"$18$", [r"$6$", r"$20$", r"$32$"], r"$b_1==S(1-q)$, $24\cdot\frac{3}{4}=18$.", lambda: only(F(b) for b in range(1, 100) if inf(b, F(1, 4)) == 24), GP(18, F(1, 4))),
  Q(r"$0{,}(45)$ ni oddiy kasrga aylantiring.", r"$\frac{5}{11}$", [r"$\frac{9}{20}$", r"$\frac{4}{9}$", r"$\frac{1}{2}$"], r"$0{,}(45)=\frac{45}{99}=\frac{5}{11}$.", lambda: inf(F(45, 100), F(1, 100))),
  Q(r"$b_2==3$, $q==\frac{1}{2}$ bo'lsa, cheksiz yig'indini toping.", r"$12$", [r"$6$", r"$9$", r"$15$"], r"$b_1==6$, $6:\frac{1}{2}=12$.", lambda: inf(3/F(1, 2), F(1, 2)), GP(6, F(1, 2))),
  Q(r"Tomoni $4$ sm kvadrat tomonlarining o'rtalari tutashtirilib, ichiga yangi kvadrat chizildi, unga ham shunday va hokazo cheksiz. Hamma kvadratlar yuzlari yig'indisini toping (sm$^2$).", r"$32$", [r"$16$", r"$24$", r"$64$"], r"Har keyingi kvadrat yuzi oldingisining yarmi: $16:\left(1-\frac{1}{2}\right)=32$.", lambda: inf(16, F(1, 2))),
  Q(r"Koptok $10$ m balandlikdan tashlandi va har safar oldingi balandlikning yarmigacha sakradi. U to'xtaguncha jami necha metr yo'l bosadi?", r"$30$", [r"$15$", r"$20$", r"$40$"], r"Tushish: $10:\frac{1}{2}=20$ m. Ko'tarilish: $5:\frac{1}{2}=10$ m. Jami $20+10=30$.", lambda: inf(10, F(1, 2))+inf(5, F(1, 2))),
  Q(r"Hisoblang: $\sqrt{3\sqrt{3\sqrt{3\dots}}}$", r"$3$", [r"$\sqrt{3}$", r"$9$", r"$3\sqrt{3}$"], r"Ko'rsatkichlar yig'indisi $\frac{1}{2}+\frac{1}{4}+\dots$ $1$ ga teng: $3^1=3$.", lambda: norm(3**float(inf(F(1, 2), F(1, 2))))),
  Q(r"Cheksiz kamayuvchi geometrik progressiya yig'indisi $9$, hadlari kvadratlarining yig'indisi $40{,}5$. $q$ ni toping.", r"$\frac{1}{3}$", [r"$\frac{1}{2}$", r"$\frac{2}{3}$", r"$\frac{1}{9}$"], r"$b_1==9(1-q)$ va $\frac{b_1^2}{1-q^2}==40{,}5$. Bo'lsak: $\frac{b_1}{1+q}==4{,}5$, demak $9(1-q)==4{,}5(1+q)$, $q==\frac{1}{3}$.", lambda: only(F(k, 18) for k in range(-17, 18) if (9*(1-F(k, 18)))**2/(1-F(k, 18)**2) == F(81, 2)), GP(6, F(1, 3))),
])

TOPICS = [T53, T54, T55, T56, T57]
