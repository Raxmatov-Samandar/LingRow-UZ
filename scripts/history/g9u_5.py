"""9-sinf «O'zbekiston tarixi» (2019) — 21–24-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ernazar biy (Ernazar Olako'z) qo'zg'oloni 1855–1856-yillarda bo'lgan; darslikdagi "Ernazarbiy Zarliqni xon
  qilmoqchi edi" degan chalkash jumla soddalashtirildi.
- Safarbarlikdagi "180–250 ming so'm" kabi manbasi noaniq raqamlar tushirildi.
- Bobo Go'klan harakatining aniq yillari manbalarda turlicha — "1880-yillar" deb berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bo'lim. XIX asrning ikkinchi yarmi – XX asr boshlarida qoraqalpoqlar"

TEXT = {
    21: [
        "## Joylashuvi",
        "Qoraqalpoqlar tarixan Volga va Ural bo'ylarida, Orol atrofi va Sirdaryoning quyi havzasida yashagan, tashqi hujumlar ularni ko'p marta ko'chishga majbur qilgan. XIX asr boshida ular quyi Amudaryo havzasi va Orolning janubiga joylashib, Xiva xonligi fuqaroligiga o'tdi. Sho'rxok va qurg'oq yerlarni mashaqqatli mehnat bilan o'zlashtirib, asta-sekin o'troq hayotga o'tdilar. XIX asr o'rtalarida ularning soni 100 mingga yaqin edi. Yerlar xonlik mulki hisoblangan, qoraqalpoqlar ular uchun soliq to'lab, majburiyatlar bajarganlar.",
        "## Boshqaruv",
        "Muhammad Rahimxon I barcha qoraqalpoq jamoalarini \"Qoraqalpoq ulusi\"ga birlashtirdi. Urug' va qabilalarni boshqarish uchun xon saroyining oliy amaldorlari — otaliq va beklarbegi tayinlangan, XIX asrning ikkinchi yarmida butun qoraqalpoqlar ustidan beklarbegi lavozimi joriy etildi. Urug'larni xon yorlig'i bilan tayinlangan biylar va oqsoqollar boshqargan. Ruhoniylar va nufuzli kishilar xon homiyligida bo'lgan, Xivadan ulamolar yuborilib, yoshlar Xiva madrasalariga o'qishga jo'natilgan. Sud qozi va biy sudlaridan iborat edi.",
        "## Xo'jalik",
        "Dehqonchilik asosiy mashg'ulotga aylansa-da, chorvachilik ham muhim bo'lib qoldi: chorva xususiy mulk bo'lib, unga urug' tamg'asi bosilgan va jamoa yaylovlarida boqilgan. Yerdan jamoa bo'lib foydalanilgan, kanal qazish urug'lar zimmasida edi. Amudaryo va Orol bo'yida baliqchilik ko'p oilalarning asosiy tirikchiligi bo'lib, karvonlar ulardan tuzlangan baliq olib ketgan. Ayollar tuya junidan naqshli namat, gilam to'qigan, kashta tikkan; ustalar o'tov uchun o'ymakor eshiklar yasab, yog'och va suyakka ishlov berishda mohir bo'lgan.",
        "## Urug'chilik va urf-odatlar",
        "Har bir ovul bitta urug'ga mansub bo'lgan. Xitoy-qipchoq, mang'it, kenagas qabilalaridagi urug'lar \"O'n to'rt urug'\" birlashmasini, shulluk va joungur urug'lari esa qo'ng'irot birlashmasini tashkil qilgan. Mulk urug'niki hisoblansa-da, biy, oqsoqol va ruhoniylar ulushi katta bo'lgani uchun tabaqalanish kuchaydi. Har bir urug'ning alohida qabristoni va dafn odatlari bor edi, to'yga butun urug' qatnashardi. \"Qirqqiz\" kabi dostonlarda mardlik, erksevarlik va Vatanga sadoqat ulug'langan.",
    ],
    22: [
        "## Soliqlar",
        "Qoraqalpoqlar Xiva fuqarolari kabi yer solig'i — solg'ut, ruhoniylar foydasiga ushr, urush paytida qozon puli to'lagan. Chorvador oilalar mollarining qirqdan birini zakot sifatida bergan, keyinchalik zakot pul bilan olinadigan bo'ldi. Eng og'ir majburiyat har bir oiladan bir erkakning 12 kun ariq qazishga chiqishi edi. Urush paytida har bir jamoa minglab askar berishi kerak bo'lgan, bera olmaganlar qo'shimcha to'lov to'lagan. Bu og'irliklarning hammasi oddiy urug' a'zolari zimmasiga tushgan.",
        "## Ernazar biy qo'zg'oloni",
        "Muhammad Aminxon (1845–1855) davrining oxirida xon mudofaa uchun soliqlarni oshirib bordi, Rossiya esa turkman va qoraqalpoq boshliqlarini xonga qarshi qo'yishga urindi. 1855-yilda qo'ng'irot qabilasidan Ernazar biy boshchiligida qo'zg'olon boshlanib, qoraqalpoqlar Xivaga bo'ysunmasligini e'lon qildi. 1856-yilda taxtga chiqqan Said Muhammadxon katta qo'shin yubordi. Qozoqdaryo qo'rg'onida qamalda qolgan qo'zg'olonchilar orasida nizo chiqib, Ernazar biy o'ldirildi. Uning tarafdorlarining bir qismi Oqmachitdagi ruslar oldiga qochib, Rossiya fuqaroligini so'radi, podsho hukumati buni butun xalqning istagi deb bo'rttirib ko'rsatdi.",
        "## Qo'ng'irot va keyingi chiqishlar",
        "1858–1859-yillarda Qo'ng'irot shahri markaz bo'lgan yangi qo'zg'olon ko'tarildi; xon uni turkman sardori Otamurodxon qo'li bilan ayovsiz bostirdi, Qo'ng'irot vayron etildi. Shunga qaramay ko'pchilik qoraqalpoqlar Rossiyaga qo'shilishni istamay, qondosh o'zbeklar bilan birga yashashni afzal ko'rdi. Xiva protektoratga aylangach, Amudaryo bo'limida zulm kuchaydi: 1880-yillarda Biybozor va Nukus volostlarida Bobo Go'klan boshchiligida uzoq davom etgan harakat bo'ldi, 1900-yilda Nukus volosti va Qo'ng'irot bekligida yana noroziliklar ko'tarildi. Ularning hammasi bostirildi.",
    ],
    23: [
        "## Ikki qismga bo'lingan xalq",
        "XIX asrning 70-yillariga kelib qoraqalpoqlar deyarli o'troqlashib, Amudaryoning ikki sohilida sholi, bug'doy, arpa va paxta yetishtirardi. 1873-yilgi Gandimiyon shartnomasidan keyin Amudaryoning o'ng sohilidagi qoraqalpoq yerlari Rossiyaga o'tib, Sirdaryo viloyati tarkibidagi Amudaryo bo'limi tuzildi. Bu yerda 70 mingga yaqin qoraqalpoq yashab, aholining deyarli yarmini tashkil qilgan. Chap sohildagi kamroq qismi (25 mingga yaqin) Xiva xonligida qoldi. Petro-Aleksandrovsk (To'rtko'l), Nukus va boshqa joylarga mingga yaqin rus, asosan harbiy xizmat nizomiga bo'ysunmagani uchun surgun qilingan baliqchi Ural kazaklari joylashtirildi.",
        "## Iqtisodiy o'zgarishlar",
        "Rossiya kapitali kirib kelishi bilan paxta tozalash va baliq sanoatining ilk korxonalari paydo bo'lib, ularda mahalliy aholi ham ishlay boshladi. Chimboyda butun atrofni bog'lagan katta bozor va karvonsaroy vujudga keldi, u Rossiyani Xivaning iqtisodiy markazlari bilan bog'lardi. Kasalxona va maktablar juda kam edi: 1914-yilda qoraqalpoq yerlarida atigi to'rtta maktabda 200 o'quvchi o'qigan, uch shifokor ishlagan.",
        "## Tabaqalanish",
        "Qoraqalpoqlarning 70 foizdan ortig'i yersiz dehqon bo'lib, yollanib ishlagan. Ba'zi biy, mulla va eshonlarning yeri 15 ming tanobgacha yetgan bo'lsa (1 tanob — 2500 kv. m), oddiy oilalarniki 1–2 tanobdan oshmagan; boylar ming bosh qoramol va minglab qo'yga ega edi. Boylar kambag'al qarindoshlariga yerni hosilning yarmi evaziga — \"jarmshi\" sharti bilan berardi, yersiz va chorvasiz dehqonlar esa ular uchun har qanday og'ir ishni bajarishga majbur bo'lgan.",
    ],
    24: [
        "## Xalq og'zaki ijodi",
        "Ko'p ko'chgan qoraqalpoqlar moddiy yodgorliklarni kam saqlab qolgan, ammo og'zaki ijodi juda boy edi: maqollar, laparlar, \"otalar so'zi\" deb ataluvchi nasihatlar, termalar va o'lanlar. Kulgi qahramoni O'mirbek laqqi orqali yovuzlik va zolimlik hajv qilingan. Baxshilar qahramonlik dostonlarini kuylagan, ular orasida \"Qirqqiz\" alohida o'rin tutadi: Sarkub hukmdorining qizi Guloyim qirq kanizagi bilan qal'a quradi, dushmanga qarshi kurashib, asir qoraqalpoqlarni ozod qiladi; unga xorazmlik bahodir Arslon yordam beradi. Dostonning bosh g'oyasi — Vatan va xalqqa fidoyilik.",
        "## Madrasalar",
        "Eng katta madrasalar XIX asr o'rtalarida qurilgan Qoraqum eshon madrasasi va 1841-yilda Mang'it hokimi Xo'janiyoz qurdirgan Tosh madrasa edi. Ularda avval arab grammatikasi, keyin diniy-huquqiy bilimlar o'qitilgan.",
        "## Shoirlar",
        "XIX asrda qoraqalpoq yozma adabiyoti rivojlandi. Kunxo'ja (1799–1880) oddiy ovul ahli mehnati va turmushini kuyladi, adolatsizlikni qoraladi; Otash Olshinboy ham mashhur edi. Ajiniyoz Qosiboy o'g'li (Zevar, 1824–1878) Xivadagi madrasada o'qigan, o'zbek, qozoq, turkman tillarini bilgan; \"Bo'zatov\" dostonida xalqning ko'chish fojiasini tasvirlagan, \"Qiz Mengesh bilan aytishuv\" asari mashhur bo'lgan. Buyuk shoir Berdaq (1827–1900) Orolbo'yida tug'ilib, Qoraqum eshon madrasasida o'qigan; \"Xalq uchun\" she'ri va \"Ahmoq podsho\" dostonida zulmni qoralagan, \"Avlodlar\", \"Omongeldi\", \"Ernazarbiy\" asarlarida xalq qahramonlarini ulug'lagan. XX asr boshida ularning an'analarini Umar, Qulimbet, Sariboy va boshqalar davom ettirdi.",
    ],
}

TOPICS = [
    topic(21, "XIX asrning ikkinchi yarmi – XX asr boshlarida qoraqalpoqlarning hududiy joylashuvi va ijtimoiy hayoti", TEXT[21], [
        tf("XIX asr boshida qoraqalpoqlar quyi Amudaryo havzasiga joylashgan.", "T", "Xiva xonligi fuqaroligiga o'tgan."),
        tf("Qoraqalpoqlarda har bir ovul bitta urug'ga mansub bo'lgan.", "T", "Urug'chilik kuchli edi."),
        tf("Qoraqalpoqlar faqat dehqonchilik bilan shug'ullangan.", "F", "Chorvachilik va baliqchilik ham muhim edi."),
        tf("Qoraqalpoq yerlari ularning xususiy mulki hisoblangan.", "F", "Yerlar xonlik mulki edi."),
        mcq("\"Qoraqalpoq ulusi\"ni kim shakllantirgan?", ["Muhammad Rahimxon I", "Said Muhammadxon", "Muhammad Aminxon", "Eltuzarxon"], "Boshqaruvni qulaylashtirish uchun."),
        mcq("Butun qoraqalpoqlarni boshqarish uchun qaysi lavozim joriy etilgan?", ["Beklarbegi", "Qo'shbegi", "Mirob", "Dodxoh"], "XIX asrning ikkinchi yarmida."),
        mcq("Qaysi qabilalar \"O'n to'rt urug'\"ni tashkil qilgan?", ["Xitoy-qipchoq, mang'it, kenagas", "Shulluk va joungur", "Qo'ng'irot va nayman", "Barlos va jaloyir"], "Eng yirik birlashma."),
        mcq("Qoraqalpoqlarda qanday sudlar bo'lgan?", ["Qozi va biy sudlari", "Okrug sudlari", "Mirovoy sudlar", "Senat"], "Shariat va odat asosida."),
    ], terms=[
        ("Ulus", "xalq yoki qabilalar birlashmasi"),
        ("Aris", "qoraqalpoq urug'lar birlashmasi"),
        ("Tamg'a", "urug' belgisi"),
        ("Beklarbegi", "qoraqalpoqlarni boshqargan amaldor"),
    ], dates=[
        ("XIX asr boshi", "qoraqalpoqlar quyi Amudaryoga joylashdi"),
    ], people=[
        ("Muhammad Rahimxon I", "Xiva xoni"),
    ]),

    topic(22, "Soliq va majburiyatlar. Xalq qo'zg'olonlari", TEXT[22], [
        tf("Ernazar biy qo'zg'oloni 1855-yilda boshlangan.", "T", "Qoraqalpoqlar Xivaga bo'ysunmasligini e'lon qilgan."),
        tf("Har oiladan bir erkak 12 kun ariq qazishi kerak edi.", "T", "Bu eng og'ir majburiyat edi."),
        tf("Qoraqalpoqlar soliqlardan butunlay ozod bo'lgan.", "F", "Ular ko'plab soliq to'lagan."),
        tf("1858–1859-yilgi qo'zg'olonning markazi Chimboy edi.", "F", "Markaz Qo'ng'irot edi."),
        mcq("Qozoqdaryo qo'rg'onida halok bo'lgan qo'zg'olon rahbari kim?", ["Ernazar biy", "Bobo Go'klan", "Otamurodxon", "Berdaq"], "Qo'zg'olonchilar orasida nizo chiqqan."),
        mcq("1858–1859-yilgi qo'zg'olonni kim bostirgan?", ["Otamurodxon", "Kaufman", "Skobelev", "Ernazar biy"], "Turkman sardori."),
        mcq("Ruhoniylar foydasiga olinadigan soliq qaysi?", ["Ushr", "Solg'ut", "Qozon puli", "Zakot"], "Hosildan olinardi."),
        mcq("Urush paytida qanday soliq olingan?", ["Qozon puli", "Tarozi puli", "Do'kon puli", "Jizya"], "Harbiy xarajatlar uchun."),
    ], terms=[
        ("Solg'ut", "Xivadagi yer solig'i"),
        ("Ushr", "ruhoniylar foydasiga soliq"),
        ("Qozon puli", "urush paytidagi soliq"),
    ], dates=[
        ("1855–1856-yillar", "Ernazar biy qo'zg'oloni"),
        ("1858–1859-yillar", "Qo'ng'irot qo'zg'oloni"),
        ("1900-yil", "Nukus va Qo'ng'irotdagi noroziliklar"),
    ], people=[
        ("Ernazar biy", "qo'zg'olon rahbari"),
        ("Bobo Go'klan", "xalq harakati rahbari"),
        ("Otamurodxon", "turkman sardori"),
    ]),

    topic(23, "Qoraqalpoqlar Turkiston general-gubernatorligi tarkibida", TEXT[23], [
        tf("1873-yildan keyin o'ng sohildagi qoraqalpoq yerlari Rossiyaga o'tgan.", "T", "Amudaryo bo'limi tuzilgan."),
        tf("Chimboyda katta bozor vujudga kelgan.", "T", "U atrofni iqtisodiy jihatdan birlashtirgan."),
        tf("Amudaryo bo'limi Farg'ona viloyati tarkibida edi.", "F", "U Sirdaryo viloyati tarkibida edi."),
        tf("1914-yilda qoraqalpoq yerlarida yuzlab maktablar bo'lgan.", "F", "Atigi to'rtta maktab bo'lgan."),
        mcq("Amudaryo bo'limiga surgun qilingan kazaklar kimlar edi?", ["Ural kazaklari", "Don kazaklari", "Yettisuv kazaklari", "Sibir kazaklari"], "Asosan baliq ovlagan."),
        mcq("Hosilning yarmi evaziga yer berish qanday atalgan?", ["Jarmshi", "Begar", "Hashar", "Vaqf"], "Boylar qarindoshlariga bergan."),
        mcq("Qoraqalpoqlarning qancha qismi yersiz dehqon edi?", ["70 foizdan ortig'i", "10 foiz", "Yarmidan kami", "Deyarli hech kim"], "Ular yollanib ishlagan."),
        mcq("1 tanob necha kvadrat metr?", ["2500", "1000", "10 000", "100"], "Yer o'lchovi."),
    ], terms=[
        ("Tanob", "yer o'lchovi (2500 kv. m)"),
        ("Jarmshi", "hosilning yarmi evaziga yer berish"),
        ("Bo'lim (otdel)", "viloyat tarkibidagi ma'muriy birlik"),
    ], dates=[
        ("1873-yil", "Amudaryo bo'limi tuzildi"),
        ("1875-yil", "Ural kazaklari surgun qilindi"),
    ], people=[]),

    topic(24, "XIX asrning ikkinchi yarmi – XX asr boshlarida qoraqalpoqlar madaniyati", TEXT[24], [
        tf("\"Qirqqiz\" dostonining qahramoni Guloyim.", "T", "U qirq kanizagi bilan kurashgan."),
        tf("Berdaq 1827–1900-yillarda yashagan.", "T", "Qoraqalpoqlarning buyuk shoiri."),
        tf("Ajiniyoz faqat qoraqalpoq tilini bilgan.", "F", "U o'zbek, qozoq, turkman tillarini ham bilgan."),
        tf("Tosh madrasa XX asrda qurilgan.", "F", "U 1841-yilda qurilgan."),
        mcq("Zevar taxallusi bilan ijod qilgan shoir kim?", ["Ajiniyoz", "Berdaq", "Kunxo'ja", "Otash"], "\"Bo'zatov\" dostoni muallifi."),
        mcq("\"Ahmoq podsho\" dostoni muallifi kim?", ["Berdaq", "Ajiniyoz", "Kunxo'ja", "Ogahiy"], "Zulmni qoralagan."),
        mcq("Qoraqalpoq kulgi qahramoni kim?", ["O'mirbek laqqi", "Nasriddin Afandi", "Guloyim", "Arslon"], "Yomon illatlarni hajv qilgan."),
        mcq("Berdaq qaysi madrasada o'qigan?", ["Qoraqum eshon madrasasi", "Mir Arab", "Muhammad Aminxon", "Ko'kaldosh"], "Orolbo'yida."),
    ], terms=[
        ("Doston", "qahramonlik haqidagi she'riy asar"),
        ("Lapar", "xalq qo'shig'i janri"),
        ("Oxund", "o'qimishli, ilmli kishi"),
    ], dates=[
        ("1841-yil", "Tosh madrasa qurildi"),
    ], people=[
        ("Kunxo'ja", "shoir"),
        ("Ajiniyoz (Zevar)", "shoir"),
        ("Berdaq", "qoraqalpoqlarning buyuk shoiri"),
    ]),
]
