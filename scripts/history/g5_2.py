"""5-sinf «Tarixdan hikoyalar» — II, III, IV boblar (8–16-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_2 import TEXT

CH2 = "II bob. Eng qadimgi davrlarda dunyo xalqlari"
CH3 = "III bob. Kishilik madaniyatining shakllanishi"
CH4 = "IV bob. Qadimgi shaharlar va davlatlar"

T2 = [
    topic(8, "Eng qadimgi odamlar va ularning manzilgohlari", TEXT[8], [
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
    topic(9, "San'atning paydo bo'lishi", TEXT[9], [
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

    topic(10, "Yozuv — insoniyatning buyuk kashfiyoti", TEXT[10], [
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

    topic(11, "\"Avesto\" — ajdodlarimiz yaratgan ilk yozma manba", TEXT[11], [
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

    topic(12, "Muzeylar", TEXT[12], [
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

    topic(13, "Afsona va rivoyatlar", TEXT[13], [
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
    topic(14, "Qadimgi shaharlarning paydo bo'lishi", TEXT[14], [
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

    topic(15, "Dunyoning qadimgi davlatlari", TEXT[15], [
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

    topic(16, "Qadimgi dunyoning yetti mo'jizasi", TEXT[16], [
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
