"""5-sinf «Tarixdan hikoyalar» — II, III, IV boblar (8–16-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CH2 = "II bob. Eng qadimgi davrlarda dunyo xalqlari"
CH3 = "III bob. Kishilik madaniyatining shakllanishi"
CH4 = "IV bob. Qadimgi shaharlar va davlatlar"

T2 = [
    topic(8, "Eng qadimgi odamlar va ularning manzilgohlari", [
        "Inson bir zumda hozirgi qiyofa va aql-idrokka ega bo'lib qolmagan — bu millionlab yillik taraqqiyot natijasi. Olimlar hisobiga ko'ra, Yer yuzida odam bundan 3–2 million yil oldin paydo bo'lgan. Eng qadimgi odamlarning suyak qoldiqlari avval Afrikada, keyin Osiyoda topilgan.",
        "## Tosh asri",
        "Afrikaning Zinji degan hududidan topilgan eng qadimgi odam fanda zinjantrop (\"Zinji odami\") deb ataladi. Birinchi mehnat qurolini yasay olgan ajdodlarimiz \"ishbilarmon odam\" deb nomlangan. U qurolni toshdan yasagan, shuning uchun insoniyat tarixining boshi Tosh asri deb ataladi. Bu davr juda uzoq davom etgan; odamlar to'da-to'da bo'lib yashagan.",
        "## Osiyodagi manzilgohlar va olov",
        "Indoneziyadan topilgan ajdod pitekantrop (Yava odami), Xitoydan topilgani esa sinantrop (Xitoy odami) deb ataladi. Sinantroplar chaqmoqdan yonib ketgan o'rmondagi tabiiy olovni saqlab qolishni o'rgangan — bu insoniyatning eng katta yutuqlaridan biri edi. Sinantropga tengdosh odam qoldiqlari Farg'ona vodiysidagi Selung'ur g'oridan ham topilgan.",
        "## Neandertal va kromanyon odami",
        "Keyingi ajdod — neandertal odam; uning qoldiqlari Germaniyadagi Neandertal vodiysidan topilgan. Yevropa sovib ketgan davrda neandertallar hayvon terisidan kiyim qilgan, go'shtni olovda pishirgan va vafot etganlarni birinchi bo'lib dafn etgan. Bundan 40–14 ming yil oldin yashagan, hozirgi qiyofadagi odam qoldiqlari Fransiyadagi Kromanyon g'oridan topildi. Kromanyonlarni \"aql-idrokli odam\" deb atashadi; shu davrdan odamlar urug'-urug' bo'lib yashay boshlagan. O'zbekistonda ularning zamondoshlari manzilgohlari Samarqanddagi Siyobcha soyi bo'yida va Toshkent viloyatidagi Ko'lbuloqda topilgan.",
        "Ajdodlarimiz avval tabiatdagi tayyor yemaklarni terib yegan, so'ng ovchilikni o'rgangan; o'q-yoy ixtiro qilingach ov yanada rivojlangan. Keyinchalik dehqonchilik, chorvachilik va hunarmandchilik paydo bo'lgan.",
    ], [
        tf("Olimlar fikricha, odam Yer yuzida 3–2 million yil oldin paydo bo'lgan.", "T", "Matnda shu hisob keltirilgan."),
        tf("Neandertal odamning qoldiqlari Fransiyadagi g'ordan topilgan.", "F", "Neandertal — Germaniyadagi Neandertal vodiysidan; Fransiyadagi Kromanyon g'oridan kromanyon odami topilgan."),
        tf("Sinantroplar olovni ishqalash orqali o'zlari yoqishni o'ylab topgan.", "F", "Ular chaqmoqdan yonib ketgan o'rmondagi tabiiy olovni saqlab qolishni o'rgangan."),
        tf("Selung'ur g'oridagi odam tosh qurollar bilan mamont ovlagan.", "N", "Mamont ovi haqida matnda ma'lumot yo'q."),
        mcq("Insoniyat tarixining boshi nima uchun Tosh asri deb ataladi?", ["Birinchi mehnat qurollari toshdan yasalgani uchun", "Odamlar tosh uylarda yashagani uchun", "O'sha davrda yozuv toshga bitilgani uchun", "Toshdan haykallar qurilgani uchun"], "\"Ishbilarmon odam\" ilk qurolini toshdan yasagan."),
        mcq("Pitekantrop qoldiqlari qayerdan topilgan?", ["Indoneziyadan", "Xitoydan", "Germaniyadan", "Afrikadan"], "Pitekantrop — Yava odami, Indoneziyadan topilgan."),
        mcq("Vafot etgan odamlarni birinchi bo'lib dafn qilganlar kim?", ["Neandertallar", "Sinantroplar", "Zinjantroplar", "Pitekantroplar"], "Matnga ko'ra, neandertallar birinchi bo'lib dafn etgan."),
        mcq("O'zbekistonda kromanyonlar zamondoshlari manzilgohi qayerdan topilgan?", ["Samarqanddagi Siyobcha soyi bo'yidan", "Selung'ur g'oridan", "Afrosiyobdan", "Xivadan"], "Siyobcha soyi (Samarqand) va Ko'lbuloq (Toshkent viloyati)."),
    ], terms=[
        ("Zinjantrop", "\"Zinji odami\" — Afrikadan topilgan eng qadimgi odam"),
        ("Pitekantrop", "Yava odami — Indoneziyadan topilgan ajdod"),
        ("Sinantrop", "Xitoy odami; tabiiy olovni saqlashni o'rgangan"),
        ("Kromanyon odami", "hozirgi qiyofadagi \"aql-idrokli odam\""),
        ("Yava", "Indoneziyadagi orollardan biri"),
    ], dates=[
        ("3–2 mln yil oldin", "Yer yuzida odam paydo bo'ldi"),
        ("40–14 ming yil oldin", "Kromanyon odami yashagan davr"),
    ]),
]

T3 = [
    topic(9, "San'atning paydo bo'lishi", [
        "Ajdodlarimiz qoyatoshlarga chizib qoldirgan rasmlar — insoniyatning eng qadimgi san'at namunalari. Ular yozuv paydo bo'lishidan ancha oldin yaratilgani uchun qadimgi davrni o'rganishda juda muhim manba hisoblanadi. Suratlarda odamlarning kundalik hayoti, mashg'ulotlari va odatlari aks etgan; ayniqsa ov manzaralari ko'p uchraydi. Ular qaysi hayvonlar ovlangani va ov qanday o'tkazilgani haqida ma'lumot beradi.",
        "## Mashhur g'orlar",
        "Miloddan avvalgi 15–8-ming yilliklarda qoyatosh suratlarini dastlab kromanyon odamlari yaratgan. Eng mashhurlari Ispaniyadagi Altamira, Fransiyadagi Lasko va Boshqirdistondagi Kapovaya g'orlaridan topilgan. Rassomlar turli moddalar qorishmasidan rangli bo'yoq tayyorlagan, tayoqcha yoki hayvon junidan qilingan mo'yqalam ishlatgan. Shu tufayli suratlar bugungacha deyarli o'zgarmay saqlangan.",
        "## O'zbekistondagi qoyatosh suratlari",
        "O'zbekistonda bu san'at turi juda qadimdan mavjud. Suratlar asosan ikki usulda ishlangan: toshni urib, o'yib chizish (keyinchalik temir asboblar bilan — bu \"nuqtali usul\" deyiladi) va tabiiy bo'yoqlar bilan chizish. Bo'yoqqa cho'p, qamish, suyak va qush pati bilan jilo berilgan. Yurtimizda 100 dan ortiq shunday yodgorlik aniqlangan. Navoiy viloyatidagi Qoratog' tizmasining Sarmishsoy darasida sher, yo'lbars va barslar olishuvi, ovchining gepard yordamida yovvoyi buqani ovlashi tasvirlangan.",
    ], [
        tf("Qoyatosh suratlari yozuv paydo bo'lishidan oldin yaratilgan.", "T", "Shu sababli ular qadimgi davrni o'rganishda muhim manba."),
        tf("Altamira g'ori Fransiyada joylashgan.", "F", "Altamira — Ispaniyada; Fransiyada — Lasko g'ori."),
        tf("O'zbekistonda 100 dan ortiq qoyatosh suratlari yodgorligi aniqlangan.", "T", "Matnda 100 dan ortiq deyilgan."),
        tf("Sarmishsoydagi suratlarni birinchi bo'lib maktab o'quvchilari topgan.", "N", "Kim topgani haqida matnda gap yo'q."),
        mcq("Qoyatosh suratlarini dastlab kimlar yaratgan?", ["Kromanyon odamlari", "Neandertallar", "Sinantroplar", "Qadimgi misrliklar"], "Mil. avv. 15–8-ming yilliklarda kromanyonlar."),
        mcq("Sarmishsoy darasi qaysi viloyatda joylashgan?", ["Navoiy", "Samarqand", "Surxondaryo", "Toshkent"], "Navoiy viloyati, Qoratog' tizmasi."),
        mcq("Temir asbob bilan toshni o'yib surat ishlash usuli qanday ataladi?", ["Nuqtali usul", "Rangtasvir usuli", "Mozaika usuli", "Iyeroglif usuli"], "Fanda bu nuqtali usul deb ataladi."),
        mcq("Kapovaya g'ori qayerda joylashgan?", ["Boshqirdistonda (Ural)", "Ispaniyada", "Fransiyada", "Italiyada"], "Kapovaya — Ural tog'ining Boshqirdiston qismida."),
    ], terms=[
        ("Altamira", "Ispaniyadagi qoyatosh suratlari bilan mashhur g'or"),
        ("Lasko", "Fransiyadagi g'or"),
        ("Kapovaya", "Ural tog'ining Boshqirdiston qismidagi g'or"),
        ("San'at", "yuksak mahorat talab qiladigan ijodiy faoliyat"),
    ], dates=[
        ("Mil. avv. 15–8-ming yilliklar", "Ilk qoyatosh suratlari yaratildi"),
    ]),

    topic(10, "Yozuv — insoniyatning buyuk kashfiyoti", [
        "Yozuv — odamlar o'rtasida aloqa uchun xizmat qiladigan yozma belgilar tizimi. Ilk yozuv belgilari Osiyo va Shimoliy Afrika (Qadimgi Misr) xalqlari tomonidan yaratilgan. Tarix, ilm va kashfiyotlar avlodlarga aynan yozuv orqali yetib kelgan. Olimlar qadimgi yozuvlarni uzoq vaqt o'qiy olmagan: ular harf emas, ma'no bildiruvchi belgilar bo'lgan va bugun hech kim gaplashmaydigan tillarda yozilgan.",
        "## Yozuvning turlari",
        "Eng qadimgisi \"eslatuvchi belgilar\" — masalan, miqdorni turli kattalikdagi toshlar yoki chig'anoqlar bilan ko'rsatish. \"Buyumli yozuv\"da buyum ma'no bildirgan: qo'rg'on rasmi qabrni, non-tuz do'stlikni anglatgan. \"Rasmli yozuv\"da hayvon rasmlari toshga, suyakka, g'or devoriga o'yilgan va biror xabarni ifodalagan. Keyin \"so'z yozuvi\" paydo bo'ldi: Misr va Xitoy iyerogliflari, Shumer mixxati. Lekin ko'p sonli iyerogliflarni yodlash qiyin edi — alifbo kerak bo'ldi.",
        "## Alifboning paydo bo'lishi",
        "\"Alifbo\" — arabcha \"alif\" va \"bo\" harflarining qo'shilishi; u qat'iy tartibda joylashgan harflar majmui. Dunyodagi birinchi harfli yozuvni miloddan avvalgi 2-ming yillik o'rtalarida finikiyaliklar yaratgan. Finikiy alifbosi 22 harfdan iborat bo'lib, o'ngdan chapga yozilgan. Boshqa xalqlar uni o'z tillariga moslashtirgan; lotin va kirill alifbolari ham finikiy yozuvidan kelib chiqqan.",
        "## O'zbekistonda yozuv",
        "Ajdodlarimiz xorazm, so'g'd, urxun-yenisey, arab, kirill va lotin yozuvlaridan foydalangan. Xorazm va so'g'd yozuvlari qariyb ming yil ishlatilgan. So'g'd alifbosi dastlab 23 harfdan iborat bo'lib, o'ngdan chapga yozilgan. Bugun O'zbekistonda lotin yozuviga asoslangan o'zbek alifbosi qo'llaniladi.",
    ], [
        tf("Dunyodagi birinchi alifboni finikiyaliklar yaratgan.", "T", "Mil. avv. 2-ming yillik o'rtalarida."),
        tf("Finikiy alifbosi chapdan o'ngga yozilgan.", "F", "Finikiy yozuvi o'ngdan chapga yozilgan."),
        tf("Kirill alifbosi finikiy yozuvidan kelib chiqqan.", "T", "Lotin ham, kirill ham finikiy yozuvidan kelib chiqqan."),
        tf("So'g'd yozuvi bilan yozilgan eng qadimgi kitob Samarqandda saqlanadi.", "N", "Bunday ma'lumot matnda berilmagan."),
        mcq("Finikiy alifbosida nechta harf bo'lgan?", ["22", "23", "26", "33"], "22 ta harf; so'g'd alifbosida dastlab 23 ta."),
        mcq("\"Buyumli yozuv\"da non-tuz nimani anglatgan?", ["Do'stlikni", "Urushni", "Hosilni", "Qabrni"], "Non-tuz — do'stlik, qo'rg'on rasmi — qabr."),
        mcq("Quyidagilardan qaysi biri \"so'z yozuvi\" namunasi?", ["Shumer mixxati", "Finikiy alifbosi", "Lotin alifbosi", "Eslatuvchi belgilar"], "So'z yozuvi: Misr va Xitoy iyerogliflari, Shumer mixxati."),
        mcq("Nima uchun alifboli yozuv kerak bo'lib qoldi?", ["Ko'p iyerogliflarni yodlash qiyin bo'lgani uchun", "Toshlar tugab qolgani uchun", "Qog'oz ixtiro qilingani uchun", "Rasmlar chiroyli chiqmagani uchun"], "Iyerogliflar ko'p, ularni yodda saqlash og'ir edi."),
    ], terms=[
        ("Yozuv", "odamlar aloqasi uchun xizmat qiladigan yozma belgilar tizimi"),
        ("Alifbo", "tilning yozuvi uchun qat'iy tartibda joylashgan harflar"),
        ("Iyeroglif", "rasmli, belgili yozuv"),
        ("Mixxat", "loy taxtachaga mixga o'xshash belgilar bilan o'yilgan yozuv"),
    ], dates=[
        ("Mil. avv. 2-ming yillik o'rtasi", "Finikiyaliklar birinchi alifboni yaratdi"),
    ]),

    topic(11, "\"Avesto\" — ajdodlarimiz yaratgan ilk yozma manba", [
        "Miloddan avvalgi IX–VIII asrlarda Qadimgi Xorazmda odamlarni ezgulikka chaqiruvchi din — zardushtiylik paydo bo'ldi. Din nomi asoschisi Zardusht ismidan olingan, muqaddas kitobi esa \"Avesto\" deb ataladi. \"Avesto\" so'zi \"qat'iy o'rnatilgan qonun-qoidalar\" degan ma'noni beradi. Unda dunyoni yaratgan xudo Ahuramazda (\"donishmand\", \"yuksak\") deb ulug'lanadi.",
        "## Kitob taqdiri",
        "\"Avesto\" bundan 2700 yil avval Xorazmda yaratilgan. Eron ahamoniylari podshosi Doro III davrida u 12 ming qoramol terisiga tilla bilan yozilib, xazinada saqlangan. Makedoniyalik Aleksandr yurishlari paytida kitobning katta qismi yoqib yuborilgan. Bugun \"Avesto\" O'rta Osiyo, avvalo O'zbekistonning qadimgi tarixi, ajdodlarimizning e'tiqodi va urf-odatlari haqidagi eng qadimgi yozma manba sifatida o'rganiladi.",
        "## Ezgulik va yovuzlik",
        "\"Avesto\"ga ko'ra dunyo ezgulik va yovuzlik kurashiga qurilgan. Barcha yovuzliklarni — o'lim, qahraton qish, zararkunanda hasharotlarni — Axriman yuboradi; Ahuramazda esa hayot, yorug'lik va adolatni himoya qiladi. Oxir-oqibat ezgulik g'alaba qozonadi, buning uchun odam yolg'on gapirmasligi, va'dasiga vafo qilishi va faqat yaxshilik qilishi kerak. Dehqonchilik, g'alla yetishtirish va chorvachilik ulug'langan. Olov, tuproq, suv va havo muqaddas sanalgan: olov — yorug'lik, tuproq — rizq, suv va havo — hayot manbai.",
        "YUNESKO O'zbekiston tashabbusi bilan 1999-yilda \"Avesto\"ning 2700 yilligini nishonlash haqida qaror qabul qildi, bu sana 2001-yilda keng nishonlandi.",
    ], [
        tf("Zardushtiylik Qadimgi Xorazmda paydo bo'lgan.", "T", "Mil. avv. IX–VIII asrlarda Xorazmda."),
        tf("\"Avesto\"da yovuzlik homiysi Ahuramazda deb ataladi.", "F", "Yovuzlik homiysi — Axriman; Ahuramazda ezgulik va yorug'likni himoya qiladi."),
        tf("\"Avesto\"ning katta qismi Aleksandr yurishlari paytida yoqilgan.", "T", "Makedoniyalik Aleksandr bosqini chog'ida."),
        tf("Zardusht \"Avesto\"ni o'z qo'li bilan yozib, uni Samarqandda saqlagan.", "N", "Bu haqda matnda ma'lumot berilmagan."),
        mcq("\"Avesto\" so'zi nimani anglatadi?", ["Qat'iy o'rnatilgan qonun-qoidalar", "Ezgu fikr", "Muqaddas olov", "Donishmand xudo"], "\"Avesto\" — qat'iy o'rnatilgan qonun-qoidalar."),
        mcq("Doro III davrida \"Avesto\" nimaga yozilgan?", ["12 ming qoramol terisiga", "Loy taxtachalarga", "Papirusga", "Tosh lavhalarga"], "12 ming qoramol terisiga tilla bilan yozilgan."),
        mcq("Zardushtiylikda qaysi to'rt unsur muqaddas sanalgan?", ["Olov, tuproq, suv, havo", "Oltin, kumush, mis, temir", "Quyosh, Oy, yulduz, osmon", "Non, tuz, suv, sut"], "Olov, tuproq, suv va havo."),
        mcq("\"Avesto\"ning 2700 yilligi qaysi yili nishonlandi?", ["2001-yilda", "1999-yilda", "1991-yilda", "2011-yilda"], "1999-yilda YUNESKO qaror qabul qilgan, 2001-yilda nishonlangan."),
    ], terms=[
        ("Zardushtiylik", "Xorazmda paydo bo'lgan, ezgulikka chaqiruvchi qadimgi din"),
        ("Ahuramazda", "\"Avesto\"da dunyoni yaratgan, ezgulik xudosi"),
        ("Axriman", "\"Avesto\"da yovuzlik homiysi"),
        ("YUNESKO", "BMTning ta'lim, fan va madaniyat tashkiloti"),
    ], dates=[
        ("Mil. avv. IX–VIII asrlar", "Xorazmda zardushtiylik paydo bo'ldi"),
        ("1999-yil", "YUNESKO \"Avesto\" yubileyi haqida qaror qabul qildi"),
        ("2001-yil", "\"Avesto\"ning 2700 yilligi nishonlandi"),
    ], people=[
        ("Zardusht", "zardushtiylik dinining asoschisi"),
        ("Doro III", "Eron ahamoniylari podshosi"),
    ]),

    topic(12, "Muzeylar", [
        "Muzey — tarixiy yodgorliklarni to'playdigan, saqlaydigan, o'rganadigan va xalqqa namoyish etadigan muassasa. Muzeylar odamlarning qadrli buyumlarni kelajak avlodlarga qoldirish istagidan paydo bo'lgan. Muzeyda to'plangan yodgorliklar kolleksiya, ko'rgazmaga qo'yilgan buyumlar esa eksponat deyiladi.",
        "## Muzey turlari va tarixi",
        "Tarix, adabiyot, san'at, texnika, tibbiyot, hayvonot olami, harbiy qurol-yarog' kabi turli muzeylar bor. Dastlabki muzeylar ibodatxonalarda tashkil etilgan. Yevropada muzeylarning ko'payishi XIV–XVII asrlarga to'g'ri keladi. Eksponatlar katta tarbiyaviy ahamiyatga ham ega.",
        "## Jahonning mashhur muzeylari",
        "Mashhur muzeylar AQSH, Italiya, Fransiya, Buyuk Britaniya, Germaniya va Rossiyada joylashgan: Sankt-Peterburgdagi Ermitaj, Parijdagi Luvr, Londondagi Britaniya muzeyi, Italiyadagi Uffitsi. Luvr binosi 1546-yilda qurilgan va dastlab qirol saroyi bo'lgan; bugun u dunyoning eng katta muzeyi bo'lib, Misr, Yunoniston va Rim san'atining asl nusxalarini saqlaydi.",
        "## O'zbekiston muzeylari",
        "Yurtimizda O'zbekiston tarixi davlat muzeyi, Temuriylar tarixi davlat muzeyi, O'zbekiston san'at muzeyi va boshqalar ishlaydi. Birgina O'zbekiston tarixi davlat muzeyida 250 mingdan ortiq eksponat bor. Temuriylar tarixi davlat muzeyi 1996-yilda qurilgan; uch qavatli binosining balandligi 31 metr. Ko'rgazma zalidagi \"Buyuk Sohibqiron — buyuk bunyodkor\" asari uch qismdan iborat: \"Tug'ilish\", \"Yuksalish\" va \"Faxrlanish\". Unda Amir Temurning \"Rosti-rusti\" (\"To'g'rilik — najot\") shiori oltin harflar bilan yozilgan.",
    ], [
        tf("Dastlabki muzeylar ibodatxonalarda tashkil etilgan.", "T", "Matnda shunday deyilgan."),
        tf("Luvr binosi dastlab muzey sifatida qurilgan.", "F", "U 1546-yilda qurilib, dastlab qirol saroyi bo'lgan."),
        tf("Temuriylar tarixi davlat muzeyi 1996-yilda bunyod etilgan.", "T", "Bino uch qavatli, balandligi 31 metr."),
        tf("Ermitaj muzeyida 3 milliondan ortiq eksponat bor.", "N", "Ermitajdagi eksponatlar soni matnda aytilmagan."),
        mcq("Luvr muzeyi qaysi shaharda joylashgan?", ["Parijda", "Londonda", "Sankt-Peterburgda", "Rimda"], "Luvr — Parijda."),
        mcq("O'zbekiston tarixi davlat muzeyida qancha eksponat bor?", ["250 mingdan ortiq", "25 mingga yaqin", "1 milliondan ortiq", "5 ming"], "250 mingdan ziyod eksponat."),
        mcq("\"Rosti-rusti\" shiori nimani anglatadi?", ["To'g'rilik najotdir", "Kuch adolatdadir", "Ilm — nur", "Vatan muqaddas"], "Amir Temurning shiori: \"To'g'rilik najotdir\"."),
        mcq("Muzeyda ko'rgazmaga qo'yilgan buyum qanday ataladi?", ["Eksponat", "Kolleksiya", "Arxiv", "Manba"], "Eksponat — ko'rgazmadagi buyum; kolleksiya — tartibli to'plam."),
    ], terms=[
        ("Muzey", "yodgorliklarni saqlaydigan va namoyish etadigan muassasa"),
        ("Eksponat", "muzeyda ko'rgazmaga qo'yilgan buyum, rasm yoki hujjat"),
        ("Kolleksiya", "muzeydagi buyumlarning tartibga solingan to'plami"),
    ], dates=[
        ("1546-yil", "Luvr binosi qurildi"),
        ("1996-yil", "Temuriylar tarixi davlat muzeyi bunyod etildi"),
    ]),

    topic(13, "Afsona va rivoyatlar", [
        "Afsona — xalq og'zaki ijodining bir turi. Uning asosida to'qima tasavvur yotadi, lekin voqea go'yo haqiqatda bo'lib o'tgandek hikoya qilinadi va tinglovchi uni shunday qabul qiladi. Afsonalar qisqa va sodda bo'ladi, ertakka o'xshash usulda aytiladi. \"Afsona\" so'zi forschadan olingan bo'lib, \"jodulash\", \"to'qish\", \"uydirma\" degan ma'nolarni beradi.",
        "## O'zbek yurti haqidagi afsona",
        "Xalq orasida shunday afsona bor: Xudo Yer yuzini xalqlarga bo'lib berayotganda o'zbek kechikib kelibdi. Joy qolmagan ekan, shunda Xudo o'zi uchun saqlab qo'ygan ikki daryo oralig'idagi yerni unga beribdi. Bu yer shunchalik serhosil ekanki, kuzda dalada qolgan ketmon dastasi bahorda kurtak chiqarar ekan. Bunday afsonada ham o'ziga xos haqiqat — yurtimiz zaminining unumdorligi aks etgan.",
        "## Rivoyat afsonadan nimasi bilan farq qiladi?",
        "Afsonada mo'jiza, sehr va hayrat bo'ladi. Rivoyatda esa voqea yoki biror inson haqida hikoya qilinadi — ba'zan to'qima qo'shiladi, ba'zan bo'lganicha aytiladi. \"Rivoyat\" arabcha \"hikoya qilmoq\" degani.",
        "## Ona mehri haqidagi rivoyatlar",
        "Bir rivoyatda Quyoshdan uning haroratidan kuchliroq harorat bormi deb so'rashibdi — u ona mehrini aytibdi. O'limdan unga bas keladigan kuch haqida so'rashibdi — u ham ona mehrini aytibdi. Boshqa rivoyatda yurtni yov bosganda bir ona o'z ko'zlaridan voz kechib, ikki farzandining hayotini saqlab qolgan. Bu rivoyatlar onalar farzandini jonidan ortiq ko'rishini ifodalaydi. Ona haqidagi go'zal she'rlarni O'zbekiston Qahramoni, shoir Abdulla Oripov ham yozgan.",
    ], [
        tf("Afsona xalq og'zaki ijodining bir turi.", "T", "Afsona — og'zaki ijod namunasi."),
        tf("\"Rivoyat\" so'zi forschadan olingan.", "F", "\"Rivoyat\" — arabcha (\"hikoya qilmoq\"); forscha so'z — \"afsona\"."),
        tf("Afsonada mo'jiza va sehr bo'lishi uni rivoyatdan ajratadi.", "T", "Matnda farq aynan shunda deyilgan."),
        tf("O'zbek yurti haqidagi afsonani birinchi bo'lib Alisher Navoiy yozib olgan.", "N", "Afsonani kim yozib olgani matnda aytilmagan."),
        mcq("Afsonaga ko'ra, o'zbekka qaysi yer berilgan?", ["Ikki daryo oralig'idagi yer", "Dengiz bo'yidagi yer", "Tog' cho'qqisidagi yer", "Cho'l o'rtasidagi vohalar"], "Xudo o'zi uchun saqlagan ikki daryo oralig'idagi yer."),
        mcq("Rivoyatlarda Quyosh va O'lim qaysi kuchni o'zidan ustun deb aytgan?", ["Ona mehrini", "Ilmni", "Podsho qudratini", "Do'stlikni"], "Har ikkisi ham ona mehrini aytgan."),
        mcq("\"Afsona\" so'zining ma'nosi qaysi javobda to'g'ri berilgan?", ["To'qish, uydirma", "Hikoya qilmoq", "Muqaddas kitob", "Tarixiy hujjat"], "Forscha \"afsona\" — jodulash, to'qish, uydirma."),
        mcq("Ketmon dastasi kurtak chiqargani haqidagi lavha nimani ko'rsatadi?", ["Yerning nihoyatda unumdorligini", "Dehqonlarning dangasaligini", "Qishning qattiqligini", "Ketmonning sifatini"], "Afsonadagi \"haqiqat\" — zaminimiz serhosilligi."),
    ], terms=[
        ("Afsona", "(forscha) to'qima, uydirma; mo'jizali xalq hikoyasi"),
        ("Rivoyat", "(arabcha \"hikoya qilmoq\") voqea yoki inson haqidagi hikoya"),
    ], people=[
        ("Abdulla Oripov", "O'zbekiston Qahramoni, xalq shoiri; ona haqida she'rlar muallifi"),
    ]),
]

T4 = [
    topic(14, "Qadimgi shaharlarning paydo bo'lishi", [
        "Shahar — odamlar yashaydigan yirik, obod manzilgoh. Shaharlar hunarmandchilik va savdo rivojlanishi bilan paydo bo'lgan: hunarmand va savdogarlar to'plangan joylar gavjumlashib, asta-sekin shaharga aylangan. Dunyodagi ilk shaharlar miloddan avvalgi 4-ming yillikda Misrda, keyin Mesopotamiya, Markaziy Osiyo, Hindiston va Xitoyda paydo bo'lgan. Vaqt o'tib shaharlar ilm-fan markaziga ham aylangan.",
        "## Memfis",
        "Eng qadimgi shaharlardan biri — Misrni yagona davlatga birlashtirgan podsho Menes qurgan Memfis. U Misr poytaxti, yirik madaniyat va hunarmandchilik markazi edi. Misr hukmdorlari — fir'avnlar o'z qudratini ko'rsatish uchun piramida shaklidagi ulkan maqbaralar qurdirgan. Ular yonida balandligi 20 metrdan ortiq sfinks qad rostlagan; odamlarda qo'rquv uyg'otgani uchun uni \"dahshat otasi\" deyishgan.",
        "## Bobil",
        "Bobil shahri hozirgi Iroq hududida joylashgan; nomi \"Xudoning darvozasi\" degani. U Bobil davlatining poytaxti bo'lgan va podsho Xammurapi davrida Osiyoning eng mashhur shahriga aylangan. Navuxodonosor II davrida shahar markazida yetti qavatli, 90 metrli ibodatxona minorasi qurilgan. Keyin Bobilni eronliklar, so'ng makedoniyalik Aleksandr bosib olgan.",
        "## Afina va Rim",
        "Afina shahri bilim va donolik ma'budasi Afina nomi bilan atalgan va Yevropaning eng rivojlangan shahriga aylangan; bugun u Gretsiya poytaxti. Rim shahriga miloddan avvalgi 753-yilda asos solingan. Rimga tog'lardan quvurlar orqali buloq suvi keltirilgan, ibodatxona, saroy va haykallar qurilgan. Bugun Rim — Italiya poytaxti.",
    ], [
        tf("Shaharlarning paydo bo'lishi hunarmandchilik va savdo bilan bog'liq.", "T", "Hunarmand va savdogarlar manzillari shaharga aylangan."),
        tf("Memfis shahrini podsho Xammurapi qurgan.", "F", "Memfisni Misrni birlashtirgan podsho Menes qurgan; Xammurapi — Bobil podshosi."),
        tf("Rim shahriga miloddan avvalgi 753-yilda asos solingan.", "T", "Manbalarda shunday qayd etilgan."),
        tf("Afina shahrida birinchi Olimpiya o'yinlari o'tkazilgan.", "N", "Bu haqda bu mavzuda ma'lumot berilmagan."),
        mcq("\"Bobil\" so'zi nimani anglatadi?", ["Xudoning darvozasi", "Ikki daryo oralig'i", "Dahshat otasi", "Ulug' uy"], "Bobil — \"Xudoning darvozasi\"."),
        mcq("Sfinks nima uchun \"dahshat otasi\" deb atalgan?", ["Odamlarda qattiq qo'rquv uyg'otgani uchun", "Urushda g'alaba qozongani uchun", "Fir'avnning otasi bo'lgani uchun", "Qum bo'roniga sabab bo'lgani uchun"], "Ulkan sfinks odamlarni qo'rqitgan."),
        mcq("Bobildagi 90 metrli ibodatxona minorasi kimning davrida qurilgan?", ["Navuxodonosor II", "Xammurapi", "Menes", "Aleksandr"], "Navuxodonosor II hukmronligi davrida."),
        mcq("Dunyodagi ilk shaharlar qayerda paydo bo'lgan?", ["Misrda", "Rimda", "Afinada", "Xitoyda"], "Mil. avv. 4-ming yillikda Misrda."),
    ], terms=[
        ("Shahar", "odamlar yashaydigan yirik, obod manzilgoh"),
        ("Fir'avn", "(\"Ulug' uy\") Misr podsholarining unvoni"),
        ("Sfinks", "sher gavdali, odam boshli afsonaviy jonzot haykali"),
        ("Ma'buda", "ayol qiyofasida tasavvur qilingan xudo"),
    ], dates=[
        ("Mil. avv. 4-ming yillik", "Misrda ilk shaharlar paydo bo'ldi"),
        ("Mil. avv. 753-yil", "Rim shahriga asos solindi"),
    ], people=[
        ("Menes", "Misrni birlashtirgan podsho, Memfis asoschisi"),
        ("Xammurapi", "Bobil podshosi"),
        ("Navuxodonosor II", "Bobil podshosi, ulkan minora qurdirgan"),
    ]),

    topic(15, "Dunyoning qadimgi davlatlari", [
        "Davlat — ma'lum hududdagi jamiyatni qonun kuchi bilan boshqaradigan tashkilot. Qonun esa davlat belgilagan va hamma bo'ysunishi shart bo'lgan tartib-qoidalar. Ilk davlatlar miloddan avvalgi 4-ming yillik boshlarida Misrda kichik shahar-davlatlar ko'rinishida paydo bo'lgan. Keyin ular ikkita katta davlatga, so'ng yagona davlatga birlashib, poytaxt Memfis bo'lgan. Ichki urushlar Misrni zaiflashtirdi va uni ketma-ket Eron, Aleksandr, so'ng Rim bosib oldi.",
        "## Mesopotamiya",
        "Frot va Dajla daryolari oralig'i Mesopotamiya (\"ikki daryo oralig'i\") deyiladi. Bu yerlar juda unumdor bo'lgani uchun odamlar ko'plab manzilgohlar qurgan. Bu yerda Bobil davlati tashkil topdi va podsho Xammurapi davrida eng qudratli davlatga aylandi.",
        "## Xitoy va Hindiston",
        "Miloddan avvalgi 2-ming yillikda Xitoyning Xuanxe daryosi bo'yida ilk davlatlar paydo bo'ldi. Miloddan avvalgi III asrda Sin davlati hukmdori Sin Shi Xuandi Xitoyni birlashtirdi. Xitoyda astronomiya, tibbiyot, geografiya va dehqonchilik rivojlangan; choy yetishtirish va kompasni birinchi bo'lib xitoyliklar boshlagan. Xitoy tarixini o'rganishda Sima Syanning \"Tarixiy yilnomalar\" kitobi qimmatli manba. Hindistonda ilk davlatlar miloddan avvalgi 1-ming yillikda paydo bo'ldi, miloddan avvalgi III asrda podsho Ashoka mamlakatni birlashtirdi. Hindlar \"0\"dan boshlanadigan o'nta raqamni kashf etgan — shu tufayli istalgan sonni yozish mumkin bo'ldi.",
        "## O'zbekiston hududidagi davlatlar",
        "Yurtimizdagi eng qadimgi davlatlar — Xorazm va Baqtriya. Qadimgi Xorazm qariyb uch ming yillik tarixga ega, poytaxti Ko'zaliqir shahri bo'lgan. Baqtriya hozirgi O'zbekiston janubida joylashgan, poytaxti Baqtra; u oltin va la'lga boy bo'lib, la'l buyumlari Xitoy, Hindiston va Misrda sotilgan.",
    ], [
        tf("Ilk davlatlar Misrda kichik shahar-davlatlar ko'rinishida paydo bo'lgan.", "T", "Mil. avv. 4-ming yillik boshlarida."),
        tf("Xitoyni yagona davlatga podsho Ashoka birlashtirgan.", "F", "Xitoyni — Sin Shi Xuandi; Ashoka Hindistonni birlashtirgan."),
        tf("Kompasni birinchi bo'lib xitoyliklar ixtiro qilgan.", "T", "Matnda shunday deyilgan."),
        tf("Baqtriya qo'shini Xorazmni bosib olgan.", "N", "Xorazm va Baqtriya o'rtasidagi urush haqida matnda gap yo'q."),
        mcq("Mesopotamiya qaysi daryolar oralig'ida joylashgan?", ["Frot va Dajla", "Nil va Frot", "Xuanxe va Yanszi", "Amudaryo va Sirdaryo"], "Frot va Dajla oralig'i."),
        mcq("Qadimgi Xorazmning poytaxti qaysi shahar bo'lgan?", ["Ko'zaliqir", "Baqtra", "Marokanda", "Memfis"], "Matnga ko'ra, Ko'zaliqir."),
        mcq("Hindlarning dunyoga eng katta xizmati qaysi?", ["\"0\" bilan boshlanadigan o'nta raqam", "Kompas", "Choy yetishtirish", "Mixxat"], "Hindlar nol bilan o'nta raqamni kashf etgan."),
        mcq("\"Tarixiy yilnomalar\" kitobining muallifi kim?", ["Sima Syan", "Sin Shi Xuandi", "Ashoka", "Xammurapi"], "Xitoy tarixchisi Sima Syan."),
    ], terms=[
        ("Davlat", "hududdagi jamiyatni qonun kuchi bilan boshqaradigan tashkilot"),
        ("Qonun", "davlat belgilagan, hamma bo'ysunishi shart bo'lgan qoidalar"),
        ("Mesopotamiya", "Frot va Dajla daryolari oralig'i"),
        ("Astronomiya", "osmon jismlarini o'rganadigan fan"),
    ], dates=[
        ("Mil. avv. 4-ming yillik boshi", "Misrda ilk davlatlar"),
        ("Mil. avv. 2-ming yillik", "Xitoyda ilk davlatlar"),
        ("Mil. avv. III asr", "Sin Shi Xuandi Xitoyni, Ashoka Hindistonni birlashtirdi"),
    ], people=[
        ("Sin Shi Xuandi", "Xitoyni yagona davlatga birlashtirgan hukmdor"),
        ("Ashoka", "Hindistonni birlashtirgan podsho"),
        ("Sima Syan", "Xitoy tarixchisi, \"Tarixiy yilnomalar\" muallifi"),
    ]),

    topic(16, "Qadimgi dunyoning yetti mo'jizasi", [
        "Qadimgi mualliflar O'rtayer dengizi atrofida qurilgan va o'zining ulug'vorligi, go'zalligi bilan odamlarni hayratga solgan yettita inshootni \"Qadimgi dunyoning yetti mo'jizasi\" deb yozib qoldirgan. Ulardan bugungacha faqat Misr ehromlari saqlanib qolgan.",
        "## Misr ehromlari",
        "Fir'avnning mumiyolangan jasadi sarkofagga solinib, toshdan qurilgan maqbara — ehromga qo'yilgan. Fir'avnlar ehromlarni tirikligidayoq qurdirgan. Eng kattasini fir'avn Xufu (yunonlar uni Xeops deyishgan) qurdirgan: unga 2,5 million tosh ishlatilgan, eng kichik toshning og'irligi 2,5 tonna. Toshlar bir-biriga shunchalik zich yotqizilganki, oralarida tirqish qolmagan.",
        "## Semiramida osma bog'lari",
        "Bu bog'ni miloddan avvalgi VIII asrda Ossuriya malikasi Semiramida (asl ismi Shammuramat) barpo ettirgan. Bog' ustunlar ko'tarib turgan supalar ustiga qurilgan, unga gul va daraxtlar ekilgan; qavatlarga zinapoyalar orqali chiqilgan, suvni har kuni qullar tashigan. Keyin uni Bobil podshosi Navuxodonosor II vayron qilgan.",
        "## Zevs haykali va Artemida ibodatxonasi",
        "Yunonlar xudolar Olimp tog'ida yashaydi deb ishongan; Zevs xudolarning oliysi bo'lgan va uning sharafiga har 4 yilda Olimpiya o'yinlari o'tkazilgan. Taxtda o'tirgan, fil suyagi va oltindan ishlangan Zevs haykalining balandligi 12 metr edi. Efes shahrida (hozirgi Turkiya) ov va hosildorlik ma'budasi Artemida sharafiga ulug'vor ibodatxona qurilgan.",
        "## Gelios haykali, Aleksandriya mayog'i, Galikarnas maqbarasi",
        "Rodos orolida shahar bir yillik qamaldan qutulgani sharafiga Quyosh xudosi Geliosning misdan, 35 metrli haykali qurilgan; haykaltarosh Xaros unga 12 yil sarflagan. Miloddan avvalgi 283-yilda kemalarga yo'l ko'rsatish uchun 120 metrli Aleksandriya mayog'i qurildi, uning tepasida kechasi olov yonib turgan. Galikarnasdagi maqbara miloddan avvalgi 353-yilda vafot etgan hukmdor Mavsol xotirasiga qurilgan va mil. avv. 334-yilda Aleksandr tomonidan vayron qilingan.",
    ], [
        tf("Yetti mo'jizadan bugungacha faqat Misr ehromlari saqlangan.", "T", "Qolganlari vayron bo'lgan."),
        tf("Osma bog'larni Bobil podshosi Navuxodonosor II barpo etgan.", "F", "Bog'ni Ossuriya malikasi Semiramida qurdirgan; Navuxodonosor II uni vayron qilgan."),
        tf("Aleksandriya mayog'ining balandligi 120 metr bo'lgan.", "T", "Tepasida Poseydonning haykali o'rnatilgan."),
        tf("Zevs haykalini Rodos aholisi qurgan.", "N", "Zevs haykalining ustasi kimligi matnda aytilmagan; Rodosliklar Gelios haykalini qurgan."),
        mcq("Eng katta ehromni qaysi fir'avn qurdirgan?", ["Xufu (Xeops)", "Menes", "Mavsol", "Navuxodonosor"], "Eng ulkan ehrom — fir'avn Xufuniki."),
        mcq("Xufu ehromiga taxminan nechta tosh ishlatilgan?", ["2,5 million", "250 ming", "25 million", "12 ming"], "2 million 500 ming tosh."),
        mcq("Gelios haykali qayerda qurilgan?", ["Rodos orolida", "Efes shahrida", "Aleksandriyada", "Galikarnasda"], "Rodos — O'rtayer dengizidagi orol."),
        mcq("Galikarnas maqbarasi kimning xotirasiga qurilgan?", ["Hukmdor Mavsol", "Fir'avn Xufu", "Malika Semiramida", "Makedoniyalik Aleksandr"], "Mil. avv. 353-yilda vafot etgan Mavsol xotirasiga."),
    ], terms=[
        ("Ehrom", "fir'avnlar uchun qurilgan piramida shaklidagi tosh maqbara"),
        ("Sarkofag", "fir'avn jasadi solingan tobut"),
        ("Mayoq", "kemalarga yo'l ko'rsatadigan qirg'oqdagi minora"),
        ("Maqbara", "qabr ustiga qurilgan bino"),
    ], dates=[
        ("Mil. avv. VIII asr", "Semiramida osma bog'lari barpo etildi"),
        ("Mil. avv. 283-yil", "Aleksandriya mayog'i qurildi"),
        ("Mil. avv. 334-yil", "Galikarnas maqbarasi vayron qilindi"),
    ], people=[
        ("Xufu (Xeops)", "eng katta ehromni qurdirgan fir'avn"),
        ("Semiramida", "Ossuriya malikasi, osma bog'lar asoschisi"),
        ("Xaros", "Gelios haykalini yasagan haykaltarosh"),
    ]),
]

CHAPTERS = [(CH2, T2), (CH3, T3), (CH4, T4)]
