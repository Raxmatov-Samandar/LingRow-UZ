"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 24–27-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Pokiston 1947-yil 14-avgustda mustaqil bo'lgan (darslikda 15-avgust va yana 1951-yil).
- Hindiston konstitutsiyasi 1950-yil 26-yanvarda kuchga kirgan.
- Turkiya NATOga 1952-yilda kirgan (darslikda yili yo'q).
- Koreya Respublikasi 1948-yil avgustda, KXDR sentabrda tuzilgan (darslikda ikkalasi sentabr).
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. 1945–1991-yillarda Osiyo, Afrika va Lotin Amerikasi"

TEXT = {
    24: [
        "## Mustamlakachilikning tugashi",
        "Ikkinchi jahon urushi Yevropa davlatlarini zaiflashtirdi, mustamlakalarda esa ozodlik harakati kuchaydi. Ayrim joylarda mustaqillik tinch yo'l bilan qo'lga kiritildi. Fransiya Hindixitoy va Jazoirda, Portugaliya Angola va Mozambikda uzoq urush olib bordi. 1960-yilda Afrikada birdaniga 17 ta davlat ozod bo'ldi, shuning uchun u \"Afrika yili\" deyiladi. Oxirgi yirik mustamlaka imperiyasi — Portugaliyaniki 1975-yilda quladi.",
        "## Mojarolar",
        "Yangi davlatlarning chegaralari ko'pincha xalqlar va dinlar joylashuviga mos kelmasdi. 1947-yilda Hindiston ikki davlatga bo'lindi. O'sha yili BMT Falastinni arab va yahudiy davlatlariga bo'lish haqida qaror qabul qildi. Bu Yaqin Sharqda uzoq davom etgan urushlarga sabab bo'ldi.",
        "## Modernizatsiya yo'li",
        "Aholining aksariyati qishloqda yashar, texnika va malakali kadr yetishmasdi. Ba'zi davlat G'arb, ba'zisi SSSR tajribasini tanladi, boshqalari mustaqil yo'l izladi. Musulmon mamlakatlarida islohotlar diniy an'anani hisobga olganda osonroq qabul qilindi. Eronda buning inobatga olinmagani 1979-yilgi inqilobga turtki bo'ldi.",
        "## Avtoritar rejimlar",
        "Ko'p mamlakatda hokimiyatni harbiylar yoki bir shaxs egalladi. Bunday tuzum avtoritar deyiladi: siyosiy erkinlik cheklanadi, ammo iqtisodiy faoliyatga qisman yo'l qo'yiladi. Janubiy Koreya singari ba'zi davlatlar shu sharoitda sanoatini o'stirdi. Lekin Osiyo va Afrikadagi ko'p rejim qashshoqlik, korrupsiya va fuqarolar urushi keltirdi.",
    ],
    25: [
        "## Yaponiyadagi islohotlar",
        "Urushdan keyin Yaponiyani general Duglas Makartur boshliq AQSH qo'shinlari nazorat qildi. 1947-yilgi konstitutsiya imperatorni faqat davlat ramzi deb belgiladi va urushdan voz kechdi. Yer unda ishlaydigan dehqonlarga berildi.",
        "## \"Yapon mo'jizasi\"",
        "1950-yillar o'rtasidan iqtisod misli ko'rilmagan tezlikda o'sdi. 1960-yillar oxirida Yaponiya yalpi ichki mahsulot bo'yicha kapitalistik dunyoda AQSHdan keyin ikkinchi o'ringa chiqdi. Mehnatsevarlik, bilim va G'arb texnologiyasi bir-birini to'ldirdi. 1980-yillarda mamlakat elektronika, avtomobil va sanoat robotlari bilan tanildi.",
        "## Xitoy: Mao Szedun davri",
        "Fuqarolar urushida kommunistlar yutdi, 1949-yil 1-oktabrda Xitoy Xalq Respublikasi e'lon qilindi. Gomindan Tayvanga ketdi. 1958-yilda boshlangan \"Katta sakrash\" sanoatni bir zarbda o'stirmoqchi edi, lekin dahshatli ocharchilikka olib keldi. 1966–1976-yillardagi \"Madaniy inqilob\"da ziyolilar ta'qib qilindi, ko'plab yodgorlik yo'q qilindi.",
        "## Den Syaopin islohotlari",
        "Mao vafotidan keyin Den Syaopin qishloq xo'jaligi, sanoat, fan va mudofaani yangiladi. Dehqonlarga erkinlik berildi, janubda erkin iqtisodiy zonalar ochildi. Xitoy tez o'sish yo'liga chiqdi.",
        "## Koreya",
        "1948-yilda yarimorolda ikki davlat tuzildi. 1950–1953-yillardagi urush g'olibsiz tugadi, chegara avvalgidek 38-parallel yaqinida qoldi. Kambag'al Janubiy Koreya maktab va sanoatga sarmoya kiritib, 1980-yillar oxirida rivojlangan davlatlarga yetib oldi.",
    ],
    26: [
        "## Mustaqillik va bo'linish",
        "Urushdan keyin Hindistonda hindlar va musulmonlar o'rtasidagi kelishmovchilik kuchaydi. Inglizlar mamlakatni bo'lib, 1947-yil avgustda Pokiston va Hindistonga mustaqillik berdi. 10 milliondan ortiq odam yangi chegaradan o'tib ko'chdi, to'qnashuvlarda yuz minglab kishi o'ldi. Keshmir masalasi ikki davlatni bir necha marta urushga olib keldi.",
        "## Javoharlal Neru",
        "Birinchi bosh vazir Neru parlament demokratiyasini mustahkamladi. 1950-yilda konstitutsiya kuchga kirib, Hindiston dunyoviy respublika bo'ldi, kastalar tengligi e'lon qilindi. Davlat yirik zavod va elektr stansiyalar qurdi. Tashqi siyosatda Hindiston hech qaysi harbiy blokka qo'shilmadi.",
        "## Toshkent deklaratsiyasi",
        "1965-yilgi urushdan so'ng, 1966-yil yanvarda Hindiston bosh vaziri Shastri va Pokiston prezidenti Ayyubxon Toshkentda tinchlik deklaratsiyasini imzoladi. Shastri shu kecha Toshkentda vafot etdi.",
        "## Indira Gandi",
        "Neruning qizi Indira Gandi \"yashil inqilob\"ni amalga oshirdi: yangi urug', o'g'it va sug'orish hosilni keskin oshirdi. Banklar davlatlashtirildi. Shunga qaramay, qashshoqlik saqlanib qoldi.",
        "## Pokiston",
        "Pokiston bir-biridan uzoq ikki qismdan iborat edi. 1971-yilda sharqiy qismi Bangladesh nomi bilan ajralib chiqdi. Mamlakatda harbiy to'ntarishlar ko'p bo'ldi. General Ziyo ul-Haq 1977-yilda hokimiyatni olib, shariat sudini joriy qildi. 1988-yilda Benazir Bhutto musulmon davlatlaridagi birinchi ayol bosh vazir bo'ldi.",
    ],
    27: [
        "## Turkiya",
        "Urushdan keyin Turkiya G'arb bilan yaqinlashdi, Marshall rejasi yordamini oldi va 1952-yilda NATOga kirdi. Siyosatda armiya kuchli edi, 1960 va 1980-yillarda harbiy to'ntarishlar bo'ldi. 1983-yilda bosh vazir bo'lgan Turg'ut O'zol davlat korxonalarini xususiylashtirdi, eksportni rag'batlantirdi. Iqtisod tez o'sdi. 1989-yilda O'zol prezident etib saylandi.",
        "## Eron: \"Oq inqilob\"",
        "Shoh Muhammad Rizo Pahlaviy 1963-yilda \"Oq inqilob\" deb atalgan islohotlarni boshladi: yer dehqonlarga bo'lindi, ayollar saylov huquqini oldi, sanoat qurildi. Neft daromadi ko'paydi, ammo boylik teng taqsimlanmadi. Maxfiy politsiya norozilarni ta'qib qildi.",
        "## Islom inqilobi",
        "1979-yilda ommaviy namoyishlar shohni ag'dardi. Oyatulloh Humayniy boshchiligida Eron Islom Respublikasi tuzildi, jamiyat hayoti diniy qonunlarga bo'ysundirildi. 1980-yilda Iroq hujum qildi. Sakkiz yillik urush yuz minglab odamning hayotiga zomin bo'ldi.",
        "## Afg'oniston",
        "Podsho Zohirshoh 1973-yilda ag'darildi, Muhammad Dovud prezident bo'ldi. 1978-yil aprelda harbiylar uni o'ldirib, hokimiyatni xalq demokratik partiyasiga berdi. 1979-yil dekabrda SSSR mamlakatga qo'shin kiritdi. Mujohidlar AQSH va Pokiston yordamida qarshilik ko'rsatdi. Millionlab odam qochqin bo'ldi. 1989-yil fevralda sovet qo'shinlari chiqib ketdi, biroq fuqarolar urushi davom etdi.",
    ],
}

TOPICS = [
    topic(24, "Osiyo, Afrika va Lotin Amerikasi mamlakatlari rivojlanishining asosiy yo'nalishlari", TEXT[24], [
        tf("1960-yil \"Afrika yili\" deb ataladi.", "T", "17 davlat mustaqil bo'lgan."),
        tf("Portugaliya imperiyasi birinchi bo'lib qulagan.", "F", "Oxirgi bo'lib, 1975-yilda."),
        tf("Yangi davlatlar chegarasi doim xalqlar joylashuviga mos edi.", "F", "Ko'pincha mos kelmagan."),
        tf("Fransiya Jazoirda mustamlaka urushi olib borgan.", "T", "Hindixitoyda ham."),
        mcq("Falastinni bo'lish haqidagi qaror qachon qabul qilindi?", ["1947-yil", "1960-yil", "1975-yil", "1939-yil"], "BMT tomonidan."),
        mcq("1960-yilda Afrikada nechta davlat mustaqil bo'ldi?", ["17 ta", "5 ta", "30 ta", "50 ta"], "\"Afrika yili\"."),
        mcq("Avtoritar rejim belgisi qaysi?", ["Siyosiy erkinlik cheklanishi", "Erkin saylov", "Kuchli parlament", "Hokimiyat bo'linishi"], "Hokimiyat bir shaxs yoki guruhda."),
        mcq("Modernizatsiya nima?", ["Zamonaviy talablar asosida yangilash", "Eskini tiklash", "Yerni bosib olish", "Savdoni to'xtatish"], "Yangi davlatlar maqsadi."),
    ], terms=[
        ("Modernizatsiya", "jamiyatni zamonaviy darajaga ko'tarish"),
        ("Avtoritarizm", "bir shaxs yoki guruh almashmaydigan hokimiyati"),
        ("Harbiy xunta", "to'ntarish bilan kelgan harbiylar hukumati"),
    ], dates=[
        ("1947-yil", "Hindistonning bo'linishi; Falastin qarori"),
        ("1960-yil", "\"Afrika yili\""),
        ("1975-yil", "Portugaliya imperiyasi quladi"),
    ]),

    topic(25, "Yaponiya, Xitoy va Janubiy Koreya: Osiyo qadriyatlari va G'arb ishlab chiqarish usuli uyg'unligi", TEXT[25], [
        tf("Xitoy Xalq Respublikasi 1949-yilda e'lon qilingan.", "T", "1-oktabrda."),
        tf("\"Katta sakrash\" muvaffaqiyatli tugagan.", "F", "Ocharchilikka olib kelgan."),
        tf("Yaponiyada islohotlarni Makartur boshqargan.", "T", "AQSH qo'shinlari qo'mondoni."),
        tf("Koreya urushidan keyin yarimorol birlashgan.", "F", "Bo'linganicha qolgan."),
        mcq("\"Madaniy inqilob\" qaysi yillarda bo'lgan?", ["1966–1976", "1949–1953", "1958–1960", "1978–1989"], "Mao Szedun davrida."),
        mcq("Xitoyda erkin iqtisodiy zonalarni kim ochdi?", ["Den Syaopin", "Mao Szedun", "Sun Yatsen", "Chan Kayshi"], "1970-yillar oxiridan."),
        mcq("Koreya urushi qachon bo'lgan?", ["1950–1953", "1945–1949", "1960–1965", "1939–1945"], "38-parallel yaqinida tugagan."),
        mcq("Yaponiya 1960-yillar oxirida nimaga erishdi?", ["Iqtisodda ikkinchi o'ringa chiqdi", "Yangi mustamlaka oldi", "Atom bombasi yasadi", "NATOga kirdi"], "AQSHdan keyin."),
    ], terms=[
        ("Katta sakrash", "Xitoyning 1958-yildagi tez sanoatlashtirish siyosati"),
        ("Madaniy inqilob", "Mao muxoliflarini yo'q qilish kampaniyasi"),
        ("Texnopolis", "fan va zamonaviy sanoat markazi bo'lgan shahar"),
    ], dates=[
        ("1949-yil 1-oktabr", "XXR tuzildi"),
        ("1950–1953-yillar", "Koreya urushi"),
        ("1976-yil", "Mao Szedun vafoti"),
    ], people=[
        ("Duglas Makartur", "Yaponiyadagi AQSH qo'mondoni"),
        ("Mao Szedun", "XXR asoschisi"),
        ("Den Syaopin", "Xitoy islohotchisi"),
    ]),

    topic(26, "Hindiston va Pokistonda mustaqillikning murakkab yo'li", TEXT[26], [
        tf("Hindistonning birinchi bosh vaziri Javoharlal Neru.", "T", "1947–1964-yillar."),
        tf("Bangladesh Hindistondan ajralib chiqqan.", "F", "Pokistondan, 1971-yilda."),
        tf("Toshkent deklaratsiyasi 1966-yilda imzolangan.", "T", "Yanvar oyida."),
        tf("Hindiston konstitutsiyasi kastalar tengsizligini saqlagan.", "F", "Tenglikni e'lon qilgan."),
        mcq("\"Yashil inqilob\" nimaga qaratilgan?", ["Hosilni oshirishga", "Armiyani kuchaytirishga", "Yangi bayroqqa", "Neft qazishga"], "Indira Gandi davrida."),
        mcq("1988-yilda Pokiston bosh vaziri kim bo'ldi?", ["Benazir Bhutto", "Ziyo ul-Haq", "Ayyubxon", "Liakat Alixon"], "Ayol bosh vazir."),
        mcq("Hindiston va Pokiston qaysi hudud uchun kurashadi?", ["Keshmir", "Tibet", "Panjob", "Goa"], "Bir necha urushga sabab bo'lgan."),
        mcq("Shastri qayerda vafot etdi?", ["Toshkentda", "Dehlida", "Karochida", "Londonda"], "Deklaratsiyadan keyin."),
    ], terms=[
        ("Kasta", "hind jamiyatidagi yopiq ijtimoiy tabaqa"),
        ("Yashil inqilob", "yangi usullar bilan hosilni keskin oshirish"),
        ("Deklaratsiya", "tantanali e'lon qilingan hujjat"),
    ], dates=[
        ("1947-yil avgust", "Hindiston va Pokiston mustaqilligi"),
        ("1966-yil yanvar", "Toshkent deklaratsiyasi"),
        ("1971-yil", "Bangladesh ajraldi"),
    ], people=[
        ("Javoharlal Neru", "Hindistonning birinchi bosh vaziri"),
        ("Indira Gandi", "Hindiston bosh vaziri"),
        ("Ziyo ul-Haq", "Pokiston harbiy rahbari"),
        ("Benazir Bhutto", "Pokiston bosh vaziri"),
    ]),

    topic(27, "Turkiya, Eron va Afg'oniston: diniy qadriyatlar va zamonaviy sivilizatsiya muammolari", TEXT[27], [
        tf("Turkiya NATOga a'zo.", "T", "1952-yildan."),
        tf("\"Oq inqilob\" Afg'onistonda o'tkazilgan.", "F", "Eronda."),
        tf("Eronda 1979-yilda islom respublikasi tuzilgan.", "T", "Shoh ag'darilgan."),
        tf("Sovet qo'shinlari Afg'onistonga 1989-yilda kirgan.", "F", "1979-yilda kirib, 1989-yilda chiqqan."),
        mcq("Turkiyadagi bozor islohotlarini kim boshladi?", ["Turg'ut O'zol", "Ismet Inyonyu", "Kenan Evren", "Otaturk"], "1983-yildan bosh vazir."),
        mcq("Eron–Iroq urushi qancha davom etdi?", ["8 yil", "1 yil", "3 yil", "15 yil"], "1980–1988-yillar."),
        mcq("Eron islom inqilobi rahbari kim?", ["Humayniy", "Muhammad Dovud", "Saddam Husayn", "Rizo Pahlaviy"], "Oyatulloh."),
        mcq("Afg'onistonning oxirgi podshosi kim?", ["Zohirshoh", "Dovud", "Taraqqiy", "Najibullo"], "1973-yilgacha."),
    ], terms=[
        ("Oq inqilob", "Eron shohining 1963-yildan boshlangan islohotlari"),
        ("Mujohid", "Afg'onistonda sovet qo'shinlariga qarshi jangchi"),
        ("Xususiylashtirish", "davlat mulkini xususiy egaga berish"),
    ], dates=[
        ("1952-yil", "Turkiya NATOga kirdi"),
        ("1979-yil", "Eron inqilobi; Afg'onistonga qo'shin kiritildi"),
        ("1989-yil fevral", "sovet qo'shinlari chiqib ketdi"),
    ], people=[
        ("Turg'ut O'zol", "Turkiya islohotchisi"),
        ("Muhammad Rizo Pahlaviy", "Eronning oxirgi shohi"),
        ("Muhammad Dovud", "Afg'oniston prezidenti"),
    ]),
]
