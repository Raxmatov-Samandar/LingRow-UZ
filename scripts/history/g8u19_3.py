"""8-sinf «O'zbekiston tarixi» (2019) — 9–12-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: Yermakning halok bo'lishi manbalarda 1584 yoki 1585-yil deb beriladi — "1580-yillar o'rtasida";
darslikdagi "1572-yilda Rossiya sulton talabini qondirdi" degan da'vo tasdiqlanmagani uchun olib tashlandi;
"dunyodagi" kabi baholar kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Buxoro xonligi va Buxoro amirligi"

TEXT = {
    9: [
        "## Hudud va aholi",
        "Buxoro xonligining chegaralari doim bir xil bo'lmagan. Shayboniyxon davrida davlatga Xorazm va Xuroson ham kirgan, uning o'limidan keyin Xorazm ajralib, Xurosonning katta qismini safaviylar egallagan. Abdullaxon II ularni qisqa muddatga qaytargan. XVI asr boshida Shayboniyxon yurishlari bilan Movarounnahr va Xorazmga 500–600 ming Dashti Qipchoq o'zbeklari kirib kelgan. Manbalarda xonlik aholisi \"turk-chig'atoy\", ko'chib kelgan o'zbeklar va tojiklardan iborat deb ko'rsatilgan.",
        "## Markaziy boshqaruv",
        "Xonlik viloyat va tumanlarga bo'lingan. Oliy davlat idorasi temuriylardagidek dargoh, ijro hokimiyati devon deb atalgan; devonni moliya va xo'jalikni ham boshqargan devonbegi boshqargan. Otaliq viloyatlarga yuborilgan shahzodalarga ustoz va nazoratchi bo'lgan. Parvonachi xon farmonlarini ijrochilarga yetkazgan, dodxoh arizalarni qabul qilib, adolat qaror topishini kuzatgan. Ko'kaldosh xon siyosatiga fuqarolar munosabatini o'rganib, bugungi tushuncha bilan aytganda xavfsizlik xizmati vazifasini bajargan. Eshikog'aboshi saroy xavfsizligi va tartibiga, shayxulislom shariat qonunlari ijrosiga, qozikalon sudlovga, muhtasib (rais) jamoat tartibi, bozordagi narx va tarozilarga javob bergan. Naqib xonning ishonchli maslahatchisi bo'lib, elchilik ham qilgan.",
        "## Taxt vorisligi va mahalliy boshqaruv",
        "Dastlab taxt otadan o'g'ilga emas, sulolaning eng katta yoshli vakiliga o'tgan: shuning uchun Shayboniyxondan keyin amakisi Ko'chkunchixon xon bo'lgan. XVI asrning 40-yillaridan bu an'ana buzilib, taxt otadan bolaga o'ta boshladi. Viloyatlarni sulola vakillaridan tayinlangan hokimlar, keyinroq qudratli qabila amirlari boshqardi. Tumanlarni tuman hokimi, eng quyi bo'g'in — bir necha qishloqdan iborat amlokni amlokdor boshqargan; uning yonida mirzo (kotib), mirob (suv taqsimlovchi), amin (soliq yig'uvchi) va oqsoqollar bo'lgan.",
        "## Ashtarxoniylar davridagi o'zgarishlar",
        "Ashtarxoniylar davrida otaliq mavqei devonbegiga tenglashtirilib, asta-sekin \"amirlar amiri\"ga aylandi. Qurilish, qal'a devorlarini ta'mirlash va obodonchilikni boshqaradigan saroy qutvoli lavozimi joriy etildi. Devonlar tizimi deyarli barbod bo'lib, hokimiyat dargohda to'plandi; viloyatlarda esa butun hokimiyat hokimlar va ularni qo'llab-quvvatlagan mahalliy kuchlar qo'liga o'tdi. Bu markaziy hokimiyatni amalda yo'qqa chiqardi.",
    ],
    10: [
        "## Qo'shin tuzilishi",
        "Shayboniylar o'z davriga yarasha kuchli qo'shin tuzgan. Qo'shin otliq va piyodalardan iborat bo'lib, qalb (markaz), o'ng qanot — barong'or, chap qanot — javong'or, orqa qism — hirovul, shuningdek, ilg'or, manglay (avangard), qorovul kabi qismlarga bo'lingan. Yurishda eng oldinda yo'l xavfsizligi va pistirmalarni tekshiradigan ilg'or, undan keyin qalbni kutilmagan hujumdan saqlovchi manglay borgan. Katta va kichik g'ullar xon va sarkardalarni qo'riqlagan, chanoh qanotlarni himoya qilgan. Choparlar buyruqlarni yetkazgan, tug'chilar bayroqni qo'riqlagan, xabargirilar razvedka bilan, zabongirilar asir olib kelish bilan shug'ullangan. Yurish paytida xon uchun rasmiy qabul joyi — borgoh tikilgan.",
        "## Harbiy mansablar",
        "Xon qo'shinning oliy bosh qo'mondoni bo'lgan, qanotlar va qalbga shayboniy sultonlar qo'mondonlik qilgan. Masalan, 1512-yilgi G'ijduvon jangida qalbni Ubaydullo Sulton, o'ng qanotni Shayboniyxonning o'g'li Muhammad Temur, chap qanotni Ko'chkunchixonning o'g'li Abu Said boshqargan. Tavochi askar yig'ish va ta'minot bilan, jevachi qurol-yarog' bilan shug'ullangan. Yasovul maxsus topshiriqlarni bajargan, qurchi xonni qo'riqlagan, yalovbardor davlat bayrog'ini ko'tarib yurgan, qo'rxona boshlig'i qurolsozlik ustaxonasini boshqargan. Askarlar o'nboshi, ellikboshi, yuzboshi va mingboshilarga bo'ysungan.",
        "## Qurol-yarog'",
        "Asosiy qurol o'q-yoy edi; o'q solinadigan moslama sadoq deb atalgan. Nayza, bolta, qilich, qalqon, cho'qmor ham ishlatilgan, sovut va dubulg'a himoya vositasi bo'lgan. XVI asr o'rtalaridan miltiq (to'fang) doimiy qo'llanila boshladi; miltiqli askarlar tofandoz deb atalgan. Avval mis stvolli to'fanglar bo'lgan, keyin Usmonlilarning temir stvollilari kirib keldi, ammo XVII asrda ham otliq uchun o'q-yoy asosiy qurol bo'lib qoldi. Otlarni o'qdan kejim degan yopinchiq himoya qilgan. Qal'a qamalida naftandoz (yonuvchi neft otuvchi) va manjaniq (tosh otuvchi) ishlatilgan, zambaraklar ham bo'lgan. Ashtarxoniylar davrida iqtisodiy tanazzul tufayli xonlik muntazam qo'shin saqlay olmadi.",
    ],
    11: [
        "## Yer egaligi shakllari",
        "Shayboniylar temuriylar davrida shakllangan munosabatlarni saqlab qoldi. Barcha yer davlatniki hisoblanib, \"mamlakai podshoh\" deb atalgan; xon uni mulki xos, mulki xolis, mulk va vaqf yerlari shaklida taqsimlagan. Mulki xos xonning shaxsiy yeri bo'lib, daromadi uning xarajatlari va xayriyaga sarflangan. Mulki xolis davlatdan yer sotib olish orqali vujudga kelgan: xaridor yerning 2/3 qismini davlatga qoldirib, 1/3 qismiga soliqsiz egalik qilgan. Mulk yerlar suyurg'ol va tanho shaklida berilgan.",
        "## Suyurg'ol va tanho",
        "Shayboniyxon temuriylar va ularning amaldorlari yerlarini musodara qilib, sulola vakillariga bo'lib berdi. Suyurg'ol dastlab egalarini itoatda tutish vositasi edi — xon itoatsizni bu huquqdan mahrum qila olardi. Keyinroq u meros bo'lib o'tadigan bo'ldi. 1512-yildan keyin viloyatlarni Jonibek Sulton taqsimladi: Samarqand Ko'chkunchixonga, Toshkent Suyunchxo'jaga, Buxoro Ubaydulla Sultonga, Miyonqol uning o'ziga tegdi. Bu sulola hukmronligini ta'minladi, ammo vaqt o'tib suyurg'ol egalari markazdan mustaqil bo'lishga intildi. Ilgarigi iqto o'rnida tanho joriy etildi: u davlat va harbiy xizmatchilarga xizmati evaziga berilgan, ichiga tegirmon va moyjuvoz daromadi ham kirgan, ammo xususiy mulk hisoblanmagan — tanhodor xizmatdan ketsa, yer boshqasiga o'tgan. Vaqf yerlari ham ko'payib, xazina daromadi kamaydi.",
        "## Pul islohotlari va sug'orish",
        "Shayboniyxon 1507-yilda pul islohoti o'tkazdi: turli vazndagi tangalar o'rniga 5,2 grammli bir xil kumush va mis tangalar zarb etildi; yangi kumush tanga 24 mis tangaga teng bo'ldi (temuriylarda 4,8 grammli kumush tanga 6 mis tangaga teng edi). Abdullaxon II kumush narxi oshganini hisobga olib, yangi kumush tangani 30, eskisini 27 mis tangaga tenglashtirdi, sifatli oltin tanga zarb ettirdi; bu kumushning chetga chiqib ketishini to'xtatdi va savdoni rivojlantirdi. Qochib ketgan dehqonlar yerlariga qaytarildi. Kesh viloyatida o'ndan ortiq kanal qazildi, Zarafshonda suv ayirg'ichlar qurildi. Nurota yaqinida Abdullaxon bandi to'g'oni barpo etilib, unda 1 million 200 ming kub metr suv to'plangan. 1577-yilda Buxoroda usti yopiq bozor — Abdullaxon timi qurildi; karvonsaroy va sardobalar ham ko'paydi.",
        "## Soliqlar",
        "Asosiy soliq — xiroj bo'lib, hosilning 30–40 foizini tashkil etgan. Davlat va qo'shin xarajatlari uchun ixrojot, mol-mulkdan zakot, hukmdor uchun zobitona, harbiy soliq madadi lashkar olingan; zarurat bo'lsa favqulodda soliqlar va hatto jon boshi solig'i jizya solingan. Aholi yasoq deb atalgan mehnat majburiyatini ham bajargan: kanal va zovur qazish, yo'l va ko'prik qurish, yem-xashak tayyorlash. Urush yillarida soliqlar bir necha yil oldindan undirilgan.",
    ],
    12: [
        "## Rossiya bilan munosabatlar (XVI asr)",
        "Ivan IV (Grozniy) davrida Rossiya 1552-yilda Qozon, 1556-yilda Ashtarxon xonliklarini bosib olib, Volga savdo yo'lini nazoratga oldi. Buxoro savdogarlari uchun Volga bo'yidagi bozorlar qulay edi, tatar va boshqirdlar bilan til va din yaqinligi ham yordam berdi. 1557–1558-yillarda Buxorodan Moskvaga elchi yuborildi. Rossiya ham o'z mollarini sotish va O'rta Osiyo orqali Hindistonga yo'l topishdan manfaatdor edi. 1558-yilda ingliz \"Moskva kompaniyasi\"ning vakili Antoniy Jenkinson Buxoroga keldi. Ashtarxon orqali haj yo'li masalasi Buxoro va Usmonlilarni yaqinlashtirdi; 1569-yilda Usmonlilar Ashtarxonga qilgan yurish muvaffaqiyatsiz tugadi.",
        "## Sibir masalasi",
        "Janubi-g'arbiy Sibir ilgari Shaybon ulusi tarkibida bo'lgan. 1563-yilda Abdullaxon II yordamida shayboniy Ko'chimxon Sibir xonligi taxtini egalladi. 1581-yilda Rossiya Yermak boshchiligida qo'shin yubordi; Yermak avval g'alaba qozongan bo'lsa ham, 1580-yillar o'rtasida halok bo'ldi. Ichki urushlar bilan band Abdullaxon II Ko'chimxonga harbiy yordam bera olmadi, faqat maktubida ichki nizolarni tugatishni maslahat berdi. 1598-yilda rus qo'shini hal qiluvchi g'alabaga erishdi va Buxoroning Sibirdagi siyosiy ta'siri tugadi, savdo esa davom etdi.",
        "## XVII–XVIII asrlar",
        "XVII asrda Rossiya kuchli davlatga aylanib, 1620–1675-yillarda xonliklarga to'rt marta elchi yubordi; savdo ayirboshlash 100 ming rublga yetdi. 1620-yilgi elchi I. D. Xoxlov savdodan tashqari xonlikning qo'shini, xazinasi va Xiva bilan munosabatlarini o'rganishi kerak edi. XVIII asrda Rossiya boj to'lovlarini oshirib, kamsituvchi siyosat yurita boshladi, O'rta Osiyo oltinlariga qiziqdi. Pyotr I 1718-yilda Irtish bo'yida Semipalatinsk qal'asini qurdirdi. Abulfayzxonning iltimosiga javoban 1721-yilda elchi Florio Beneveni yuborildi; u 3,5 yil Buxoroda yo'llar, oltin konlari, qal'alar va qo'shin haqida ma'lumot to'pladi va 1725-yilda qaytdi.",
        "## Eron va Hindiston bilan munosabatlar",
        "Buxoro va Eron manfaatlari Xurosonda to'qnashdi — u Buxoro, Eron va Hindiston yo'lidagi darvoza edi. Shayboniyxon, Ubaydullaxon va Abdullaxon II davrida ustunlik shayboniylarda bo'lib, Abdullaxon II Marv, Nishopur, Mashhadni egalladi va Usmonlilar bilan ittifoq tuzishga urindi. Ammo oxir-oqibat Eron Xurosonni ajratib oldi, 1740-yilda esa Buxoro xonligini o'ziga qaram qildi. Boburiylar bilan aloqalar Ko'chkunchixon va Bobur davrida boshlandi: Buxoro elchisi Boburga mayiz, o'rik va 200 ta ot keltirgan. Abdullaxon II Akbarshohga safaviylarga qarshi birga harakat qilishni va Eronni bo'lib olishni taklif qilgan, ammo Akbar rozi bo'lmagan.",
    ],
}

TOPICS = [
    topic(9, "Buxoro xonligida davlat boshqaruvi", TEXT[9], [
        tf("Shayboniylar davrida ijro hokimiyati devon deb atalgan.", "T", "Unga devonbegi rahbarlik qilgan."),
        tf("Dastlab taxt sulolaning eng katta yoshli vakiliga o'tgan.", "T", "Shu sababli Ko'chkunchixon xon bo'lgan."),
        tf("Amlok xonlikdagi eng yirik ma'muriy birlik bo'lgan.", "F", "Amlok eng quyi bo'g'in — bir necha qishloqdan iborat."),
        tf("Ashtarxoniylar davrida devonlar tizimi kuchaygan.", "F", "Devonlar tizimi deyarli barbod bo'lgan."),
        mcq("Bozordagi narx va tarozilar to'g'riligini kim nazorat qilgan?", ["Muhtasib", "Parvonachi", "Dodxoh", "Mehtar"], "Muhtasib (rais)."),
        mcq("Xon farmonlarini ijrochilarga kim yetkazgan?", ["Parvonachi", "Ko'kaldosh", "Naqib", "Qozikalon"], "Parvonachi."),
        mcq("Amlokda soliq yig'uvchi qanday atalgan?", ["Amin", "Mirob", "Mirzo", "Oqsoqol"], "Mirob — suv taqsimlovchi, mirzo — kotib."),
        mcq("Ashtarxoniylar davrida qurilish va obodonchilikni boshqaruvchi lavozim qaysi?", ["Saroy qutvoli", "Eshikog'aboshi", "Devonbegi", "Shayxulislom"], "Yangi joriy etilgan lavozim."),
    ], terms=[
        ("Dargoh", "oliy davlat idorasi"),
        ("Devonbegi", "bosh vazir"),
        ("Otaliq", "shahzodaga ustoz va nazoratchi"),
        ("Amlok", "bir necha qishloqdan iborat boshqaruv birligi"),
    ], dates=[
        ("XVI asr boshi", "500–600 ming o'zbek ko'chib keldi"),
        ("XVI asr 40-yillari", "taxt otadan bolaga o'ta boshladi"),
    ], people=[
        ("Ko'chkunchixon", "yoshi katta bo'lgani uchun xon bo'lgan"),
        ("Suyunchxo'ja", "valiahd etib tayinlangan"),
    ]),

    topic(10, "Buxoro xonligi qo'shini", TEXT[10], [
        tf("Shayboniylar qo'shinida asosiy qurol o'q-yoy bo'lgan.", "T", "XVII asrda ham otliq uchun asosiy qurol edi."),
        tf("Barong'or — qo'shinning o'ng qanoti.", "T", "Chap qanot — javong'or."),
        tf("Miltiq Buxoro qo'shinida XIV asrdayoq keng qo'llangan.", "F", "Doimiy qo'llash XVI asr o'rtalaridan boshlangan."),
        tf("Ashtarxoniylar davrida xonlik kuchli muntazam qo'shin saqlagan.", "F", "Iqtisodiy tanazzul tufayli saqlay olmagan."),
        mcq("Qo'shinda razvedka bilan shug'ullanuvchi bo'linma qanday atalgan?", ["Xabargiri", "Zabongiri", "Tug'chi", "Chanoh"], "Zabongiri asir olib kelgan."),
        mcq("Qo'shinni qurol-yarog' bilan ta'minlagan amaldor kim?", ["Jevachi", "Tavochi", "Yasovul", "Qurchi"], "Tavochi askar yig'ish va ta'minot bilan shug'ullangan."),
        mcq("Tosh otuvchi qamal quroli qanday atalgan?", ["Manjaniq", "Naftandoz", "Sadoq", "Kejim"], "Naftandoz yonuvchi neft otgan."),
        mcq("Davlat bayrog'ini ko'tarib yurgan harbiy kim?", ["Yalovbardor", "Qurchi", "Jevachi", "Tavochi"], "Yalovbardor."),
    ], terms=[
        ("Qalb", "qo'shinning markaziy qismi"),
        ("Hirovul", "qo'shinning orqa qismi"),
        ("Tofandoz", "miltiq bilan qurollangan askar"),
        ("Borgoh", "yurishda xonning qabul joyi"),
    ], dates=[
        ("1512-yil", "G'ijduvon jangi"),
        ("XVI asr o'rtalari", "miltiq doimiy qo'llana boshladi"),
    ], people=[
        ("Ubaydullo Sulton", "G'ijduvonda qalbga qo'mondon"),
        ("Muhammad Temur", "Shayboniyxonning o'g'li"),
    ]),

    topic(11, "Buxoro xonligida ijtimoiy-iqtisodiy hayot", TEXT[11], [
        tf("Shayboniyxon 1507-yilda pul islohoti o'tkazgan.", "T", "5,2 grammli bir xil tangalar zarb etilgan."),
        tf("Tanho tanhodorning xususiy mulki hisoblanmagan.", "T", "Xizmatdan ketsa, yer boshqasiga berilgan."),
        tf("Mulki xolis yerdan to'liq soliq olingan.", "F", "Egasiga qolgan 1/3 qism soliqdan ozod bo'lgan."),
        tf("Abdullaxon timi Samarqandda qurilgan.", "F", "1577-yilda Buxoroda qurilgan."),
        mcq("Xonlikdagi asosiy yer solig'i qaysi?", ["Xiroj", "Zakot", "Jizya", "Zobitona"], "Hosilning 30–40 foizi."),
        mcq("Kanal qazish kabi mehnat majburiyati qanday atalgan?", ["Yasoq", "Ixrojot", "Madadi lashkar", "Tanho"], "Yasoq."),
        mcq("Xonning shaxsiy yerlari qanday atalgan?", ["Mulki xos", "Mulki xolis", "Vaqf", "Suyurg'ol"], "Mulki xos."),
        mcq("Abdullaxon bandi qaysi hudud yaqinida qurilgan?", ["Nurota", "Kesh", "Termiz", "Xo'jand"], "Nurota tumanidagi Oqchob yaqinida."),
    ], terms=[
        ("Suyurg'ol", "meros bo'lib o'tadigan yer mulki"),
        ("Tanho", "xizmat evaziga beriladigan yer daromadi"),
        ("Vaqf", "diniy-xayriya maqsadidagi mulk"),
        ("Xiroj", "asosiy yer solig'i"),
    ], dates=[
        ("1507-yil", "Shayboniyxonning pul islohoti"),
        ("1512-yil", "viloyatlar qayta taqsimlandi"),
        ("1577-yil", "Abdullaxon timi qurildi"),
    ], people=[
        ("Jonibek Sulton", "viloyatlarni taqsimlagan"),
        ("Abdullaxon II", "pul islohoti, sug'orish inshootlari"),
    ]),

    topic(12, "Buxoro xonligining tashqi siyosati", TEXT[12], [
        tf("1558-yilda Antoniy Jenkinson Buxoroga kelgan.", "T", "U ingliz \"Moskva kompaniyasi\" vakili edi."),
        tf("Florio Beneveni Buxoroda 3,5 yil bo'lgan.", "T", "1725-yilda Peterburgga qaytgan."),
        tf("Abdullaxon II Ko'chimxonga katta qo'shin yuborib, Sibirni saqlab qolgan.", "F", "U yordam bera olmagan; 1598-yilda ruslar g'olib chiqqan."),
        tf("Akbarshoh Eronni Buxoro bilan bo'lib olishga rozi bo'lgan.", "F", "Akbar bu taklifni rad etgan."),
        mcq("Rossiya Ashtarxon xonligini qaysi yili bosib olgan?", ["1556", "1552", "1569", "1581"], "Qozon — 1552-yilda."),
        mcq("Pyotr I 1718-yilda Irtish bo'yida qaysi qal'ani qurdirgan?", ["Semipalatinsk", "Orenburg", "Omsk", "Astraxan"], "Yetti qo'rg'ondan iborat shahar."),
        mcq("Eron Buxoro xonligini qaysi yili qaram qilgan?", ["1740", "1710", "1725", "1756"], "1740-yilda."),
        mcq("1620-yilda Buxoroga kelgan rus elchisi kim?", ["I. D. Xoxlov", "Florio Beneveni", "Antoniy Jenkinson", "Yermak"], "U xonlik qo'shini va xazinasini ham o'rgangan."),
    ], terms=[
        ("Elchilik", "davlatlararo rasmiy vakillik"),
        ("Moskva kompaniyasi", "1555-yilgi ingliz-rus savdo kompaniyasi"),
    ], dates=[
        ("1558-yil", "Jenkinson Buxoroda"),
        ("1563-yil", "Ko'chimxon Sibir taxtini egalladi"),
        ("1721–1725-yillar", "Beneveni elchiligi"),
        ("1740-yil", "Buxoro Eronga qaram bo'ldi"),
    ], people=[
        ("Ivan IV (Grozniy)", "Rossiya podshosi"),
        ("Ko'chimxon", "Sibir xoni"),
        ("Florio Beneveni", "rus elchisi"),
        ("Akbarshoh", "boburiy podshoh"),
    ]),
]
