"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 20–23-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Gretsiyadagi fuqarolar urushi 1949-yilda tugagan (darslikda 1947-yil); «qora polkovniklar» 1967-yil 21-aprelda kelgan (darslikda may).
- A. Salazar 1968-yilda kasallik tufayli ketgan, 1970-yilda vafot etgan (darslikda 1968-yilda vafot etgan).
- Ispaniya YIHga 1986-yil 1-yanvarda a'zo bo'lgan (shartnoma 1985-yilda imzolangan).
- Yevropa Ittifoqi 1992-yilgi Maastrixt shartnomasi bilan tuzilgan (darslikda Yagona Yevropa akti).
- MDH haqidagi bitim Belovejsk o'rmonida imzolangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. 1945–1991-yillarda Yevropa va Shimoliy Amerika"

TEXT = {
    20: [
        "## Birlashish sabablari",
        "Ikki jahon urushi Yevropani vayron qildi. Siyosatchilar yangi urushning oldini olish va iqtisodni tiklash uchun davlatlar hamkorlik qilishi kerakligini tushundi. Davlatlarning iqtisodiy va siyosiy birlashish jarayoni integratsiya deb ataladi.",
        "## Ilk tashkilotlar",
        "1947-yilda savdo to'siqlarini kamaytirish uchun tariflar va savdo bo'yicha bosh bitim — GATT imzolandi, keyin u Jahon savdo tashkilotiga aylandi. 1949-yilda Yevropa Kengashi tuzildi, u inson huquqlari va demokratiyani himoya qiladi.",
        "## Ko'mir va po'lat",
        "Fransiya tashqi ishlar vaziri Robert Shuman taklifi bilan 1951-yilda Yevropa ko'mir va po'lat birlashmasi tashkil etildi. Unga Fransiya, GFR, Italiya, Belgiya, Niderlandiya va Lyuksemburg kirdi. Qurol ishlab chiqarish uchun zarur tarmoqlar umumiy nazoratga olindi.",
        "## Rim shartnomasi",
        "1957-yil 25-martda shu olti davlat Rimda Yevropa iqtisodiy hamjamiyati (YIH) va Yevroatomni tuzdi. Maqsad tovar, xizmat, kapital va ishchi kuchi erkin harakatlanadigan umumiy bozor edi. Qishloq xo'jaligida kvota va kafolatlangan narxlar joriy qilindi.",
        "## Muqobil yo'l va kengayish",
        "Buyuk Britaniya, Daniya, Shvetsiya, Norvegiya, Avstriya, Shveytsariya va Portugaliya 1960-yilda Yevropa erkin savdo assotsiatsiyasini tuzdi. U faqat sanoat tovarlariga bojni kamaytirdi. 1973-yilda Britaniya, Daniya va Irlandiya YIHga o'tdi. 1986-yilgi Yagona Yevropa akti chegarasiz bozorga yo'l ochdi, 1992-yilgi Maastrixt shartnomasi esa Yevropa Ittifoqini tuzdi.",
    ],
    21: [
        "## Ispaniya",
        "General Franko urushdan keyin ham hokimiyatda qoldi. 1946-yilda BMT uni fashistik davlatlar yordamida kelgani uchun qoralab, Ispaniyani yakkalab qo'ydi. Sovuq urush boshlangach, AQSH u bilan harbiy kelishuv tuzdi, 1955-yilda mamlakat BMTga qabul qilindi. 1975-yilda Franko vafot etdi, qirol Xuan Karlos I demokratiyaga o'tishni boshladi. 1978-yilda yangi konstitutsiya qabul qilindi. Ispaniya 1982-yilda NATOga, 1986-yilda YIHga kirdi.",
        "## Portugaliya",
        "Antonio Salazar qariyb qirq yil diktator bo'ldi: partiyalarni taqiqladi, Afrikadagi mustamlakalarni kuch bilan ushlab turdi. O'rniga kelgan Kaetanu ham urushlarni davom ettirdi. 1974-yil 25-aprelda ofitserlar hukumatni deyarli qonsiz ag'dardi. Xalq askarlar miltig'iga chinnigul taqdi, shuning uchun bu voqea \"Chinnigullar inqilobi\" deyiladi. Mustamlakalar ozod bo'ldi, 1986-yilda Portugaliya ham YIHga kirdi.",
        "## Gretsiya",
        "1946–1949-yillarda kommunistlar va monarxistlar o'rtasida fuqarolar urushi bo'ldi, hukumat AQSH yordamida yutdi. 1967-yilda harbiylar hokimiyatni bosib oldi. Bu tuzum \"qora polkovniklar\" diktaturasi deb ataladi. 1974-yilda ular Kiprda to'ntarish uyushtirdi, bunga javoban Turkiya orolga qo'shin kiritdi. Shundan keyin diktatura quladi. Gretsiya 1981-yilda YIHga qo'shildi.",
        "## Shimoliy Yevropa",
        "Shvetsiya, Norvegiya, Daniya va Finlyandiyada esa demokratiya barqaror edi. Yuqori soliqlar hisobiga bepul ta'lim, tibbiyot va pensiya ta'minlandi.",
    ],
    22: [
        "## Urushdan keyingi tiklanish",
        "SSSR urushda 26–27 million odamidan ayrildi. Mamlakat Marshall rejasidan voz kechib, o'z kuchi bilan tiklandi va 1948-yilda sanoat urushdan oldingi darajaga yetdi. Ammo qishloq og'ir ahvolda edi, 1946–1947-yillardagi ocharchilikda bir millionga yaqin kishi o'ldi. Qatag'onlar davom etdi.",
        "## \"Iliqlik\" davri",
        "1953-yil 5-martda Stalin vafot etdi. Hokimiyatga kelgan Nikita Xrushchyov 1956-yilda shaxsga sig'inishni qoraladi, uy-joy qurilishini kengaytirdi. 1961-yil 12-aprelda Yuriy Gagarin birinchi bo'lib koinotga uchdi. Lekin oziq-ovqat yetishmasdi va 1964-yilda Xrushchyov lavozimidan olindi.",
        "## Turg'unlik",
        "Leonid Brejnev davrida islohotlar to'xtadi, iqtisod neft daromadiga bog'landi, tovar taqchilligi va korrupsiya kuchaydi. 1977-yilgi konstitutsiya partiyaning yakkahokimligini mustahkamladi. Brejnevdan keyin Andropov va Chernenko qisqa vaqt boshqardi.",
        "## Qayta qurish",
        "1985-yil martda Mixail Gorbachyov rahbar bo'ldi. U qayta qurish va oshkoralikni e'lon qildi. Odamlar haqiqatni ochiq ayta boshladi, respublikalarda xalq frontlari tuzildi, biroq iqtisod yomonlashdi.",
        "## SSSRning tugashi",
        "1991-yil 19-avgustda islohot dushmanlari favqulodda holat komitetini (GKCHP) tuzib, to'ntarishga urindi. Uch kunda u barbod bo'ldi. 8-dekabrda Rossiya, Ukraina va Belarus rahbarlari Mustaqil Davlatlar Hamdo'stligini tuzdi. 21-dekabrda Olmaotada boshqa respublikalar, jumladan O'zbekiston unga qo'shildi.",
    ],
    23: [
        "## Kommunistlar hokimiyatga keladi",
        "Urushdan so'ng mintaqada turli partiyalar ishtirokidagi hukumatlar tuzildi. Sovet qo'shinlari va maslahatchilari yordamida 1947–1949-yillarda hokimiyat kommunistlarga o'tdi. Chexoslovakiyada bu 1948-yil fevralda yuz berdi, Klement Gotvald prezident bo'ldi. Yangi tuzum avval \"xalq demokratiyasi\", keyin sotsialistik deb ataldi.",
        "## 1953–1956-yillar qo'zg'olonlari",
        "Stalin o'limidan keyin GDRda namoyishlar bo'ldi, Polshaning Poznan shahrida ishchilar ish tashladi. 1956-yilda Vengriyada Imre Nad hukumati ko'ppartiyaviylikka o'tishni e'lon qildi. Sovet tanklari Budapeshtda qo'zg'olonni bostirdi, minglab odam halok bo'ldi, Imre Nad qatl etildi.",
        "## Praga bahori",
        "1968-yilda Chexoslovakiya rahbari Aleksandr Dubchek \"insoniy qiyofadagi sotsializm\" qurmoqchi bo'ldi. Avgustda Varshava shartnomasi davlatlari qo'shin kiritib, islohotlarni to'xtatdi. Dubchek lavozimidan olindi, matbuot yana senzura ostiga tushdi.",
        "## Inqiroz",
        "1980-yillarda iqtisod pasaydi, turmush og'irlashdi. 1980-yilda Polshada ishchilar Lex Valensa boshchiligida \"Birdamlik\" mustaqil kasaba uyushmasini tuzdi. U millionlab odamni birlashtirdi. 1970-yillarda chet eldan olingan qarzlar ham iqtisodga og'ir yuk bo'ldi.",
        "## 1989-yil",
        "Polshada \"Birdamlik\" saylovda g'alaba qildi. Vengriya, Chexoslovakiya va Bolgariyada hokimiyat asosan tinch almashdi. Ruminiyada esa qonli qo'zg'olon bo'lib, diktator Nikolae Chaushesku otib tashlandi. 1991-yilda O'zaro iqtisodiy yordam kengashi va Varshava shartnomasi tarqatildi. Yugoslaviya respublikalarga bo'linib, milliy urushlar boshlandi.",
    ],
}

TOPICS = [
    topic(20, "G'arbiy Yevropada iqtisodiy va siyosiy integratsiya jarayonlari", TEXT[20], [
        tf("Yevropa Kengashi 1949-yilda tuzilgan.", "T", "Inson huquqlarini himoya qiladi."),
        tf("Rim shartnomasini o'n ikki davlat imzolagan.", "F", "Oltita davlat."),
        tf("Buyuk Britaniya YIHga 1973-yilda kirgan.", "T", "Daniya va Irlandiya bilan."),
        tf("Yevropa erkin savdo assotsiatsiyasi umumiy parlament tuzgan.", "F", "Faqat bojlarni kamaytirgan."),
        mcq("Ko'mir va po'lat birlashmasi g'oyasini kim ilgari surdi?", ["Robert Shuman", "Margaret Tetcher", "Antonio Salazar", "Jon Keyns"], "Fransiya tashqi ishlar vaziri."),
        mcq("Yevropa iqtisodiy hamjamiyati qachon tuzildi?", ["1957-yil", "1945-yil", "1973-yil", "1992-yil"], "25-mart, Rim."),
        mcq("Integratsiya nima?", ["Davlatlarning birlashish jarayoni", "Chegaralarni yopish", "Urush e'lon qilish", "Mustamlaka olish"], "Iqtisodiy va siyosiy hamkorlik."),
        mcq("Maastrixt shartnomasi nimani tuzdi?", ["Yevropa Ittifoqini", "NATOni", "BMTni", "Yevroatomni"], "1992-yilda."),
    ], terms=[
        ("Integratsiya", "davlatlarning iqtisodiy va siyosiy birlashishi"),
        ("Umumiy bozor", "tovar va kapital erkin harakatlanadigan hudud"),
        ("Kvota", "ishlab chiqarish yoki savdo uchun belgilangan miqdor"),
    ], dates=[
        ("1951-yil", "Ko'mir va po'lat birlashmasi"),
        ("1957-yil 25-mart", "Rim shartnomasi"),
        ("1992-yil", "Maastrixt shartnomasi"),
    ], people=[("Robert Shuman", "Yevropa birligi tashabbuskori")]),

    topic(21, "Janubiy va Shimoliy Yevropa mamlakatlari: diktatura va demokratiya", TEXT[21], [
        tf("Franko 1975-yilda vafot etgan.", "T", "Shundan keyin demokratiyaga o'tildi."),
        tf("\"Chinnigullar inqilobi\" Gretsiyada bo'lgan.", "F", "Portugaliyada."),
        tf("\"Qora polkovniklar\" hokimiyatni 1967-yilda olgan.", "T", "Gretsiyada."),
        tf("Salazar mustamlakalarga o'z ixtiyori bilan mustaqillik bergan.", "F", "U urush olib borgan."),
        mcq("Ispaniyada demokratiyaga o'tishni qaysi qirol boshladi?", ["Xuan Karlos I", "Konstantin II", "Viktor Emmanuel III", "Filipp II"], "1975-yildan."),
        mcq("Portugaliya diktatori kim edi?", ["Salazar", "Franko", "Mussolini", "Mitteran"], "\"Yangi davlat\" asoschisi."),
        mcq("\"Qora polkovniklar\" tuzumi nima sabab quladi?", ["Kipr inqirozi", "Karib inqirozi", "Suvaysh inqirozi", "Neft topilishi"], "1974-yilda."),
        mcq("Gretsiya YIHga qachon kirdi?", ["1981-yil", "1957-yil", "1967-yil", "1991-yil"], "Ispaniya va Portugaliya 1986-yilda."),
    ], terms=[
        ("Avtarkiya", "o'zini o'zi ta'minlashga asoslangan yopiq iqtisod"),
        ("Diktatura", "bir shaxs yoki guruhning cheklanmagan hokimiyati"),
        ("Xunta", "harbiylar hukumati"),
    ], dates=[
        ("1974-yil 25-aprel", "Chinnigullar inqilobi"),
        ("1975-yil", "Franko vafoti"),
        ("1978-yil", "Ispaniya konstitutsiyasi"),
    ], people=[
        ("Fransisko Franko", "Ispaniya diktatori"),
        ("Antonio Salazar", "Portugaliya diktatori"),
        ("Xuan Karlos I", "Ispaniya qiroli"),
    ]),

    topic(22, "Sovet Ittifoqida islohotlar va inqiroz: imperiyaning tugatilishi", TEXT[22], [
        tf("Yuriy Gagarin 1961-yilda koinotga uchgan.", "T", "12-aprelda."),
        tf("Qayta qurishni Brejnev boshlagan.", "F", "Mixail Gorbachyov."),
        tf("GKCHP to'ntarishi barbod bo'lgan.", "T", "1991-yil avgustda."),
        tf("SSSR Marshall rejasi yordamini olgan.", "F", "Rad etgan."),
        mcq("MDH qachon tuzildi?", ["1991-yil 8-dekabr", "1991-yil 19-avgust", "1990-yil 12-iyun", "1985-yil 11-mart"], "Uch davlat rahbari kelishgan."),
        mcq("Stalin qachon vafot etdi?", ["1953-yil", "1945-yil", "1956-yil", "1964-yil"], "5-martda."),
        mcq("Oshkoralik siyosati nima edi?", ["So'z va axborot erkinligini kengaytirish", "Chegarani yopish", "Yerni tortib olish", "Armiyani ko'paytirish"], "Qayta qurish qismi."),
        mcq("1964-yilda Xrushchyov o'rniga kim keldi?", ["Brejnev", "Andropov", "Chernenko", "Gorbachyov"], "1982-yilgacha boshqargan."),
    ], terms=[
        ("Qayta qurish", "1985-yildan boshlangan islohotlar siyosati"),
        ("Turg'unlik", "rivojlanish to'xtagan davr"),
        ("MDH", "Mustaqil Davlatlar Hamdo'stligi"),
    ], dates=[
        ("1953-yil 5-mart", "Stalin vafoti"),
        ("1961-yil 12-aprel", "Gagarin parvozi"),
        ("1985-yil mart", "Gorbachyov rahbar bo'ldi"),
        ("1991-yil 8-dekabr", "MDH tuzildi"),
    ], people=[
        ("Nikita Xrushchyov", "\"iliqlik\" davri rahbari"),
        ("Leonid Brejnev", "\"turg'unlik\" davri rahbari"),
        ("Mixail Gorbachyov", "SSSRning oxirgi rahbari"),
    ]),

    topic(23, "Markaziy va Sharqiy Yevropa mamlakatlari totalitarizm va demokratiya oralig'ida", TEXT[23], [
        tf("Vengriya qo'zg'olonini sovet qo'shinlari bostirgan.", "T", "1956-yilda."),
        tf("\"Birdamlik\" Ruminiyada tuzilgan.", "F", "Polshada."),
        tf("Ruminiyada hokimiyat qon to'kilmay almashgan.", "F", "Mingdan ortiq odam halok bo'lgan."),
        tf("Varshava shartnomasi 1991-yilda tarqatilgan.", "T", "O'IYK ham."),
        mcq("\"Praga bahori\" yetakchisi kim?", ["Aleksandr Dubchek", "Imre Nad", "Lex Valensa", "Klement Gotvald"], "1968-yil, Chexoslovakiya."),
        mcq("Qaysi davlat rahbari 1989-yilda otib tashlandi?", ["Ruminiya", "Polsha", "Vengriya", "Bolgariya"], "Nikolae Chaushesku."),
        mcq("Imre Nad qaysi mamlakat rahbari edi?", ["Vengriya", "Polsha", "Albaniya", "GDR"], "1956-yil qo'zg'oloni."),
        mcq("\"Birdamlik\" dastlab nima edi?", ["Kasaba uyushmasi", "Harbiy ittifoq", "Bank", "Gazeta"], "Ishchilar tashkiloti."),
    ], terms=[
        ("Koalitsion hukumat", "bir necha partiyadan tuzilgan hukumat"),
        ("Praga bahori", "1968-yilgi Chexoslovakiya islohotlari"),
        ("Kasaba uyushmasi", "ishchilar huquqini himoya qiluvchi tashkilot"),
    ], dates=[
        ("1956-yil", "Vengriya qo'zg'oloni"),
        ("1968-yil", "Praga bahori"),
        ("1989-yil", "kommunistik rejimlar quladi"),
    ], people=[
        ("Imre Nad", "Vengriya bosh vaziri"),
        ("Aleksandr Dubchek", "Praga bahori yetakchisi"),
        ("Lex Valensa", "\"Birdamlik\" asoschisi"),
        ("Nikolae Chaushesku", "Ruminiya diktatori"),
    ]),
]
