"""11-sinf «Jahon tarixi» (2018, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 1–3-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Chexoslovakiya bo'linishi bo'yicha referendum o'tkazilmagan, qarorni parlament 1992-yil noyabrda qabul qilgan (darslikda «referendum»).
- Bosniyada serblar aholining uchdan biriga yaqin edi (darslikda «yarmi»); urush 1995-yilda Deyton kelishuvi bilan tugagan (darslikda 1994).
- SSSR tarqalganda Rossiyadan tashqarida taxminan 25 million rus qolgan (darslikda 80 million).
- Germaniya 1990-yil 3-oktabrda birlashgan; 12-sentabrda Moskvada shartnoma imzolangan.
- Gruziya MDHdan chiqishini 2008-yilda e'lon qilgan, 2009-yilda rasman chiqqan.
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bob. XX asr oxiri – XXI asr boshlarida dunyo mamlakatlari"

TEXT = {
    1: [
        "## Ikki qutbli dunyoning tugashi",
        "Ikkinchi jahon urushidan keyin dunyo ikki harbiy blokka bo'lingan edi. 1990-yillar boshida Sharqiy Yevropada sotsializm quladi, SSSR tarqaldi. Natijada AQSh boshchiligidagi G'arb davlatlarining ta'siri juda kuchaydi. Yadro urushi xavfi kamaydi, lekin mahalliy urushlar ko'paydi.",
        "## Yangi xavflar",
        "Sobiq Yugoslaviya, Yaqin Sharq va Afrikada qonli to'qnashuvlar bo'ldi. Ba'zi joylarda eski mafkura o'rnini millatchilik va diniy mutaassiblik egalladi. BMTning tinchlik o'rnatish harakatlari har doim ham natija bermadi. Xalqaro terrorizm eng katta xavflardan biriga aylandi.",
        "## Ko'pqutbli dunyo sari",
        "XXI asr boshida Xitoy, Hindiston va Braziliya tez rivojlandi. Turkiya, Meksika va Fors ko'rfazi davlatlarining ham obro'si oshdi. Hindiston, Pokiston va Shimoliy Koreya yadro quroliga ega bo'ldi. Endi dunyoda bir emas, bir nechta kuchli markaz shakllanmoqda.",
        "## G-20",
        "2008–2009-yillardagi moliyaviy inqiroz AQSh va Yevropaga qattiq ta'sir qildi. Iqtisodiy masalalarni birga hal qilishda \"Katta yigirmalik\" — G-20 ning roli oshdi. Dunyo yalpi mahsulotining qariyb 80 foizi shu davlatlarga to'g'ri keladi.",
        "## Yangi ziddiyatlar",
        "AQSh va Rossiya hamkorligi 2014-yilgacha davom etdi. Ukrainadagi inqirozdan keyin ular orasida keskin qarama-qarshilik boshlandi. 2017-yilda Shavkat Mirziyoyev BMTda Markaziy Osiyo, Orol va Afg'oniston masalalari bo'yicha takliflarini bildirdi.",
    ],
    2: [
        "## Polsha va Ruminiya",
        "Polshada \"Birdamlik\" kasaba uyushmasi erkin faoliyat huquqini talab qildi. 1989-yilgi saylovda hukmron partiya obro'sini yo'qotdi, 1990-yilda Lex Valensa prezident bo'ldi. Ruminiyada o'zgarish qonli kechdi. 1989-yil dekabrda Timishoarada namoyishchilar o'qqa tutildi, qo'zg'olon butun mamlakatga yoyildi. Nikolae Chaushesku ag'darildi va qatl etildi.",
        "## Germaniyaning birlashishi",
        "1989-yil noyabrda Berlin devori quladi. 1990-yil sentabrda Moskvada Germaniya masalasi bo'yicha shartnoma imzolandi. 3-oktabrda ikki nemis davlati birlashdi.",
        "## Yugoslaviya fojiasi",
        "Oltita respublikadan iborat Yugoslaviya 1991–1992-yillarda tarqaldi. Bosniya va Gersegovinada serblar, xorvatlar va musulmonlar o'rtasida urush bo'ldi. U 1995-yilda Deyton kelishuvi bilan tugadi. 1999-yilda Kosovo mojarosi sabab NATO Yugoslaviyani bombardimon qildi. 2006-yilda Chernogoriya referendum orqali Serbiyadan ajraldi.",
        "## Chexoslovakiya",
        "Bu davlat tinch yo'l bilan bo'lindi. 1993-yil 1-yanvarda Chexiya va Slovakiya mustaqil davlatlarga aylandi. Qarorni parlament qabul qilgan edi. Shuning uchun uni \"baxmal ajralish\" deb ham atashadi.",
        "## Yevropaga qaytish",
        "Bozor iqtisodiyotiga o'tish og'ir kechdi: narxlar oshdi, ishsizlik ko'paydi. Shunga qaramay, mintaqaning ko'p davlatlari NATO va Yevropa Ittifoqiga kirdi. Turmush darajasi asta-sekin yaxshilandi. Ammo korrupsiya va yoshlarning G'arbga ishlash uchun ketishi muammo bo'lib qoldi.",
    ],
    3: [
        "## SSSRning tugashi",
        "1991-yil 8-dekabrda Rossiya, Ukraina va Belarus rahbarlari SSSR tugaganini va Mustaqil Davlatlar Hamdo'stligi — MDH tuzilganini e'lon qildi. 21-dekabrda Olmaotada boshqa respublikalar ham qo'shildi. 25-dekabrda Mixail Gorbachyov prezidentlikdan ketdi. Boltiqbo'yi davlatlari MDHga kirmadi.",
        "## MDHning o'rni",
        "MDH bir davlatda yashagan xalqlarning iqtisodiy va insoniy aloqalarini saqlashga yordam berdi. Gruziya 2008-yilgi urushdan keyin chiqishini e'lon qildi. Ukraina 2014-yildan keyin tashkilot ishida qatnashmay qo'ydi. Tashkilot har yili rahbarlar uchrashuvini o'tkazadi.",
        "## Umumiy qiyinchiliklar",
        "Yangi davlatlarda demokratiyani o'rnatish oson bo'lmadi. Ko'p joyda hokimiyat bir kishi qo'lida to'plandi, muxolifat siqib chiqarildi. Respublikalar o'rtasidagi eski iqtisodiy aloqalar uzildi. Taxminan 25 million rus Rossiyadan tashqarida qoldi. Shu sabab millatlararo munosabatlar ham murakkablashdi.",
        "## Rossiyaning yangi yo'li",
        "1999-yil oxirida Boris Yelsin vakolatini Vladimir Putinga topshirdi. Markaziy hokimiyat kuchaytirildi, iqtisodiyot tiklana boshladi. 2014-yilda Rossiya Qrimni o'z tarkibiga qo'shib oldi. G'arb davlatlari iqtisodiy sanksiyalar kiritdi va Rossiyani \"Katta sakkizlik\"dan chiqardi.",
        "## Yangi tashkilotlar",
        "2000-yildan MDH davlatlarida iqtisodiy o'sish boshlandi. Shanxay hamkorlik tashkiloti kabi yangi tuzilmalar paydo bo'ldi. 2017-yilda O'zbekiston va Rossiya yirik hamkorlik hujjatlarini imzoladi.",
    ],
}

TOPICS = [
    topic(1, "XX asr oxiri – XXI asr boshlarida xalqaro munosabatlar", TEXT[1], [
        tf("SSSR tarqalgandan keyin ikki qutbli dunyo tizimi tugadi.", "T", "AQSh yagona qudratli davlat bo'lib qoldi."),
        tf("1990-yillarda mahalliy urushlar butunlay yo'qoldi.", "F", "Aksincha, ular ko'paydi."),
        tf("Xitoy, Hindiston va Braziliya XXI asr boshida tez rivojlandi.", "T", "Bu ko'pqutbli dunyo shakllanishiga olib kelmoqda."),
        tf("G-20 davlatlari dunyo yalpi mahsulotining atigi 8 foizini beradi.", "F", "Qariyb 80 foizini."),
        mcq("AQSh va Rossiya o'rtasidagi hamkorlik qaysi yilgacha davom etdi?", ["2014-yil", "1999-yil", "2001-yil", "2008-yil"], "Ukrainadagi inqiroz sabab bo'ldi."),
        mcq("Ko'pqutbli dunyo nima?", ["Bir nechta kuchli markazi bor dunyo", "Bitta davlat hukmron dunyo", "Ikki blokka bo'lingan dunyo", "Chegarasiz dunyo"], "Markazlardan birortasi mutlaq ustun emas."),
        mcq("Jahon moliyaviy inqirozi qachon bo'ldi?", ["2008–2009-yillar", "1991–1992-yillar", "1999–2000-yillar", "2014–2015-yillar"], "AQSh va Yevropa katta zarar ko'rdi."),
        mcq("Qaysi davlatlar yadro quroliga ega bo'ldi?", ["Hindiston va Pokiston", "Meksika va Turkiya", "Braziliya va Germaniya", "Yaponiya va Italiya"], "Keyin Shimoliy Koreya ham."),
    ], terms=[
        ("Globallashuv", "dunyo mamlakatlarining iqtisodiy, siyosiy va madaniy yaqinlashishi"),
        ("Modernizatsiya", "jamiyatni yangilash, an'anaviydan zamonaviyga o'tish"),
        ("Uchinchi dunyo", "\"sovuq urush\"da ikki blokka ham kirmagan mamlakatlar"),
    ], dates=[
        ("1991-yil", "SSSR tarqaldi"),
        ("2008–2009-yillar", "jahon moliyaviy inqirozi"),
        ("2014-yil", "Rossiya va G'arb munosabatlari keskinlashdi"),
    ]),

    topic(2, "Sharqiy Yevropada demokratik inqiloblar", TEXT[2], [
        tf("Lex Valensa \"Birdamlik\" kasaba uyushmasini boshqargan.", "T", "1990-yilda Polsha prezidenti bo'lgan."),
        tf("Ruminiyada hokimiyat tinch yo'l bilan almashgan.", "F", "1989-yil dekabrda qonli qo'zg'olon bo'lgan."),
        tf("Chexiya va Slovakiya 1993-yil 1-yanvarda ajralgan.", "T", "Bo'linish tinch o'tgan."),
        tf("Chernogoriya Serbiyadan 1991-yilda ajralgan.", "F", "2006-yilda, referendumdan keyin."),
        mcq("Berlin devori qachon quladi?", ["1989-yil noyabr", "1990-yil oktabr", "1991-yil dekabr", "1988-yil iyun"], "Keyingi yili Germaniya birlashdi."),
        mcq("Bosniyadagi urushni qaysi kelishuv tugatdi?", ["Deyton", "Maastrixt", "Minsk", "Parij"], "1995-yil."),
        mcq("NATO 1999-yilda qaysi davlatni bombardimon qildi?", ["Yugoslaviya", "Ruminiya", "Albaniya", "Polsha"], "Kosovo mojarosi tufayli."),
        mcq("Qaysi davlat tinch yo'l bilan ikkiga bo'lindi?", ["Chexoslovakiya", "Yugoslaviya", "Ruminiya", "Bolgariya"], "Qarorni parlament qabul qilgan."),
    ], terms=[
        ("Ko'ppartiyaviylik", "bir nechta partiya erkin raqobat qiladigan siyosiy tizim"),
        ("Etnik mojaro", "qo'shni yashaydigan turli millatlar to'qnashuvi"),
        ("Plyuralizm", "jamiyatda turli fikrlarning bo'lishi"),
    ], dates=[
        ("1989-yil noyabr", "Berlin devori quladi"),
        ("1990-yil 3-oktabr", "Germaniya birlashdi"),
        ("1991–1992-yillar", "Yugoslaviya tarqaldi"),
        ("1993-yil 1-yanvar", "Chexiya va Slovakiya"),
    ], people=[
        ("Lex Valensa", "\"Birdamlik\" yetakchisi, Polsha prezidenti"),
        ("Nikolae Chaushesku", "Ruminiyaning ag'darilgan rahbari"),
        ("Ion Iliyesku", "Ruminiyaning 1990-yilda saylangan prezidenti"),
    ]),

    topic(3, "Sovet davlatining parchalanishi va MDH", TEXT[3], [
        tf("Mixail Gorbachyov 1991-yil 25-dekabrda prezidentlikdan ketgan.", "T", "SSSR o'z faoliyatini tugatdi."),
        tf("Latviya, Litva va Estoniya MDHga kirgan.", "F", "Boltiqbo'yi davlatlari qo'shilmagan."),
        tf("Boris Yelsin vakolatini Vladimir Putinga topshirgan.", "T", "1999-yil oxirida."),
        tf("MDH 1991-yilda AQSh tashabbusi bilan tuzilgan.", "F", "Rossiya, Ukraina va Belarus rahbarlari asos solgan."),
        mcq("Boshqa respublikalar MDHga qaysi shaharda qo'shildi?", ["Olmaota", "Moskva", "Kiyev", "Pekin"], "1991-yil 21-dekabr."),
        mcq("Rossiya 2014-yilda nega \"Katta sakkizlik\"dan chiqarildi?", ["Qrimni qo'shib olgani uchun", "Qarzini to'lamagani uchun", "MDHni tuzgani uchun", "O'zi ariza bergani uchun"], "Sanksiyalar ham kiritildi."),
        mcq("Mustaqil davlatlar iqtisodiyotidagi dastlabki katta muammo nima edi?", ["Eski aloqalarning uzilishi", "Ishchi kuchining ortiqligi", "Juda past narxlar", "Yagona valuta"], "Korxonalar bir-biriga bog'langan edi."),
        mcq("Gruziya MDHdan chiqishini qaysi voqeadan keyin e'lon qildi?", ["2008-yilgi urush", "1991-yilgi referendum", "2003-yilgi inqilob", "2012-yilgi saylov"], "Bir yildan keyin rasman chiqdi."),
    ], terms=[
        ("MDH", "Mustaqil Davlatlar Hamdo'stligi"),
        ("Geostrategiya", "davlatning xalqaro maydondagi uzoq muddatli yo'li"),
        ("Rangli inqilob", "ommaviy namoyishlar orqali hokimiyat almashishi"),
    ], dates=[
        ("1991-yil 8-dekabr", "MDH tuzildi"),
        ("1991-yil 25-dekabr", "Gorbachyov iste'foga chiqdi"),
        ("2000-yil mart", "Vladimir Putin prezident etib saylandi"),
    ], people=[
        ("Mixail Gorbachyov", "SSSRning birinchi va oxirgi prezidenti"),
        ("Boris Yelsin", "Rossiyaning birinchi prezidenti"),
    ]),
]
