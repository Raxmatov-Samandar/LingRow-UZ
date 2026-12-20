"""11-sinf «Jahon tarixi» (2025) — 1–3-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Chexoslovakiya 1992-yilda parlament qarori bilan bo'lingan, umumxalq referendumi o'tkazilmagan (darslikda referendum deyilgan).
- Markaziy Osiyo rahbarlarining birinchi Maslahat uchrashuvi 2018-yilda bo'lgan (darslikda 2019).
- Boltiqbo'yi respublikalari mustaqillikni 1990-yilda e'lon qilgan, SSSR uni 1991-yil sentabrda tan olgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bob. XX asr oxiri — XXI asr birinchi choragida dunyo mamlakatlari"

TEXT = {
    1: [
        "## Ikki qutbli dunyoning tugashi",
        "Jahon tarixi eng yangi davrining uchinchi bosqichi 1991-yildan boshlanadi. Shu yili SSSR parchalandi va \"sovuq urush\" yakunlandi. AQSH va SSSR atrofida bo'lingan ikki qutbli dunyo barham topdi. Asta-sekin bir nechta kuchli markazdan iborat ko'p qutbli dunyo shakllana boshladi.",
        "## Yangi ziddiyatlar",
        "Eski mafkura yo'qolgan joylarda millatchilik va diniy mutaassiblik kuchaydi. Yugoslaviya, Kavkaz va Afrikaning ayrim mamlakatlarida urushlar bo'ldi. Ko'p davlatlarda iqtisodiy islohotlar qiyin kechdi.",
        "## Terrorizm xavfi",
        "2001-yil 11-sentabrda AQSHda terrorchilar samolyotlarni egallab, Nyu York va Vashingtondagi binolarga hujum qildi. Uch mingga yaqin odam halok bo'ldi. Shundan keyin ko'p davlatlar terrorizmga qarshi birlashdi.",
        "## Yangi markazlar",
        "Xitoy, Hindiston, Braziliya, Turkiya kabi davlatlarning ta'siri oshdi. 2001-yilda Shanxay hamkorlik tashkiloti tuzildi. 2009-yilda Braziliya, Rossiya, Hindiston va Xitoy rahbarlari birinchi sammitini o'tkazdi, keyin Janubiy Afrika ham qo'shilib, BRIKS paydo bo'ldi.",
        "## Bugungi muammolar",
        "2020-yilda COVID-19 pandemiyasi butun dunyoga tarqaldi. Korxonalar to'xtadi, odamlar masofadan ishladi va o'qidi. Rasmiy ma'lumotga ko'ra, yetti milliondan ortiq kishi vafot etdi. Rossiya–Ukraina urushi, Yaqin Sharqdagi to'qnashuvlar ham xalqaro vaziyatni keskinlashtirdi. Davlatlarning o'zaro ishonchi pasaydi.",
    ],
    2: [
        "## Inqiroz va Polsha",
        "1980-yillarda sotsialistik davlatlar chuqur inqirozga uchradi. SSSRdagi \"qayta qurish\" siyosati Sharqiy Yevropada ham o'zgarishlarga yo'l ochdi. Polshada \"Birdamlik\" kasaba uyushmasi kuchli harakatga aylandi. 1989-yilgi saylovda kommunistlar mag'lub bo'ldi. 1990-yilda \"Birdamlik\" yetakchisi Lex Valensa prezident etib saylandi. Odamlar yangi va erkin hayotga umid bog'ladi.",
        "## Berlin devori",
        "1989-yil 9-noyabrda Germaniyani ikkiga bo'lib turgan Berlin devori ochildi. 1990-yil 3-oktabrda GDR va GFR birlashdi. Chexoslovakiya, Vengriya va Bolgariyada ham hokimiyat asosan tinch yo'l bilan almashdi.",
        "## Ruminiya",
        "Ruminiyada o'zgarish qonli kechdi. 1989-yil dekabrda Timishoara shahridagi namoyish o'qqa tutildi. Qo'zg'olon butun mamlakatga yoyildi va Nikolae Chaushesku hokimiyati ag'darildi.",
        "## Yugoslaviya va Chexoslovakiya",
        "Yugoslaviya oltita respublikadan iborat edi. 1991–1992-yillarda Sloveniya, Xorvatiya, Makedoniya va Bosniya undan ajraldi, urushlar boshlandi. 1999-yilda Kosovo mojarosi tufayli NATO Yugoslaviyani bombardimon qildi. 2006-yilda Chernogoriya mustaqil bo'ldi. Chexoslovakiya esa 1993-yil 1-yanvarda tinch yo'l bilan Chexiya va Slovakiyaga bo'lindi.",
        "## G'arb bilan yaqinlashuv",
        "Bozor iqtisodiyotiga o'tishda narxlar oshdi va ishsizlik ko'paydi. Keyin ahvol yaxshilandi. Mintaqa davlatlarining ko'pi Yevropa Ittifoqi va NATOga a'zo bo'ldi. Kosovo va Serbiya munosabati hali ham keskin.",
    ],
    3: [
        "## Millatlararo keskinlik",
        "Qayta qurish davrida sovet respublikalarida yig'ilib qolgan muammolar yuzaga chiqdi. 1986-yilda Olmaotada yoshlar namoyishi bostirildi. Sumgait, Farg'ona va O'sh shaharlarida millatlararo to'qnashuvlar bo'ldi. Markaz bu muammolarni vaqtida hal qila olmadi.",
        "## Mustaqillik sari",
        "Latviya, Litva va Estoniyada xalq frontlari tuzildi. Bu respublikalar 1990-yilda SSSR tarkibidan chiqishga kirishdi. Boshqa respublikalar ham mustaqillik deklaratsiyalarini qabul qilib, o'z qonunlarini ittifoq qonunlaridan ustun qo'ydi.",
        "## SSSRning tugashi",
        "1991-yil avgustda bir guruh sovet rahbari GKCHP tuzib, hokimiyatni qo'lga olishga urindi. Urinish barbod bo'ldi va parchalanish tezlashdi. 8-dekabrda Rossiya, Ukraina va Belarus rahbarlari SSSR tugaganini e'lon qildi. 21-dekabrda Olmaotada 11 respublika Mustaqil Davlatlar Hamdo'stligi — MDHga birlashdi. 26-dekabrda SSSR rasman tugatildi.",
        "## Yangi davlatlar muammolari",
        "Respublikalar orasidagi iqtisodiy aloqalar uzildi. Rossiya va Ukraina Qora dengiz floti hamda Sevastopol haqida bahslashdi. Tojikiston va Moldovada ichki urushlar bo'ldi. Gruziya 2009-yilda MDHdan chiqdi.",
        "## Markaziy Osiyodagi yaqinlashuv",
        "Uzoq vaqt chegara va suv masalalari mintaqa davlatlarini ajratib turdi. 2016-yildan keyin O'zbekiston qo'shnilarga ochiq siyosat yurita boshladi. 2018-yildan besh davlat rahbarlari muntazam Maslahat uchrashuvlarini o'tkazadi. 2019-yilda O'zbekiston Turkiy kengashga, hozirgi Turkiy davlatlar tashkilotiga qo'shildi.",
    ],
}

TOPICS = [
    topic(1, "XX asr oxiri — XXI asr birinchi choragida xalqaro munosabatlar", TEXT[1], [
        tf("SSSR parchalangach ikki qutbli dunyo barham topgan.", "T", "\"Sovuq urush\" ham yakunlandi."),
        tf("2001-yil 11-sentabr hujumlari Yaponiyada bo'lgan.", "F", "AQSHda."),
        tf("COVID-19 pandemiyasi 2020-yilda dunyoga tarqalgan.", "T", "Iqtisodiyotga ham zarar yetkazdi."),
        tf("SHHT 1991-yilda tuzilgan.", "F", "2001-yilda."),
        mcq("Eng yangi davrning uchinchi bosqichi qaysi yildan boshlanadi?", ["1991", "1945", "2001", "1918"], "SSSR parchalangan yil."),
        mcq("BRIKSning birinchi sammiti qachon o'tdi?", ["2009-yil", "1995-yil", "2020-yil", "1991-yil"], "To'rt davlat qatnashgan."),
        mcq("Globallashuv nima?", ["Mamlakatlarning yaqinlashuvi", "Davlatning yopilishi", "Yangi din", "Harbiy ittifoq"], "Iqtisod, siyosat va madaniyatda."),
        mcq("Ko'p qutbli dunyoning belgisi qaysi?", ["Bir nechta kuchli markaz", "Faqat bitta davlat hukmronligi", "Savdoning yo'qligi", "Yagona valyuta"], "Xitoy, Hindiston va boshqalar kuchaydi."),
    ], terms=[
        ("Globallashuv", "dunyo mamlakatlarining iqtisodiy, siyosiy va madaniy yaqinlashuvi"),
        ("Modernizatsiya", "jamiyat va iqtisodiyotni yangilash"),
        ("Pandemiya", "kasallikning butun dunyoga tarqalishi"),
    ], dates=[
        ("1991-yil", "SSSR parchalandi"),
        ("2001-yil 11-sentabr", "AQSHdagi terror hujumlari"),
        ("2020-yil", "COVID-19 pandemiyasi"),
    ]),

    topic(2, "Sharqiy Yevropa mamlakatlarida demokratik inqiloblar va sotsialistik lagerning parchalanishi", TEXT[2], [
        tf("Berlin devori 1989-yil noyabrda ochilgan.", "T", "9-noyabr."),
        tf("Ruminiyada hokimiyat qon to'kilmasdan almashgan.", "F", "Mingdan ortiq kishi halok bo'lgan."),
        tf("Chexoslovakiya tinch yo'l bilan ikkiga bo'lingan.", "T", "1993-yil 1-yanvar."),
        tf("Yugoslaviya o'nta respublikadan iborat edi.", "F", "Oltita respublikadan."),
        mcq("Polshadagi \"Birdamlik\" harakatining yetakchisi kim?", ["Lex Valensa", "Ion Iliesku", "Nikolae Chaushesku", "Gelmut Kol"], "1990-yilda prezident bo'ldi."),
        mcq("GDR va GFR qachon birlashdi?", ["1990-yil 3-oktabr", "1989-yil 9-noyabr", "1993-yil 1-yanvar", "1991-yil 26-dekabr"], "Germaniya birligi kuni."),
        mcq("NATO 1999-yilda qaysi davlatni bombardimon qildi?", ["Yugoslaviya", "Polsha", "Vengriya", "Bolgariya"], "Kosovo mojarosi tufayli."),
        mcq("Chernogoriya qachon mustaqil bo'ldi?", ["2006-yil", "1991-yil", "1999-yil", "2014-yil"], "Referendumdan keyin Serbiyadan ajraldi."),
    ], terms=[
        ("Sotsialistik lager", "SSSR ta'siridagi davlatlar guruhi"),
        ("Plyuralizm", "fikrlar va partiyalarning xilma-xilligi"),
        ("NATO", "Shimoliy Atlantika harbiy ittifoqi"),
    ], dates=[
        ("1989-yil 9-noyabr", "Berlin devori ochildi"),
        ("1990-yil 3-oktabr", "Germaniya birlashdi"),
        ("1993-yil 1-yanvar", "Chexiya va Slovakiya ajraldi"),
    ], people=[
        ("Lex Valensa", "\"Birdamlik\" yetakchisi, Polsha prezidenti"),
        ("Nikolae Chaushesku", "Ruminiyaning ag'darilgan rahbari"),
    ]),

    topic(3, "Sovet respublikalarida mustaqillikning e'lon qilinishi va SSSRning parchalanishi", TEXT[3], [
        tf("GKCHP 1991-yil avgustda tuzilgan.", "T", "Hokimiyatni egallashga uringan."),
        tf("Latviya, Litva va Estoniya MDHga kirgan.", "F", "Ular MDHga qo'shilmagan."),
        tf("SSSR 1991-yil 26-dekabrda rasman tugatilgan.", "T", "Respublikalar kengashi deklaratsiyasi."),
        tf("Gruziya hozir ham MDH a'zosi.", "F", "2009-yilda chiqqan."),
        mcq("1991-yil 8-dekabrda SSSR tugaganini qaysi davlatlar e'lon qildi?", ["Rossiya, Ukraina, Belarus", "Qozog'iston, O'zbekiston, Gruziya", "Latviya, Litva, Estoniya", "Armaniston, Ozarbayjon, Moldova"], "MDH tuzishga ham kelishildi."),
        mcq("1991-yil 21-dekabr uchrashuvi qayerda bo'ldi?", ["Olmaotada", "Minskda", "Moskvada", "Toshkentda"], "11 respublika qatnashdi."),
        mcq("Qora dengiz floti haqida kimlar bahslashdi?", ["Rossiya va Ukraina", "Gruziya va Turkiya", "Moldova va Ruminiya", "Belarus va Polsha"], "Sevastopol masalasi ham bor edi."),
        mcq("Markaziy Osiyo rahbarlarining Maslahat uchrashuvlari qachondan o'tkaziladi?", ["2018-yil", "1991-yil", "2001-yil", "2024-yil"], "Birinchisi Ostonada."),
    ], terms=[
        ("GKCHP", "Favqulodda holat bo'yicha davlat qo'mitasi"),
        ("MDH", "Mustaqil Davlatlar Hamdo'stligi"),
        ("Ko'ppartiyaviylik", "bir nechta partiya erkin raqobat qiladigan tizim"),
    ], dates=[
        ("1991-yil 19–21-avgust", "GKCHP voqealari"),
        ("1991-yil 8-dekabr", "SSSR tugagani haqidagi bitim"),
        ("1991-yil 21-dekabr", "Olmaota deklaratsiyasi"),
    ], people=[("Mixail Gorbachyov", "SSSRning birinchi va oxirgi prezidenti")]),
]
