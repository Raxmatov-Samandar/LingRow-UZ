"""9-sinf «Jahon tarixi» (2019) — 14–16-mavzular (AQSH). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Janubdagi tiklanish (Rekonstruksiya) 1877-yilda tugagani qo'shildi.
- Chikago: 1886-yil 3-mayda politsiya o'q uzgan, 4-mayda Heymarket maydonida bomba portlagan; 4 kishi 1887-yilda osilgan.
- Hindularga qarshi so'nggi yirik qirg'in 1880-yilda emas, 1890-yilda (Vunded-Ni).
- Kolorado (Ladlou) qirg'ini 1914-yil aprelda.
- Kubaga 1901-yilgi Platt tuzatishi majburan qabul qildirilgan (shartnoma 1903). Gavayi 1898-yilda anneksiya qilingan.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XIX asr oxiri – XX asr boshlarida Amerika davlatlari"

TEXT = {
    14: [
        "## Yuksalish omillari",
        "Fuqarolar urushidan keyin qullik tugatilib, yagona ichki bozor paydo bo'ldi. Unumdor yer, foydali qazilmalar, kuchsiz qo'shnilar va kam harbiy xarajat AQSHga qo'l keldi. 1870–1914-yillarda 25 millionga yaqin ko'chmanchi keldi, temiryo'llar butun mamlakatni bog'ladi. Ishchi kuchi qimmat bo'lgani uchun yangi texnika tez joriy etildi.",
        "## Birinchi o'rin",
        "1860-yilda sanoati bo'yicha dunyoda to'rtinchi bo'lgan AQSH 1894-yilda birinchi o'ringa chiqdi. 1901-yilda Morgan 1 milliard dollardan ortiq kapitalga ega \"Po'lat korporatsiyasi\"ni tuzdi, Rokfellerning \"Standart oyl\" tresti neftning 90 foizini nazorat qildi, Ford esa \"avtomobil qiroli\"ga aylandi. Boylikning katta qismi aholining ozgina qatlami qo'lida to'plandi.",
        "## Qishloq xo'jaligi",
        "Fermerlar kombayn, ekish va yanchish mashinalaridan foydalandi. Yangi yerlarni ochish hisobiga hosilni oshirish \"amerikacha yo'l\" deb ataldi.",
        "## Janub va irqchilik",
        "1870-yilgi tuzatish irqi sabab ovozdan mahrum qilishni taqiqladi. Biroq 1877-yildan keyin sobiq quldorlar hokimiyatni qaytarib oldi, \"Ku-kluks-klan\" terrori va sudsiz jazolash — Linch sudi qora tanlilarni qo'rquvda ushlab turdi.",
        "## Ikki partiyali tizim",
        "Hokimiyat Respublikachilar va Demokratlar partiyalari o'rtasida almashib turdi. Kuchli prezidentlik boshqaruvi saqlandi. Janub esa Shimoldan iqtisodiy jihatdan ancha orqada qoldi.",
    ],
    15: [
        "## Ishchilar harakati",
        "Ishchilarning asosiy talabi 8 soatlik ish kuni edi. 1886-yil 1-mayda 350 mingdan ortiq kishi ish tashladi. Chikagoda politsiya o'q uzdi, 4-maydagi mitingda bomba portladi. Sud aybi isbotlanmagan bo'lsa-da, to'rt rahbarni o'limga hukm qildi. Keyinchalik 1-may ishchilarning xalqaro birdamlik kuniga aylandi. Shu yili Amerika Mehnat Federatsiyasi tuzildi, 1894-yilda Mehnat kuni bayrami joriy etildi. 1914-yilda Koloradoda ish tashlagan konchilar o'qqa tutildi.",
        "## Qora tanlilar va hindular",
        "Qullikdan ozod bo'lgan qora tanlilar tenglikka erishmadi. Segregatsiya tufayli maktab, transport, hatto qabristonlar alohida edi, janubda ular ovoz berishdan mahrum qilindi. Hindular yerlaridan haydalib, unumsiz rezervatsiyalarga joylashtirildi. Ularning qarshiligi 1890-yilda butunlay bostirildi.",
        "## Teodor Ruzvelt",
        "1900–1914-yillar \"taraqqiyparvar davr\" deb ataladi. 1901-yilda prezident bo'lgan Teodor Ruzvelt \"Adolatli yo'l\" siyosati bilan trestlarni sudga berdi, Morganning temiryo'l kompaniyasini bo'lib yubordi, mehnat nizolarida hakam bo'ldi.",
        "## Vudro Vilson",
        "1912-yilda saylangan Vilson bojlarni pasaytirdi va daromad solig'ini joriy etdi. Senatorlar xalq ovozi bilan saylanadigan bo'ldi. 1914-yilda trestlarga qarshi yangi qonun qabul qilindi. Federal zaxira tizimi tuzilib, banklar faoliyati davlat nazorati ostiga olindi va pul muomalasi barqarorlashdi.",
    ],
    16: [
        "## Panamerikanizm",
        "Alyaskani sotib olgan va G'arbni o'zlashtirgan AQSH XIX asr oxirida tashqi ekspansiyaga o'tdi. 1889-yilda Vashingtonda birinchi Panamerika konferensiyasi o'tkazildi. AQSH Monro doktrinasiga tayanib, G'arbiy yarimsharda yakka ta'sirga intildi.",
        "## Ispaniya bilan urush",
        "1898-yilda Gavana portida Amerika kemasi portladi va bunda Ispaniya ayblandi. Uch oylik urushda AQSH g'olib chiqdi. Parij sulhiga ko'ra Puerto-Riko va Guamni oldi, Filippin uchun 20 million dollar to'ladi. Kuba rasman mustaqil bo'ldi, amalda esa AQSHga qaram qoldi. Shu yili Gavayi ham qo'shib olindi.",
        "## Panama kanali",
        "AQSH kanal qurish huquqini olish uchun 1903-yilda Panamaning Kolumbiyadan ajralishini qo'lladi. 1914-yilda ochilgan kanal Atlantika va Tinch okeanlari orasidagi yo'lni keskin qisqartirdi.",
        "## \"Yo'g'on kaltak\" va \"dollar diplomatiyasi\"",
        "Teodor Ruzvelt AQSH mintaqada \"politsiyachi\" bo'lishi kerak deb hisobladi — bu \"yo'g'on kaltak\" siyosati edi. Prezident Taft esa qarz va sarmoya orqali ta'sir o'tkazishni, ya'ni \"dollar diplomatiyasi\"ni afzal ko'rdi.",
        "## Ochiq eshiklar",
        "1899-yilda davlat kotibi Xey Xitoyda barcha davlatlarga teng savdo imkoniyati berishni talab qilgan \"ochiq eshiklar\" doktrinasini e'lon qildi. Bu siyosat Xitoyni bo'lib olgan davlatlar bozoriga Amerika mollari kirishini ta'minlashi kerak edi.",
    ],
}

TOPICS = [
    topic(14, "Amerika Qo'shma Shtatlari", TEXT[14], [
        tf("1894-yilda AQSH sanoatda dunyoda birinchi bo'lgan.", "T", "1860-yilda to'rtinchi edi."),
        tf("\"Amerikacha yo'l\" yangi yerlarni ochishga asoslangan.", "T", "Fermer xo'jaliklari kengaygan."),
        tf("AQSHda uch partiya navbat bilan hukmronlik qilgan.", "F", "Ikki partiya: Respublikachilar va Demokratlar."),
        tf("Urushdan keyin janubda irqchilik yo'qolgan.", "F", "Terror va kamsitish davom etgan."),
        mcq("\"Po'lat korporatsiyasi\"ni kim tuzdi?", ["Morgan", "Rokfeller", "Ford", "Linch"], "1901-yilda."),
        mcq("\"Standart oyl\" qaysi sohani nazorat qilgan?", ["Neft", "Ko'mir", "Avtomobil", "Temiryo'l"], "Bozorning 90 foizini."),
        mcq("1870–1914-yillarda qancha ko'chmanchi kelgan?", ["25 million", "2 million", "5 million", "80 million"], "Asosan Yevropadan."),
        mcq("Irqchi terror tashkiloti qaysi?", ["Ku-kluks-klan", "Shinfeyn", "Yunkerlar", "Kartel"], "Janubda faoliyat yuritgan."),
    ], terms=[
        ("Korporatsiya", "aksiyadorlarning yirik birlashmasi"),
        ("Linch sudi", "olomonning sudsiz jazolashi"),
        ("Ku-kluks-klan", "irqchi terror tashkiloti"),
    ], dates=[
        ("1870-yil", "irqi sabab ovozdan mahrum qilish taqiqlandi"),
        ("1894-yil", "sanoatda dunyoda birinchi o'rin"),
        ("1901-yil", "\"Po'lat korporatsiyasi\" tuzildi"),
    ], people=[
        ("Genri Ford", "avtomobil sanoatchisi"),
        ("Morgan", "\"Po'lat korporatsiyasi\" asoschisi"),
    ]),

    topic(15, "AQSHning ichki siyosati", TEXT[15], [
        tf("1886-yil 1-mayda ishchilar 8 soatlik ish kunini talab qilgan.", "T", "Chikagoda keskin tus olgan."),
        tf("Segregatsiya irqlarni tenglashtirgan.", "F", "U odamlarni irqiga qarab ajratgan."),
        tf("T. Ruzvelt trestlarga qarshi sud jarayonlarini boshlagan.", "T", "\"Adolatli yo'l\" siyosati."),
        tf("Hindularga eng unumdor yerlar berilgan.", "F", "Unumsiz rezervatsiyalarga surilgan."),
        mcq("Amerika Mehnat Federatsiyasi qachon tuzildi?", ["1886-yil", "1870-yil", "1901-yil", "1914-yil"], "Malakali ishchilarni birlashtirgan."),
        mcq("1912-yilgi saylovda kim g'olib chiqdi?", ["Vudro Vilson", "Teodor Ruzvelt", "Taft", "Linkoln"], "Demokratlar vakili."),
        mcq("Rezervatsiya nima?", ["Hindular joylashtirilgan hudud", "Zavod shahri", "Saylov okrugi", "Savdo porti"], "Ko'pincha unumsiz yerlar."),
        mcq("\"Adolatli yo'l\" kimning siyosati?", ["Teodor Ruzvelt", "Rokfeller", "Vilson", "Xey"], "1901–1909-yillar prezidenti."),
    ], terms=[
        ("Segregatsiya", "aholini irqiga qarab majburan ajratish"),
        ("Rezervatsiya", "tub aholi uchun ajratilgan hudud"),
    ], dates=[
        ("1886-yil 1-may", "umumiy ish tashlash"),
        ("1901-yil", "T. Ruzvelt prezident bo'ldi"),
        ("1912-yil", "Vilson saylandi"),
    ], people=[
        ("Teodor Ruzvelt", "AQSH prezidenti, 1901–1909"),
        ("Vudro Vilson", "AQSH prezidenti, 1913–1921"),
    ]),

    topic(16, "AQSHning tashqi siyosati", TEXT[16], [
        tf("1898-yilgi urushda AQSH Ispaniyani yenggan.", "T", "Urush uch oycha davom etgan."),
        tf("Panama kanali 1914-yilda ochilgan.", "T", "Ikki okeanni bog'lagan."),
        tf("Kuba urushdan keyin AQSHdan butunlay mustaqil bo'lgan.", "F", "Amalda qaram qolgan."),
        tf("\"Ochiq eshiklar\" doktrinasi Yaponiya haqida edi.", "F", "U Xitoydagi savdoga tegishli."),
        mcq("\"Dollar diplomatiyasi\" qaysi prezidentga tegishli?", ["Taft", "Vilson", "Linkoln", "Monro"], "Qarz va sarmoya orqali ta'sir."),
        mcq("Filippin uchun AQSH qancha to'ladi?", ["20 million dollar", "10 million dollar", "7 million dollar", "1 milliard dollar"], "Parij sulhi, 1898-yil."),
        mcq("Panama qaysi davlatdan ajralib chiqdi?", ["Kolumbiya", "Meksika", "Venesuela", "Peru"], "1903-yilda."),
        mcq("\"Ochiq eshiklar\" doktrinasini kim e'lon qildi?", ["Xey", "Morgan", "Taft", "Shpis"], "AQSH davlat kotibi, 1899-yil."),
    ], terms=[
        ("Panamerikanizm", "Amerika davlatlarini AQSH yetakchiligida birlashtirish siyosati"),
        ("\"Yo'g'on kaltak\"", "kuch bilan aralashish siyosati"),
        ("Monro doktrinasi", "\"Amerika amerikaliklar uchun\" tamoyili"),
    ], dates=[
        ("1889-yil", "birinchi Panamerika konferensiyasi"),
        ("1898-yil", "AQSH–Ispaniya urushi"),
        ("1914-yil", "Panama kanali ochildi"),
    ], people=[
        ("Jon Xey", "davlat kotibi"),
        ("Uilyam Taft", "AQSH prezidenti"),
    ]),
]
