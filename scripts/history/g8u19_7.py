"""8-sinf «O'zbekiston tarixi» (2019) — 23–25-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Bekovich-Cherkasskiy ekspeditsiyasi 1714-yilda tayyorlanib, 1717-yilda Xiva yaqinida halok bo'lgan — "1717".
- Darslikdagi "XIX asr 40-yillarida xonlik hududi 19 ming km²" raqami aniq emas (ancha katta bo'lgan) — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Xiva xonligi"

TEXT = {
    23: [
        "## Parokandalik va poytaxtning ko'chirilishi",
        "Ubaydullaxon yuborgan qo'shin keyinroq tor-mor etildi, ammo Buxoro bilan adovat to'xtamadi: Abdullaxon II Xivani bir necha bor, 1598-yilda esa butunlay bo'ysundirdi; uning o'limidan so'ng Xiva yana mustaqil bo'ldi. XVII asrdan xonlar qabila boshliqlarisiz biror ishni hal qila olmaydigan, aksincha, xon taqdirini qabila boshliqlari hal qiladigan bo'lib qoldi. Parokandalik Arab Muhammadxon (1602–1623) davrida avjiga chiqdi. Amudaryo o'zanining o'zgarishi davom etgani uchun u poytaxtni Urganchdan Xivaga ko'chirdi va davlat Xiva xonligi deb atala boshladi. Bu paytda Yoyiq kazaklari Urganchga bir necha bor hujum qilib, xo'jalikka katta zarar yetkazdi.",
        "## Abulg'oziy Bahodirxon",
        "1621-yilda Arab Muhammadxonning o'g'illari Habash va Elbars otalariga qarshi isyon ko'tarib, uni asir oldi. Boshqa o'g'illaridan Abulg'oziy Buxoroga, Asfandiyor Eron shohi Abbos I huzuriga qochdi. 1623-yilda Asfandiyor Eron yordamida taxtni egalladi. Keyin aka-uka o'rtasida nizo chiqib, Abulg'oziy 1630-yilda Eronga garov sifatida yuborildi va u yerda o'n yilcha tutqunlikda yashadi. Qochib qaytgan Abulg'oziy 1644-yilda Xiva taxtiga o'tirdi. U Amudaryo quyi oqimidagi aholini to'rt qabilaviy guruhga bo'lib, har biriga yer ajratdi va inoq tayinladi, urug' boshliqlaridan maslahatchilar kengashini tuzdi. Bu islohotlar hokimiyatni markazlashtirishga va ko'chmanchilarning o'troqlashuviga xizmat qildi. Abulg'oziy Buxoro hujumlarini qaytardi, o'zi ham Buxoro yerlariga yurishlar qildi va 1662-yilda sulh tuzdi; 1663-yilda taxtni o'g'li Anushaxonga topshirdi.",
        "## Buxoro, Rossiya va Eron o'rtasida",
        "Anushaxon ag'darilgach, Subhonqulixon Xivaga Shohniyozni noib qildi. Shohniyoz Buxoroga qaramlikdan qutulish uchun 1700-yilda yashirincha Pyotr I ga elchi yuborib, Rossiya homiyligini so'radi; podsho rozilik farmonini bergan bo'lsa-da, bu amalda hech narsa bermadi. Sherg'oziyxon (1715–1727) davrida Pyotr I yuborgan A. Bekovich-Cherkasskiy ekspeditsiyasi 1717-yilda Xiva yaqinida halok bo'ldi; bu Rossiyaning Xivani bo'ysundirishga birinchi urinishi edi. Buxoro xoni Abulfayzxon orolliklarni Xivaga qarshi qo'zg'ab, Orolbo'yi xonlikdan ajralib chiqdi.",
        "## \"Xonlar o'yini\"",
        "Qabilalar kelisha olmagach, taxtga Qozoq xonligidan chingiziy sultonlarni o'tqazish boshlandi; birinchisi Elbarsxon (1728–1740) edi. 1740-yilda Nodirshoh Xivani bosib olib, o'z hokimini qo'ydi. Qaramlik davrida ham qabilalar o'rtasidagi kurash to'xtamadi, chingiziy xonlar tez-tez almashtirilib, amalda inoqlar qo'lida qo'g'irchoq bo'lib qoldi — bu tarixga \"xonlar o'yini\" nomi bilan kirdi. 1764-yilda hokimiyatni turkman yovmutlari egalladi, ammo ularning zo'ravonligi aholini o'zlariga qarshi qilib qo'ydi.",
    ],
    24: [
        "## Qo'ng'irotlarning hokimiyatga kelishi",
        "Ichki urushlar, talonchilik va dushman hujumlaridan xonlik xonavayron bo'lib, aholi qochib ketgan, yerlar tashlandiq qolgan edi. Bunday sharoitda kuchli markaziy hokimiyat zarur bo'lib, uni o'zbeklarning qo'ng'irot qabilasi o'rnatdi. Qabila yo'lboshchisi Muhammad Amin 1761-yilda inoq bo'ldi. Turkmanlarga qarshi kurashda dastlab yengilib, Buxoroga Doniyolbiy huzuriga ketdi; bu orada turkmanlar Hazorasp, Xonqa, Urganch, Kat shaharlarini vayron qildi, ocharchilik va vabo tarqaldi. 1770-yilda Buxoro madadi bilan qaytgan Muhammad Amin turkmanlarni Xivadan quvib, mahalliy beklarni bo'ysundirdi va qo'ng'irotlar hukmronligini o'rnatdi. Tinchlik qaror topgach, qochganlar qaytib, xo'jalik tiklana boshladi.",
        "## Inoqlardan xonlarga",
        "Qo'ng'irotlar chingiziy bo'lmagani uchun taxtda nomigagina eski sulola vakillari saqlab turildi. Muhammad Amin (1770–1790) va uning o'g'li Avaz (1790–1804) inoq unvoni bilan boshqardi. 1804-yilda Avazning o'g'li Eltuzar o'zini xon deb e'lon qildi — bu sana qo'ng'irotlar sulolasining rasmiy boshlanishi hisoblanadi; sulola 1920-yilgacha hukmronlik qildi. Eltuzarxon 1806-yilda Buxoro bilan urushda halok bo'ldi.",
        "## Muhammad Rahimxon I",
        "Taxtga Eltuzarning ukasi Muhammad Rahimxon I (1806–1825) chiqdi. Rossiyaning Orenburg chizig'i va Buxoro tahdidi sharoitida xonlikni birlashtirish hayot-mamot masalasi edi. U turkman qabilalarini birin-ketin bo'ysundirdi; Xurosonga ketgan yovmutlar ham qaytib, xon bergan yerga joylashdi, soliq to'lab, qo'shinga navkar beradigan bo'ldi. O'zbek va turkmanlardan tuzilgan \"xon navkarlari\" muntazam qo'shiniga tayanib, xon zodagonlar va Orolbo'yi o'zbeklarini, 1811-yilda qoraqalpoqlarni bo'ysundirdi. Bojxona va zarbxona tashkil etildi, 1809-yilda tilla tanga zarb etila boshlandi. Xon huzurida haftada bir yig'iladigan Oliy Kengash va kundalik ishlar uchun Kichik Kengash tuzildi. Soliqlarni mahalliy hokimlar emas, xon tayinlagan amaldorlar yig'adigan bo'ldi, yer solig'ining katta qismi pulda olinib, davlat xazinasiga tushdi.",
        "## Olloqulixon",
        "Olloqulixon (1825–1842) yangi kanallar qazdirib, sug'oriladigan yerlarni kengaytirdi. U o'z nomidagi madrasa, karvonsaroy, tim va Toshhovli saroyini qurdirdi, Arabxon va Muhammad Amin inoq madrasalarini qayta qurdirdi. Uning davrida koshinkorlik yuksaldi — Pahlavon Mahmud maqbarasi va Ko'hna ark koshinlari shundan dalolat beradi. Xivaning tashqi qismi 6250 metrlik mudofaa devori bilan o'raldi. U turkman va qoraqalpoqlar qo'zg'olonlarini shafqatsiz bostirdi va 1842-yilda vafot etib, Pahlavon Mahmud maqbarasiga dafn etildi.",
    ],
    25: [
        "## Hudud va aholi",
        "Xonlik g'arbda Kaspiy dengizi, shimolda Orol havzasi, janubda Atrek daryosi va Saraxs atrofigacha cho'zilgan; XIX asrning birinchi yarmida harbiy yurishlar bilan hududi kengaydi. U qozoq juzlari, Eron va Buxoro bilan chegaradosh bo'lib, Rossiya chegarasi ham yaqinlashib kelardi. Darslik ma'lumotiga ko'ra, aholi 800 mingga yaqin bo'lib, uning 65 foizini o'zbeklar, 26 foizini turkmanlar, qolganini qoraqalpoqlar, qozoqlar va arablar tashkil etgan; Xivada 20 mingdan ortiq kishi yashagan.",
        "## Qabilaviy va ma'muriy bo'linish",
        "Abulg'oziy 32 o'zbek qabilasini to'rt guruhga bo'lgan: uyg'ur-nayman, qo'ng'irot-qiyot, nukuz-mang'it, qang'li-qipchoq. Har bir guruhni inoq boshqargan, har biridan to'rt kishi yuqori lavozimga tayinlangan. Xonlik 23 birlikka — 20 beklik, 2 noiblik va poytaxt Xiva atrofiga bo'lingan; Xiva atrofini xonning o'zi boshqargan. Eng quyi birlik masjid qavmi (qishloq) bo'lib, oqsoqolni qavm saylab, xon tasdiqlagan; beklar, noiblar va hokimlar xon tomonidan tayinlangan.",
        "## Davlat tuzumi",
        "Xiva ham mutlaq monarxiya edi, ammo Buxorodan farqli ravishda Oliy va Kichik Kengashlar ishlagan; Oliy Kengash taxt vorisi masalasini ham hal qilgan. Taxt otadan katta o'g'ilga o'tgan, yangi xonni oq kigizga o'tqazib ko'tarish odati saqlangan. Bosh vazir — mehtar o'troq aholidan, moliya va qo'shin ahvoliga javob beruvchi qo'shbegi esa ko'chmanchilardan tayinlangan. Muhammad Rahimxon I saroy amaldorlarini 360 dan 100 nafarga qisqartirib, biy, otaliq va inoq mansablarini bekor qilgan. Xo'jalik, ijtimoiy-siyosiy va harbiy ishlar bo'yicha uch devon ishlagan. Yasovulboshi xavfsizlik xizmatini boshqarib, xonni qo'riqlagan; mahram xonning maxfiy maslahatchisi bo'lgan.",
        "## Sud va qo'shin",
        "Har bir beklikda 1–4 qozi bo'lib, ular imtihon orqali tanlangan. Qozi hukmi muftiy muhr qo'ygandan keyingina kuchga kirgan; Xivadagi 7 muftiyga a'lam rahbarlik qilgan. Shikoyatlarni ikki oliy qozi — qozi kalon va qozi o'rda ko'rgan, qozi askar qo'shindagi ishlarni hal qilgan, rais shariatga amal qilinishini va bolalar maktabga borishini kuzatgan. Muhammad Rahimxon I davrida 2 ming kishilik muntazam \"xon navkarlari\" qo'shini tuzildi, ular yer va maosh bilan ta'minlangan, ammo maxsus harbiy kiyimga ega bo'lmagan. Bundan tashqari, 9–10 ming kishilik xalq lashkari va qorovulbegi boshqargan chegara qo'shini bo'lgan.",
    ],
}

TOPICS = [
    topic(23, "XVII–XVIII asrning birinchi yarmida xonlikdagi siyosiy ahvol", TEXT[23], [
        tf("Arab Muhammadxon poytaxtni Urganchdan Xivaga ko'chirgan.", "T", "Amudaryo o'zani o'zgargani sababli."),
        tf("Abulg'oziy Bahodirxon 1644-yilda Xiva taxtiga o'tirgan.", "T", "Asfandiyorxon vafotidan keyin."),
        tf("Bekovich-Cherkasskiy ekspeditsiyasi Xivani bo'ysundirishga muvaffaq bo'lgan.", "F", "Ekspeditsiya fojiali tugagan."),
        tf("\"Xonlar o'yini\" davrida xonlar haqiqiy kuchli hukmdor bo'lgan.", "F", "Ular inoqlar qo'lida qo'g'irchoq edi."),
        mcq("Abulg'oziy Bahodirxon taxtni kimga topshirgan?", ["Anushaxonga", "Asfandiyorga", "Shohniyozga", "Sherg'oziyxonga"], "1663-yilda o'g'li Anushaxonga."),
        mcq("1700-yilda Rossiya homiyligini so'ragan Xiva hukmdori kim?", ["Shohniyoz", "Anushaxon", "Elbarsxon", "Arab Muhammadxon"], "U Buxoroga qaramlikdan qutulmoqchi edi."),
        mcq("Nodirshoh Xivani qaysi yili bosib olgan?", ["1740", "1728", "1764", "1717"], "1740-yilda."),
        mcq("1764-yilda Xivada hokimiyatni kim egallagan?", ["Turkman yovmutlari", "Qo'ng'irotlar", "Qozoq sultonlari", "Buxoro amiri"], "Yovmutlar."),
    ], terms=[
        ("Inoq", "qabila boshlig'i, yuqori lavozim"),
        ("Garov", "kafolat uchun berilgan kishi"),
        ("Xonlar o'yini", "qo'g'irchoq xonlarning tez almashtirilishi"),
    ], dates=[
        ("1598-yil", "Abdullaxon II Xivani bo'ysundirdi"),
        ("1644-yil", "Abulg'oziy taxtga chiqdi"),
        ("1717-yil", "Bekovich-Cherkasskiy ekspeditsiyasi halok bo'ldi"),
        ("1740-yil", "Nodirshoh Xivani egalladi"),
    ], people=[
        ("Arab Muhammadxon", "Xiva xoni"),
        ("Abulg'oziy Bahodirxon", "Xiva xoni, tarixchi"),
        ("Asfandiyorxon", "Xiva xoni"),
        ("Sherg'oziyxon", "Xiva xoni"),
    ]),

    topic(24, "Xiva xonligida qo'ng'irotlar sulolasi hukmronligining o'rnatilishi", TEXT[24], [
        tf("Eltuzar 1804-yilda o'zini xon deb e'lon qilgan.", "T", "Qo'ng'irotlar sulolasining rasmiy boshlanishi."),
        tf("1809-yilda Xivada tilla tanga zarb etila boshlangan.", "T", "Muhammad Rahimxon I davrida."),
        tf("Muhammad Amin va Avaz xon unvoni bilan hukmronlik qilgan.", "F", "Ular inoq unvoni bilan boshqargan."),
        tf("Olloqulixon Buxoroda dafn etilgan.", "F", "U Pahlavon Mahmud maqbarasiga dafn etilgan."),
        mcq("Qo'ng'irotlar hukmronligi qaysi yili o'rnatilgan?", ["1770", "1804", "1761", "1740"], "Rasmiy xonlik 1804-yildan."),
        mcq("Qoraqalpoqlar qaysi yili bo'ysundirilgan?", ["1811", "1804", "1825", "1770"], "Muhammad Rahimxon I davrida."),
        mcq("Muhammad Rahimxon I tuzgan muntazam qo'shin qanday atalgan?", ["Xon navkarlari", "Sarbozlar", "Qora cherik", "Navkariya"], "O'zbek va turkmanlardan tuzilgan."),
        mcq("Toshhovli saroyini kim qurdirgan?", ["Olloqulixon", "Muhammad Amin", "Eltuzarxon", "Abulg'oziy"], "Olloqulixon."),
    ], terms=[
        ("Zarbxona", "pul zarb etiladigan joy"),
        ("Oliy Kengash", "xon huzuridagi yuqori boshqaruv organi"),
        ("Koshinkorlik", "sirli sopol bilan bezash san'ati"),
    ], dates=[
        ("1770-yil", "qo'ng'irotlar hokimiyatga keldi"),
        ("1804-yil", "Eltuzar xon deb e'lon qilindi"),
        ("1806-yil", "Eltuzarxon halok bo'ldi"),
        ("1825–1842-yillar", "Olloqulixon hukmronligi"),
    ], people=[
        ("Muhammad Amin inoq", "qo'ng'irotlar yo'lboshchisi"),
        ("Eltuzarxon", "birinchi qo'ng'irot xoni"),
        ("Muhammad Rahimxon I", "Xiva xoni, islohotchi"),
        ("Olloqulixon", "Xiva xoni, bunyodkor"),
    ]),

    topic(25, "Xiva xonligida davlat boshqaruvi", TEXT[25], [
        tf("Xiva xonligida Oliy va Kichik Kengashlar faoliyat ko'rsatgan.", "T", "Bu Buxorodan farqi edi."),
        tf("Masjid qavmi oqsoqolini aholi saylagan.", "T", "Xon uni tasdiqlagan."),
        tf("Xiva xon navkarlari maxsus harbiy kiyimga ega bo'lgan.", "F", "Ular har xil chopon kiygan."),
        tf("Muhammad Rahimxon I saroy amaldorlarini ko'paytirgan.", "F", "360 dan 100 nafarga qisqartirgan."),
        mcq("Xiva xonligida bosh vazir qanday atalgan?", ["Mehtar", "Qo'shbegi", "Devonbegi", "Inoq"], "Mehtar o'troq aholidan tayinlangan."),
        mcq("Xonlik nechta ma'muriy birlikka bo'lingan?", ["23", "27", "12", "4"], "20 beklik, 2 noiblik va Xiva atrofi."),
        mcq("Xivadagi muftiylarga kim rahbarlik qilgan?", ["A'lam", "Qozi kalon", "Shayxulislom", "Naqib"], "A'lam."),
        mcq("Xavfsizlik xizmati va xon qo'riqlanishiga kim javob bergan?", ["Yasovulboshi", "Mahram", "Shug'ovul", "Mirob"], "Yasovulboshi."),
    ], terms=[
        ("Masjid qavmi", "eng quyi ma'muriy birlik"),
        ("Mahram", "xonning maxfiy maslahatchisi"),
        ("Shug'ovul", "elchilarni qabul qiluvchi amaldor"),
    ], dates=[
        ("XIX asr o'rtalari", "xalq lashkari 9–10 ming kishi"),
    ], people=[
        ("Abulg'oziy Bahodirxon", "qabilalarni 4 guruhga bo'lgan"),
        ("Muhammad Rahimxon I", "boshqaruv islohotchisi"),
    ]),
]
