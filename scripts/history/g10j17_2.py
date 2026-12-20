"""10-sinf «Jahon tarixi» (2017, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 8–14-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sovet-yapon neytralitet pakti 1941-yil 13-aprelda imzolangan (darslikda 5-aprel).
- Shandun — viloyat (darslikda bir joyda orol).
- Afrika Milliy Kongressi 1912-yilda tuzilgan (darslikda 1920).
- Albaniya 1939-yilda bosib olingan; Eronda chodra 1936-yilda taqiqlangan.
- Ispaniya fuqarolar urushi qurbonlari «yuz minglab» deb berildi (darslikda 1 million).
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bo'lim. 1918–1939-yillarda dunyo mamlakatlari"

TEXT = {
    8: [
        "## Yangi iqtisodiy siyosat",
        "1921-yilda mamlakat vayron, Volgabo'yi ocharchilikda edi. Norvegiyalik sayyoh Frityof Nansen och qolganlarga xalqaro yordam tashkil qildi. Bolsheviklar \"harbiy kommunizm\"dan voz kechib, yangi iqtisodiy siyosat — NEPni boshladi. Xususiy savdo va mayda korxonalarga ruxsat berildi, xo'jalik tez tiklandi.",
        "## Stalin va industrlashtirish",
        "1924-yilda Lenin vafot etgach, hokimiyatni asta-sekin Iosif Stalin egalladi. U NEPni tugatdi. 1928–1932-yillardagi birinchi besh yillikda 1500 ta yirik korxona qurildi. SSSR og'ir sanoat bo'yicha yetakchi davlatlar qatoriga chiqdi, ammo odamlar qashshoq yashadi.",
        "## Kollektivlashtirish",
        "Dehqonlar kolxozlarga majburan kiritildi. O'ziga to'q oilalar \"quloq\" deb surgun qilindi yoki otildi. 1932–1933-yillarda Ukraina, Qozog'iston va Volgabo'yida dahshatli ocharchilik millionlab odamning umriga zomin bo'ldi.",
        "## Madaniy inqilob va qatag'on",
        "Savodsizlikni tugatish katta natija berdi, 1930-yilda majburiy boshlang'ich ta'lim joriy qilindi. Ayni paytda fan va san'at partiya nazoratiga o'tdi. Din ta'qib qilindi. 1937–1938-yillardagi qatag'onda yuz minglab begunoh kishi otildi.",
        "## Tashqi siyosat",
        "1934-yilda SSSR Millatlar Ligasiga kirdi. 1938-yilda Hasan ko'li, 1939-yilda Xalxin-Gol yonida yapon qo'shinlarini yengdi. 1939-yil 23-avgustda Germaniya bilan Molotov–Ribbentrop pakti imzolandi. Uning maxfiy ilovasida Sharqiy Yevropa ikki davlat o'rtasida bo'lib olindi.",
    ],
    9: [
        "## Italiyada fashizm",
        "Italiya urushda g'olib chiqqan bo'lsa ham, ishsizlik va qimmatchilikdan qiynaldi. 1919-yilda Benito Mussolini fashistlar harakatini tuzdi. 1922-yil oktabrda uning tarafdorlari Rimga yurish qildi va qirol Viktor Emmanuil III Mussolinini hukumat boshlig'i etib tayinladi.",
        "## Mussolini diktaturasi",
        "Dastlab boshqa partiyalar faoliyat yuritdi, keyin ular taqiqlandi. Davlat iqtisodiyotga faol aralashib, yo'l va zavodlar qurdi. 1938-yilda irqiy qonunlar qabul qilindi. Parlamentning Deputatlar palatasi tugatildi.",
        "## Tajovuz",
        "1935–1936-yillarda Italiya Efiopiyani bosib oldi. 1939-yilda Albaniyani egalladi. Millatlar Ligasidan chiqib, Germaniya va Yaponiya bilan ittifoq tuzdi. 1940-yil iyunda Ikkinchi jahon urushiga kirdi.",
        "## Ispaniyadagi o'zgarishlar",
        "Ispaniya Birinchi jahon urushida betaraf edi, lekin qoloq davlat bo'lib qolgandi. 1923-yilda general Primo de Rivera hokimiyatni egalladi, 1930-yilda iste'foga chiqdi. 1931-yilda respublika e'lon qilindi. 1936-yilgi saylovda so'l kuchlarning Xalq fronti g'olib chiqdi.",
        "## Fuqarolar urushi",
        "1936-yil iyulda harbiylar general Franko boshchiligida isyon ko'tardi. Germaniya va Italiya Frankoga, SSSR respublikachilarga yordam berdi. Britaniya va Fransiya aralashmadi. Yuz minglab kishi halok bo'ldi. 1939-yil 1-aprelda Franko g'alaba qozonib, diktatura o'rnatdi. Ikkinchi jahon urushida Ispaniya rasman betaraf qoldi.",
    ],
    10: [
        "## Mintaqa haqida",
        "Lotin Amerikasiga Meksikadan Argentinagacha bo'lgan davlatlar va Karib orollari kiradi. Nomi aholi ispan, portugal va fransuz tillarida — lotin tilidan chiqqan tillarda so'zlashgani uchun berilgan.",
        "## 1920-yillar",
        "Birinchi jahon urushi paytida Yevropadan tovar kelishi kamaydi. Mahalliy sanoat rivojlandi, xomashyo narxi oshdi. Ammo davlatlar faqat nomiga respublika edi: aholining ko'pchiligi savodsiz bo'lib, saylovda qatnashmasdi. Argentina prezidenti Ipolito Irigoyen 8 soatlik ish kunini joriy qildi, davlat neft sanoatini tuzdi, ishchilarga pensiya belgiladi.",
        "## Jahon inqirozi",
        "1929–1933-yillarda mahsulotlarga talab keskin kamaydi. Braziliyada sotilmagan qahva yoqildi va dengizga tashlandi. Yuz minglab kishi ishsiz qoldi. Bitta mahsulotni sotishga tayangan iqtisodiyot juda zaif ekani ayon bo'ldi.",
        "## Siyosiy o'zgarishlar",
        "1930-yilda Argentinada harbiylar Irigoyenni ag'dardi. Braziliyada \"qahva oligarxiyasi\" hokimiyatdan ketdi va Jetuliu Vargas rahbar bo'ldi. Kolumbiyada liberallar saylovda yutdi. Chili va Kubada diktatorlar ag'darildi. Davlatlar milliy sanoatni qo'llab-quvvatlay boshladi.",
        "## AQSH bilan munosabat",
        "AQSH mintaqaga ko'p sarmoya kiritdi va bir necha marta qo'shin yubordi. Bu kuchli norozilik uyg'otdi. 1933-yilda Franklin Ruzvelt \"yaxshi qo'shnichilik\" siyosatini e'lon qildi. AQSH qo'shni davlatlarning ichki ishiga qurol bilan aralashmaslikka va'da berdi.",
    ],
    11: [
        "## Osiyoning kuchli davlati",
        "XX asr boshida Yaponiya Osiyodagi yagona yirik sanoat davlati edi. Birinchi jahon urushidan u foyda ko'rdi, ammo keyin oziq-ovqat qimmatlashib, norozilik kuchaydi. Og'ir sanoatni \"Mitsubisi\" va \"Sumitomo\" kabi yirik konsernlar nazorat qilardi.",
        "## Inqiroz",
        "Jahon inqirozi yapon iqtisodiyotini qattiq urdi. Maosh past, ichki bozor tor edi. Hukumat yechimni harbiy sanoatda va yangi yerlarni bosib olishda ko'rdi.",
        "## Harbiylarning kuchayishi",
        "1925-yilda barcha voyaga yetgan erkaklarga saylov huquqi berildi. Biroq 1920-yillar oxiridan siyosatga harbiylar ta'siri oshdi. \"Yosh ofitserlar\" guruhi parlamentni tugatish va istilolar boshlashni talab qildi. 1932-yil mayda ular bosh vazirni o'ldirdi. Asta-sekin partiyalar yo'qoldi, jamiyat qattiq nazoratga olindi.",
        "## Xitoyga hujum",
        "1931-yilda Yaponiya Manchjuriyani egalladi va Manchjou-Go qo'g'irchoq davlatini tuzdi. Millatlar Ligasi qoralagach, 1933-yilda undan chiqdi. 1937-yil yozida Xitoyga qarshi keng urush boshladi. O'sha yil dekabrda Nankin shahrida dahshatli qirg'in uyushtirildi.",
        "## Ittifoqlar va to'qnashuvlar",
        "1936-yilda Yaponiya Germaniya bilan Antikomintern paktini tuzdi, 1937-yilda unga Italiya qo'shildi. Hasan ko'li va Xalxin-Gol yonidagi janglarda sovet qo'shinlaridan yengildi. 1941-yil aprelda SSSR bilan betaraflik pakti imzolandi. Shundan keyin Yaponiya janubga, Tinch okeaniga yuzlandi.",
    ],
    12: [
        "## \"4-may harakati\"",
        "1919-yilgi Parij konferensiyasi Germaniyaning Shandun viloyatidagi huquqlarini Xitoyga emas, Yaponiyaga berdi. Bundan g'azablangan Pekin talabalari 4-may kuni namoyishga chiqdi. Harakat butun mamlakatga yoyildi. 1922-yilda Vashington konferensiyasidan keyin Shandun Xitoyga qaytarildi.",
        "## Gomindan",
        "Milliy harakatga Sun Yatsen va uning Gomindan partiyasi rahbarlik qildi. U 1925-yilda vafot etdi. 1926-yilda general Chan Kayshi Shimolga yurish boshladi va Nankinda poytaxti bo'lgan milliy hukumatni tuzdi.",
        "## Kommunistlar bilan urush",
        "1927-yilda Chan Kayshi kommunistlarga qarshi chiqdi. Uzoq fuqarolar urushi boshlandi. 1931-yilda kommunistlar Xitoy Sovet Respublikasini e'lon qildi, uni Mao Szedun boshqardi. 1934–1935-yillarda ular \"Buyuk yurish\" bilan shimolga chekindi. 1937-yilda Yaponiya hujum qilgach, ikki tomon vaqtincha birlashdi.",
        "## Hindistonda kurash",
        "Britaniya urush yillarida Hindistonga o'zini boshqarish huquqini va'da qildi, lekin bermadi. Milliy Kongress partiyasi kurashga rahbarlik qildi. Uning yetakchisi Maxatma Gandi zo'ravonliksiz qarshilik yo'lini taklif qildi: ingliz mollarini olmaslik, idora va maktablarini tark etish.",
        "## \"Tuz yurishi\"",
        "1930-yilda Gandi ingliz tuz monopoliyasiga qarshi dengiz bo'yiga piyoda yurish qildi. Minglab kishi qamaldi, ammo harakat to'xtamadi. 1939-yilda Britaniya hindlardan so'ramasdan Hindistonni urushayotgan davlat deb e'lon qildi. Bu mustaqillik talabini yanada kuchaytirdi.",
    ],
    13: [
        "## Turkiyaning ozodlik urushi",
        "Usmoniylar davlati Birinchi jahon urushida yengildi. 1920-yilgi Sevr shartnomasi Turkiyani bo'lib tashlashni ko'zda tutdi. Xalq general Mustafo Kamol boshchiligida kurashga turdi. 1922-yilda yunon qo'shinlari haydab chiqarildi, sultonlik tugatildi.",
        "## Respublika va islohotlar",
        "1923-yilgi Lozanna shartnomasi Turkiya mustaqilligini tan oldi. 29-oktabrda respublika e'lon qilindi, Mustafo Kamol prezident bo'ldi. Din davlatdan ajratildi, lotin alifbosi joriy qilindi. Ayollarga saylov huquqi berildi. 1934-yilda familiyalar kiritildi va parlament Kamolga \"Otaturk\" — \"turklar otasi\" nomini berdi. Davlat temiryo'l va zavodlarni chet elliklardan sotib oldi.",
        "## Tashqi siyosat",
        "Turkiya qo'shnilari bilan tinch yashashga harakat qildi, 1932-yilda Millatlar Ligasiga kirdi. Ikkinchi jahon urushining deyarli oxirigacha betaraf qoldi.",
        "## Eronda yangi sulola",
        "1921-yilda zobit Rizoxon hokimiyatni egalladi. 1925-yilda u shoh deb e'lon qilindi va Pahlaviylar sulolasiga asos soldi.",
        "## Shoh islohotlari",
        "Rizoshoh yevropacha kiyim, familiyalar va bepul boshlang'ich ta'limni joriy qildi. Tehron universiteti ochildi. Ayollarga o'qish va ishlashga yo'l berildi, chodra taqiqlandi. 1935-yilda mamlakatning rasmiy nomi Eron bo'ldi. Dehqonlar ahvoli esa yaxshilanmadi. Shoh Germaniyaga yaqinlashgani uchun 1941-yil avgustda SSSR va Britaniya Eronga qo'shin kiritdi. Taxt o'g'li Muhammad Rizoga o'tdi.",
    ],
    14: [
        "## Shimoliy Afrika",
        "1922-yilda Misr mustaqil deb tan olindi, 1923-yilda konstitutsiyali monarxiyaga aylandi. Ammo ingliz qo'shinlari Suvaysh kanali atrofida qoldi. Jazoir, Tunis va Marokash Fransiya qo'l ostida edi. U yerda Farhod Abbos, Habib Burg'iba va Abdulkarim ozodlik harakatlariga rahbarlik qildi.",
        "## Liviya",
        "Italiya Liviyaga katta qo'shin kiritdi. Xalq uzoq yillar qarshilik ko'rsatdi. 1931-yilda harakat yetakchisi Umar al-Muxtor qatl etildi va mamlakat Italiya mustamlakasi bo'lib qoldi.",
        "## Tropik Afrika",
        "Sahroyi Kabirdan janubdagi yerlarni Britaniya, Fransiya, Belgiya, Portugaliya va Italiya bo'lib olgan edi. Mustamlakachilar temiryo'l, port va maktablar qurdi, lekin asosan o'z foydasi uchun. Odamlar majburiy mehnatga jalb qilindi. Aholining ko'pchiligi an'anaviy dehqonchilik bilan yashardi, urug' va qabila boshliqlarining obro'si katta edi. 1926-yilda Millatlar Ligasi qullikni qoraladi.",
        "## Siyosiy uyg'onish",
        "Janubiy Afrikada 1912-yilda Afrika Milliy Kongressi tuzilgan edi. U irqiy kamsitishga qarshi kurashdi. Uilyam Dyubua va Markus Garvi panafrikanizm g'oyasini yoydi. Panafrika kongresslari kaltak jazosi va majburiy mehnatni bekor qilishni talab qildi.",
        "## Urush yillari",
        "Ikkinchi jahon urushida Misr va Liviya jang maydoniga aylandi. Yuz minglab afrikalik Britaniya va Fransiya armiyasida jang qildi. Urushdan qaytgan askarlar ozodlik uchun kurashning faol qatnashchilariga aylandi.",
    ],
}

TOPICS = [
    topic(8, "SSSR 1921–1939-yillarda: NEP, industrlashtirish va kollektivlashtirish", TEXT[8], [
        tf("NEP 1921-yilda boshlangan.", "T", "\"Harbiy kommunizm\" o'rniga."),
        tf("Kollektivlashtirish ixtiyoriy va tinch o'tgan.", "F", "Majburan, surgunlar bilan."),
        tf("Molotov–Ribbentrop pakti 1939-yilda imzolangan.", "T", "23-avgustda."),
        tf("SSSR Xalxin-Golda yengilgan.", "F", "Yaponlarni yenggan."),
        mcq("Ochlarga yordam tashkil qilgan norvegiyalik kim?", ["Frityof Nansen", "Amundsen", "Ibsen", "Nobel"], "Mashhur sayyoh."),
        mcq("Birinchi besh yillik qaysi yillar?", ["1928–1932", "1921–1925", "1933–1937", "1938–1942"], "1500 ta korxona qurildi."),
        mcq("Lenin qachon vafot etdi?", ["1924-yil", "1918-yil", "1930-yil", "1953-yil"], "Keyin Stalin kuchaydi."),
        mcq("SSSR Millatlar Ligasiga qachon kirdi?", ["1934-yil", "1920-yil", "1945-yil", "1939-yil"], "1939-yilda chiqarilgan."),
    ], terms=[
        ("Kolxoz", "jamoa dehqon xo'jaligi"),
        ("Besh yillik", "besh yillik xo'jalik rejasi"),
        ("Pakt", "xalqaro shartnoma turi"),
    ], dates=[
        ("1921-yil", "NEP boshlandi"),
        ("1928–1932-yillar", "birinchi besh yillik"),
        ("1939-yil 23-avgust", "Molotov–Ribbentrop pakti"),
    ], people=[
        ("Iosif Stalin", "SSSR rahbari"),
        ("Frityof Nansen", "norvegiyalik sayyoh va insonparvar"),
    ]),

    topic(9, "1918–1939-yillarda Italiya va Ispaniya", TEXT[9], [
        tf("Mussolini 1922-yilda hukumat boshlig'i bo'lgan.", "T", "Rimga yurishdan keyin."),
        tf("Italiya Efiopiyaga qarshi urushda yengilgan.", "F", "Uni bosib olgan."),
        tf("Franko 1939-yilda g'alaba qozongan.", "T", "1-aprelda."),
        tf("SSSR Ispaniyada Frankoga yordam bergan.", "F", "Respublikachilarga."),
        mcq("Ispaniyada fuqarolar urushi qachon boshlandi?", ["1936-yil", "1923-yil", "1931-yil", "1939-yil"], "Iyul oyida."),
        mcq("Italiya 1935-yilda qayerga hujum qildi?", ["Efiopiyaga", "Ispaniyaga", "Polshaga", "Turkiyaga"], "Afrikadagi davlat."),
        mcq("1923-yilda Ispaniyada hokimiyatni kim oldi?", ["Primo de Rivera", "Franko", "Mussolini", "Viktor Emmanuil"], "General."),
        mcq("Kortes nima?", ["Ispaniya parlamenti", "Fashistlar partiyasi", "Qo'shin", "Gazeta"], "Portugaliyada ham shunday atalgan."),
    ], terms=[
        ("Falanga", "ispan fashistlari partiyasi"),
        ("Avtoritarizm", "hokimiyat bir shaxs qo'lida bo'lgan tuzum"),
        ("Protektorat", "kuchli davlatga qaram mamlakat"),
    ], dates=[
        ("1922-yil oktabr", "Rimga yurish"),
        ("1935–1936-yillar", "Italiya–Efiopiya urushi"),
        ("1936–1939-yillar", "Ispaniyada fuqarolar urushi"),
    ], people=[
        ("Benito Mussolini", "Italiya diktatori"),
        ("Fransisko Franko", "Ispaniya diktatori"),
    ]),

    topic(10, "1918–1939-yillarda Lotin Amerikasi mamlakatlari", TEXT[10], [
        tf("Irigoyen Argentina prezidenti bo'lgan.", "T", "Islohotchi rahbar."),
        tf("Inqiroz davrida qahvaga talab oshgan.", "F", "Keskin kamaygan."),
        tf("\"Yaxshi qo'shnichilik\" siyosatini Ruzvelt e'lon qilgan.", "T", "1933-yilda."),
        tf("1920-yillarda aholining hammasi saylovda qatnashgan.", "F", "Ko'pi savodsiz edi va qatnashmagan."),
        mcq("Braziliyada sotilmagan qahva nima qilindi?", ["Yoqildi va dengizga tashlandi", "Bepul tarqatildi", "Yevropaga sovg'a qilindi", "Ekishga berildi"], "Narx tushib ketmasligi uchun."),
        mcq("Irigoyen qachon ag'darildi?", ["1930-yil", "1920-yil", "1939-yil", "1917-yil"], "Harbiy to'ntarish bilan."),
        mcq("\"Lotin Amerikasi\" nomi nimadan olingan?", ["Aholi tillaridan", "Daryo nomidan", "Qabila nomidan", "Sayyoh ismidan"], "Lotin tilidan chiqqan tillar."),
        mcq("Irigoyen nimani joriy qildi?", ["8 soatlik ish kunini", "Qullikni", "Monarxiyani", "Majburiy mehnatni"], "Argentinada."),
    ], terms=[
        ("Plantatsiya", "bitta ekin yetishtiriladigan katta xo'jalik"),
        ("Oligarxiya", "kichik boy guruh hokimiyati"),
        ("Ekspansiya", "boshqa mamlakatlarga ta'sirni yoyish"),
    ], dates=[
        ("1930-yil", "Argentina va Braziliyada to'ntarishlar"),
        ("1933-yil", "\"yaxshi qo'shnichilik\" siyosati"),
    ], people=[
        ("Ipolito Irigoyen", "Argentina prezidenti"),
        ("Jetuliu Vargas", "Braziliya rahbari"),
    ]),

    topic(11, "1918–1939-yillarda Yaponiya", TEXT[11], [
        tf("Manchjou-Go Yaponiya tuzgan qo'g'irchoq davlat edi.", "T", "Manchjuriyada."),
        tf("Yaponiya Xalxin-Golda g'olib chiqqan.", "F", "Yengilgan."),
        tf("Yaponiya 1933-yilda Millatlar Ligasidan chiqqan.", "T", "Manchjuriya masalasi sababli."),
        tf("\"Yosh ofitserlar\" parlament tuzumini himoya qilgan.", "F", "Uni tugatishni talab qilgan."),
        mcq("Yaponiya Xitoyga keng urushni qachon boshladi?", ["1937-yil", "1925-yil", "1941-yil", "1919-yil"], "Yozda."),
        mcq("Antikomintern pakti kim bilan tuzildi?", ["Germaniya", "SSSR", "AQSH", "Xitoy"], "1936-yil."),
        mcq("\"Mitsubisi\" nima edi?", ["Yirik sanoat konserni", "Partiya", "Shahar", "Harbiy reja"], "Og'ir sanoatda ustun bo'lgan."),
        mcq("Sovet-yapon betaraflik pakti qachon imzolandi?", ["1941-yil", "1933-yil", "1945-yil", "1938-yil"], "Aprel oyida."),
    ], terms=[
        ("Militarizatsiya", "iqtisod va jamiyatni urushga bo'ysundirish"),
        ("Konsern", "ko'p korxonani birlashtirgan yirik kompaniya"),
        ("Qo'g'irchoq davlat", "boshqa davlat boshqaradigan soxta davlat"),
    ], dates=[
        ("1931-yil", "Manchjuriya bosib olindi"),
        ("1936-yil", "Antikomintern pakti"),
        ("1937-yil", "Xitoyga qarshi urush"),
    ]),

    topic(12, "1918–1939-yillarda Xitoy va Hindiston", TEXT[12], [
        tf("\"4-may harakati\"ni talabalar boshlagan.", "T", "1919-yil, Pekin."),
        tf("Gandi qurolli qo'zg'olon tarafdori edi.", "F", "Zo'ravonliksiz qarshilik tarafdori."),
        tf("Chan Kayshi Gomindan rahbari bo'lgan.", "T", "Sun Yatsendan keyin."),
        tf("Hindiston 1939-yilda mustaqil davlat edi.", "F", "Britaniya mustamlakasi edi."),
        mcq("Xitoy Sovet Respublikasini kim boshqardi?", ["Mao Szedun", "Chan Kayshi", "Sun Yatsen", "U Peyfu"], "1931-yilda e'lon qilingan."),
        mcq("\"Tuz yurishi\" qachon bo'ldi?", ["1930-yil", "1919-yil", "1947-yil", "1925-yil"], "Gandi boshchiligida."),
        mcq("Gomindanga dastlab kim rahbarlik qildi?", ["Sun Yatsen", "Mao Szedun", "Neru", "Gandi"], "1925-yilda vafot etgan."),
        mcq("Xitoydagi ikki tomonni 1937-yilda nima birlashtirdi?", ["Yaponiya hujumi", "Saylov", "Ocharchilik", "Parij konferensiyasi"], "Vaqtinchalik ittifoq."),
    ], terms=[
        ("Gomindan", "Xitoy Milliy partiyasi"),
        ("Gandizm", "zo'ravonliksiz qarshilik ta'limoti"),
        ("Suverenitet", "davlatning to'liq mustaqilligi"),
    ], dates=[
        ("1919-yil 4-may", "Pekin talabalari namoyishi"),
        ("1926-yil", "Shimolga yurish"),
        ("1930-yil", "\"Tuz yurishi\""),
    ], people=[
        ("Sun Yatsen", "Xitoy inqilobi yetakchisi"),
        ("Chan Kayshi", "Gomindan rahbari"),
        ("Maxatma Gandi", "Hindiston ozodlik harakati yetakchisi"),
    ]),

    topic(13, "1918–1939-yillarda Turkiya va Eron", TEXT[13], [
        tf("Turkiya Respublikasi 1923-yilda e'lon qilingan.", "T", "29-oktabrda."),
        tf("Sevr shartnomasi Turkiyani kuchaytirgan.", "F", "Uni bo'lib tashlashni ko'zlagan."),
        tf("Pahlaviylar sulolasiga Rizoxon asos solgan.", "T", "1925-yilda."),
        tf("Otaturk arab alifbosini saqlab qolgan.", "F", "Lotin alifbosiga o'tkazgan."),
        mcq("\"Otaturk\" nima degani?", ["Turklar otasi", "Buyuk sulton", "G'olib", "Dindor"], "1934-yilda berilgan nom."),
        mcq("Mamlakat nomi qachon rasman Eron bo'ldi?", ["1935-yil", "1921-yil", "1941-yil", "1979-yil"], "Ilgari Fors deyilardi."),
        mcq("1941-yilda Eronga qaysi davlatlar qo'shin kiritdi?", ["SSSR va Britaniya", "AQSH va Xitoy", "Germaniya va Italiya", "Turkiya va Iroq"], "Avgust oyida."),
        mcq("Turkiyaning birinchi prezidenti kim?", ["Mustafo Kamol", "Mexmed VI", "Rizoxon", "Ismet Inyonyu"], "Ozodlik urushi rahbari."),
    ], terms=[
        ("Dunyoviylik", "dinning davlatdan ajratilishi"),
        ("Modernizatsiya", "jamiyatni zamonaviylashtirish"),
        ("Chodra", "ayollar yopinadigan uzun libos"),
    ], dates=[
        ("1920-yil", "Sevr shartnomasi"),
        ("1923-yil 29-oktabr", "Turkiya Respublikasi"),
        ("1925-yil", "Pahlaviylar sulolasi"),
    ], people=[
        ("Mustafo Kamol Otaturk", "Turkiyaning birinchi prezidenti"),
        ("Rizoshoh Pahlaviy", "Eron shohi, 1925–1941"),
    ]),

    topic(14, "1918–1939-yillarda Afrika mamlakatlari", TEXT[14], [
        tf("Misr 1922-yilda mustaqil deb tan olingan.", "T", "Britaniya protektoratni bekor qilgan."),
        tf("Tropik Afrikada ko'pchilik zavodlarda ishlagan.", "F", "An'anaviy dehqonchilik bilan yashagan."),
        tf("Liviya Italiya mustamlakasi bo'lgan.", "T", "Qarshilik 1931-yilda bostirilgan."),
        tf("Afrikaliklar Ikkinchi jahon urushida qatnashmagan.", "F", "Yuz minglab kishi jang qilgan."),
        mcq("Panafrikanizm yetakchisi kim?", ["Uilyam Dyubua", "Umar al-Muxtor", "Habib Burg'iba", "Farhod Abbos"], "Markus Garvi ham."),
        mcq("Habib Burg'iba qaysi mamlakatda kurashgan?", ["Tunisda", "Misrda", "Liviyada", "Kongoda"], "Fransiyaga qarshi."),
        mcq("1926-yilda Millatlar Ligasi nimani qoraladi?", ["Qullikni", "Kasaba uyushmalarini", "Islomni", "Savdoni"], "Maxsus konvensiya."),
        mcq("Afrika Milliy Kongressi qayerda tuzilgan?", ["Janubiy Afrikada", "Misrda", "Marokashda", "Efiopiyada"], "1912-yilda."),
    ], terms=[
        ("Panafrikanizm", "Afrika xalqlarini birlashtirish harakati"),
        ("Missioner", "o'z dinini boshqalarga targ'ib qiluvchi"),
        ("Metropoliya", "mustamlakalarga egalik qiluvchi davlat"),
    ], dates=[
        ("1922-yil", "Misr mustaqilligi"),
        ("1926-yil", "Qullik haqida konvensiya"),
        ("1931-yil", "Liviyada qarshilik bostirildi"),
    ], people=[
        ("Umar al-Muxtor", "Liviya qahramoni"),
        ("Uilyam Dyubua", "panafrikanizm asoschilaridan"),
    ]),
]
