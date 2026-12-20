"""10-sinf «O'zbekiston tarixi» (2022) — 1–5-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- N. Krijanovskiy Turkiston viloyati emas, Orenburg general-gubernatori bo'lgan.
- Xudoyorxon 1875-yilda qo'zg'olon sabab Toshkentga qochgan, keyin Rossiyaga surgun qilingan; hajdan qaytishda Afg'onistonda
  vafot etgani — keyingi voqea (darslikda taxt almashuvidan oldin berilgan).
- Samarqand 1868-yil may oyi boshida egallangan, Zirabuloq jangi 2-iyunda.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta Osiyo xonliklari va Rossiya imperiyasi bosqini"

TEXT = {
    1: [
        "## Uch davlat",
        "XIX asr o'rtalarida O'rta Osiyoda uchta davlat bor edi. Buxoro amirligini mang'itlar, Xiva xonligini qo'ng'irotlar, Qo'qon xonligini minglar sulolasi boshqarardi. Darslik ma'lumotiga ko'ra, Buxoroda 2 millionga yaqin, Xivada 800 mingdan ortiq, Qo'qonda 3 millionga yaqin kishi yashagan. Aholining ko'pchiligi o'zbeklar, ular bilan birga tojik, qozoq, qirg'iz, turkman, qoraqalpoqlar ham yashardi.",
        "## Boshqaruv",
        "Buxoroda amirdan keyingi shaxs — bosh vazir qo'shbegi edi. Devonbegi moliyani, shayxulislom shariat ijrosini, mirshabboshi shahar tartibini nazorat qilardi. Viloyatlarga beklar tayinlanardi. Xivada ijro ishlari devonbegi va mehtar qo'lida bo'lsa, Qo'qonda bosh vazir mingboshi, qo'shin boshlig'i amirlashkar deb atalardi.",
        "## Xo'jalik",
        "Xonliklar agrar davlat edi. Dehqon hosilning bir qismini xiroj sifatida topshirar, zakot, suv va boshqa soliqlarni ham to'lardi. Xivada asosiy soliq solg'ut deb atalgan. Marg'ilon atlasi, Rishton kulolchiligi, Chust pichoq va do'ppilari mashhur edi. Maktab va madrasalar vaqf daromadi hisobiga ishlardi.",
        "## Rossiya–Angliya raqobati",
        "Ikki imperiya mintaqaga qiziqib, elchi va josuslar yubordi. 1842-yilda amir inglizlar Stoddart va Konnolini qatl ettirdi. AQSHdagi fuqarolar urushi sabab paxta yetishmay qolgach, Rossiyaning O'rta Osiyo paxtasiga ehtiyoji kuchaydi. Xonliklarning o'zaro urushlari esa bosqinchilarning ishini osonlashtirdi. 1840-yillarda Rossiya Orenburg tomondan qal'alar qurib, Orol dengizi sohilida Raim istehkomini barpo etdi.",
    ],
    2: [
        "## Oqmachit mudofaasi",
        "Rossiya Qo'qon xonligiga shimoldan bostirib kirdi. 1852-yilgi birinchi hujum qaytarildi, ammo 1853-yilda uch mingdan ortiq askar Oqmachitni qamal qildi. 400 himoyachi 20 kun qarshilik ko'rsatgach, qal'a egallandi va Perovskiy forti deb ataldi. Perovskiy forti Sirdaryo bo'ylab keyingi yurishlar uchun tayanch nuqtaga aylandi.",
        "## Istehkomlar tutashuvi",
        "1864-yilda qo'shin ikki tomondan — Perovskiy va Verniydan yurib, Avliyoota, Turkiston va Chimkentni egalladi. Sirdaryo va Sibir istehkom chiziqlari birlashdi.",
        "## Toshkent uchun jang",
        "1864-yil kuzida general Chernyayevning birinchi hujumi qaytarildi. 1865-yil bahorida u Niyozbek qal'asini olib, shaharga suv keladigan to'g'onni buzdirdi. Mudofaa rahbari, amirlashkar Aliquli jangda halok bo'ldi. Iyun oyida qo'shin Kamolon darvozasi tomondan kirdi, ko'cha janglaridan so'ng shahar egallandi. Chernyayev oqsoqollarni shahar go'yo \"ixtiyoriy\" taslim bo'lganini tasdiqlovchi hujjatga imzo chekishga majburladi, rozi bo'lmaganlar surgun qilindi. Toshkent o'sha davrda 12 darvozali devor bilan o'ralgan, to'rt dahaga bo'lingan yirik savdo shahri edi.",
        "## General-gubernatorlik",
        "1865-yilda Turkiston viloyati, 1867-yilda markazi Toshkent bo'lgan Turkiston general-gubernatorligi tuzildi. Unga fon Kaufman tayinlandi, u harbiy okrug qo'mondoni ham edi. Dastlab o'lka Sirdaryo va Yettisuv viloyatlaridan iborat edi. Kaufmanga urush ochish, sulh tuzish va qo'shni davlatlar bilan muzokara olib borish huquqi ham berilgani uchun xalq uni \"yarim podsho\" deb atagan.",
    ],
    3: [
        "## Buxoroga qarshi yurish",
        "1866-yil may oyida Yerjar jangida amir Muzaffar qo'shini yengildi, so'ng Xo'jand, O'ratepa va Jizzax egallandi. 1868-yilda Kaufman Cho'ponotadagi jangdan keyin Samarqandni oldi. Zirabuloqda amir yana mag'lub bo'ldi. Kitob begi Jo'rabek va Shahrisabz begi Bobobek Samarqanddagi rus garnizoniga hujum qildi, lekin shaharni qaytarib ololmadi.",
        "## 1868 va 1873-yilgi shartnomalar",
        "1868-yil 23-iyundagi shartnoma amirlikni Rossiyaga qaram qildi, Samarqand va Kattaqo'rg'on Zarafshon okrugi tarkibiga o'tdi. 1873-yilgi yangi shartnoma Buxoroga rus vakilini tayinlash huquqini berdi. Shartnomaga ko'ra amir 500 ming rubl tovon to'lashi, rus savdogarlariga erkin yo'l ochishi lozim edi.",
        "## Xiva taslim bo'lishi",
        "1873-yilda to'rt tomondan yurgan qo'shin Xivani egalladi. 12-avgustda Muhammad Rahimxon II Gandimiyon shartnomasini imzoladi: Amudaryoning o'ng sohili Rossiyaga o'tdi, xonlik 2 million 200 ming rubl tovonni 20 yilda to'laydigan bo'ldi. Xon mustaqil tashqi siyosat yuritish huquqidan ham mahrum bo'ldi.",
        "## Qo'qon xonligining tugatilishi",
        "1875-yilda xalq Xudoyorxonga qarshi qo'zg'oldi, u qochgach, taxtga Nasriddinbek chiqdi. Yangi xon og'ir shartnoma imzolagach, kurashni Po'latxon davom ettirdi. General Skobelev qo'zg'olonni qonga botirdi. 1876-yil fevralda xonlik tugatilib, Farg'ona viloyati tuzildi. 1885-yilgacha turkman yerlari ham bosib olindi. Ko'ktepa qal'asi 1881-yilda qattiq jangdan so'ng olindi. Shu tariqa O'rta Osiyoning bosib olinishi yigirma yildan ortiq davom etdi.",
    ],
    4: [
        "## \"Harbiy-xalq boshqaruvi\"",
        "1865-yildagi Muvaqqat nizom bosib olingan yerlarni harbiylar qo'liga topshirdi. General-gubernator ham fuqarolik, ham harbiy hokimiyatga ega edi. Viloyatlarni harbiy gubernatorlar, uyezdlarni zobitlar boshqarardi. Markaziy hokimiyat esa Harbiy vazirlik orqali o'lkani Peterburgdan boshqarardi.",
        "## Quyi bosqich",
        "Mingboshi, oqsoqol, ellikboshi, qozi va biy lavozimlari mahalliy aholida qoldirildi. Bu tartib arzon edi va soliq yig'ishni osonlashtirardi, ammo ularning hammasi mustamlaka amaldorlariga bo'ysunardi.",
        "## Shahar Dumasi",
        "1877-yilda Toshkentda shahar Dumasi joriy etildi. 80 ming kishilik Eski shahardan 21 deputat, 3900 kishilik Yangi shahardan esa 48 deputat saylandi. Bu mahalliy aholi huquqsizligining yorqin misoli edi. Dumani rus amaldori bo'lgan shahar boshlig'i boshqargani uchun eski shahar ehtiyojlari ko'pincha e'tibordan chetda qolardi.",
        "## 1886-yilgi Nizom",
        "Aleksandr III tasdiqlagan Nizom o'lka boshqaruvini mustahkamladi, Zarafshon okrugi Samarqand viloyatiga aylantirildi, general-gubernator Kengashi tuzildi. 1885-yildan Buxoroda Rossiyaning siyosiy agentligi ishlab, amirni nazorat qildi. Mahalliy sudlar — qozi va biylar mahkamasi saqlandi, lekin og'ir jinoyatlarni rus sudlari ko'rardi.",
        "## Ko'chirish siyosati va vaqf",
        "Rossiyadan kelgan ko'chmanchilarga yer, pul va kredit berildi, ular besh yil soliqdan ozod edi. Maqsad — o'lkada imperiyaga tayanch yaratish edi. Vaqf mulklari nazorati amaldorlarga o'tib, yangi vaqflar soliqdan ozod qilinmay qo'yildi. Natijada maktab va masjidlarning moddiy ahvoli yomonlashdi.",
    ],
    5: [
        "## Norozilik sabablari",
        "Arzon rus fabrika mollari ko'plab hunarmandlarni kasod qildi. Soliqlar, mehnat majburiyatlari va amaldorlar zo'ravonligi og'irlashdi. 1878-yilda Mingtepada Yetimxon, 1885-yilda Andijon atrofida Darvishxon boshchiligida qo'zg'olon ko'tarildi.",
        "## Vabo isyoni",
        "1892-yilda Toshkentga vabo yetib keldi. Ma'muriyat 12 qabristonni yopdi, chetda esa faqat bittasini ochdi, choralarni xalqqa tushuntirmadi. Odamlar bemorlar qasddan zaharlanmoqda degan mish-mishlarga ishondi. 24-iyunda olomon shahar boshlig'i Putinsev mahkamasiga bordi. U muzokara o'rniga kuch ishlatgach, odamlar uni kaltakladi. Isyonni kazaklar bostirdi. Bu voqea \"Toshotar\" deb ham ataladi. Shundan keyin ma'muriyatga yig'ilishlarni tarqatish, jarima solish va surgun qilish kabi keng huquqlar berildi.",
        "## Andijon qo'zg'oloni",
        "Farg'ona vodiysida yer kam, aholi zich edi, ustiga ustak 1891-yildan Rossiyadan ko'chmanchilar joylashtirildi, vaqf yerlari tortib olindi. 1898-yil mayda Muhammad Ali — Dukchi eshon boshchiligidagi qo'zg'olonchilar Andijon kazarmasiga tunda hujum qildi. Zamonaviy qurol oldida ular chekindi. Dukchi eshon va safdoshlari qatl etildi, ko'pchilik surgun qilindi, qishloqlar jazolandi. Dukchi eshon Mingtepada masjid, madrasa va oshxona qurib, kambag'allarga yordam bergani uchun xalq orasida obro'li edi.",
        "## Ahamiyati",
        "Qo'zg'olon yengilgan bo'lsa-da, xalq mustamlakachilikka ko'nikmaganini butun dunyoga ko'rsatdi. Hukumat esa shundan keyin o'lkada qo'shin sonini ko'paytirdi va diniy arboblar ustidan nazoratni kuchaytirdi.",
    ],
}

TOPICS = [
    topic(1, "Rossiya imperiyasi bosqini arafasida Buxoro amirligi, Qo'qon va Xiva xonliklaridagi ijtimoiy-siyosiy va iqtisodiy ahvol", TEXT[1], [
        tf("Xiva xonligini qo'ng'irotlar sulolasi boshqargan.", "T", "Buxoroni mang'itlar, Qo'qonni minglar."),
        tf("Qo'shbegi Buxoroda bosh vazir vazifasini bajargan.", "T", "Ijro hokimiyati uning qo'lida edi."),
        tf("Xonliklar sanoati rivojlangan davlatlar edi.", "F", "Ular agrar davlatlar edi."),
        tf("Buxoro amiri Stoddart va Konnoli bilan ittifoq tuzgan.", "F", "1842-yilda ularni qatl ettirgan."),
        mcq("Qo'qon xonligini qaysi sulola boshqargan?", ["Minglar", "Mang'itlar", "Qo'ng'irotlar", "Ashtarxoniylar"], "Markazi — Qo'qon shahri."),
        mcq("Xiva xonligida asosiy soliq nomi nima?", ["Solg'ut", "Xiroj", "Zakot", "Barshchina"], "Yer solig'i."),
        mcq("Rossiyaga O'rta Osiyo paxtasi nega ko'proq kerak bo'ldi?", ["AQSHdagi fuqarolar urushi sabab", "Yaponiya bilan urush sabab", "Suvaysh kanali yopilgani uchun", "Hindiston mustaqil bo'lgani uchun"], "Amerika paxtasi yetishmay qoldi."),
        mcq("Rishton qaysi hunar bilan mashhur?", ["Kulolchilik", "Atlas to'qish", "Pichoqchilik", "Zardo'zlik"], "Atlas — Marg'ilonda."),
    ], terms=[
        ("Qo'shbegi", "Buxoro amirligida bosh vazir"),
        ("Xiroj", "hosildan olinadigan yer solig'i"),
        ("Agrar", "qishloq xo'jaligiga asoslangan"),
    ], dates=[("1842-yil", "Stoddart va Konnoli qatl etildi")], people=[
        ("Ch. Stoddart va A. Konnoli", "Buxoroda qatl etilgan ingliz vakillari"),
    ]),

    topic(2, "Rossiya imperiyasining O'rta Osiyoga yurishi va Turkiston general-gubernatorligining tashkil topishi", TEXT[2], [
        tf("Oqmachit 1853-yilda egallangan.", "T", "Birinchi hujum 1852-yilda qaytarilgan."),
        tf("Toshkent Chernyayevning birinchi hujumidayoq taslim bo'lgan.", "F", "1864-yilgi hujum qaytarilgan."),
        tf("Toshkent general-gubernatorlik markazi bo'lgan.", "T", "1867-yildan."),
        tf("Toshkent oqsoqollari shaharni o'z xohishi bilan topshirgan.", "F", "Ular imzo chekishga majburlangan."),
        mcq("Toshkent qachon bosib olindi?", ["1865-yil", "1853-yil", "1867-yil", "1868-yil"], "Iyun oyida."),
        mcq("Toshkent mudofaasiga kim boshchilik qilgan?", ["Aliquli", "Jo'rabek", "Po'latxon", "Bobobek"], "Qo'qon amirlashkari."),
        mcq("Birinchi Turkiston general-gubernatori kim?", ["Kaufman", "Chernyayev", "Skobelev", "Perovskiy"], "1867-yilda tayinlangan."),
        mcq("Oqmachit keyin qanday nomlangan?", ["Perovskiy forti", "Verniy", "Skobelev", "Raim"], "General Perovskiy sharafiga."),
    ], terms=[
        ("General-gubernatorlik", "imperiyadagi yirik ma'muriy hudud"),
        ("Amirlashkar", "Qo'qon qo'shini bosh qo'mondoni"),
    ], dates=[
        ("1853-yil", "Oqmachit egallandi"),
        ("1865-yil", "Toshkent egallandi"),
        ("1867-yil", "Turkiston general-gubernatorligi"),
    ], people=[
        ("M. Chernyayev", "Toshkentni bosib olgan general"),
        ("Aliquli", "Toshkent mudofaasi rahbari"),
        ("K. fon Kaufman", "birinchi general-gubernator"),
    ]),

    topic(3, "Buxoro amirligi va Xiva xonligining Rossiya imperiyasi vassaliga aylanishi", TEXT[3], [
        tf("Gandimiyon shartnomasini Xiva xoni imzolagan.", "T", "1873-yil 12-avgust."),
        tf("Zirabuloq jangida Buxoro g'alaba qozongan.", "F", "Amir qo'shini yengilgan."),
        tf("Qo'qon xonligi 1876-yilda tugatilgan.", "T", "O'rnida Farg'ona viloyati tuzilgan."),
        tf("Buxoro amirligi ham 1876-yilda tugatilgan.", "F", "U qaram davlat sifatida 1920-yilgacha saqlangan."),
        mcq("Xiva qancha tovon to'lashi kerak edi?", ["2 mln 200 ming rubl", "100 ming rubl", "5 mln rubl", "500 ming rubl"], "20 yil davomida."),
        mcq("Qo'qondagi qo'zg'olon rahbari kim?", ["Po'latxon", "Aliquli", "Dukchi eshon", "Jo'rabek"], "Asl ismi Mulla Is'hoq."),
        mcq("Yerjar jangi qachon bo'lgan?", ["1866-yil", "1868-yil", "1873-yil", "1875-yil"], "Buxoroga qarshi birinchi yirik jang."),
        mcq("Samarqandda garnizonga kimlar hujum qildi?", ["Jo'rabek va Bobobek", "Aliquli va Solihbek", "Nasriddinbek va Xudoyorxon", "Yetimxon va Darvishxon"], "Kitob va Shahrisabz beklari."),
    ], terms=[
        ("Vassal", "kuchli davlatga qaram hukmdor"),
        ("Kontributsiya", "yengilgan tomon to'laydigan tovon"),
    ], dates=[
        ("1868-yil 23-iyun", "Buxoro bilan shartnoma"),
        ("1873-yil 12-avgust", "Gandimiyon shartnomasi"),
        ("1876-yil fevral", "Qo'qon xonligi tugatildi"),
    ], people=[
        ("Amir Muzaffar", "Buxoro amiri"),
        ("Muhammad Rahimxon II", "Xiva xoni, shoir"),
        ("Po'latxon", "Qo'qondagi qo'zg'olon rahbari"),
        ("M. Skobelev", "qo'zg'olonni bostirgan general"),
    ]),

    topic(4, "Turkiston o'lkasida siyosiy-ma'muriy boshqaruv tizimi", TEXT[4], [
        tf("Harbiy gubernator faqat qo'shinni boshqargan.", "F", "Fuqarolik hokimiyati ham unda edi."),
        tf("Toshkent Dumasida Eski shahar ko'pchilik o'ringa ega edi.", "F", "Faqat 21 deputat, Yangi shahar 48."),
        tf("Ko'chmanchilar besh yil soliqdan ozod qilingan.", "T", "1886-yilgi Nizom davrida."),
        tf("Qozi va oqsoqollar mahalliy aholidan bo'lgan.", "T", "Quyi boshqaruv saqlab qolingan."),
        mcq("Yangi Nizomni 1886-yilda kim tasdiqladi?", ["Aleksandr III", "Nikolay II", "Kaufman", "Aleksandr II"], "Imperator."),
        mcq("Zarafshon okrugi nimaga aylantirildi?", ["Samarqand viloyatiga", "Farg'ona viloyatiga", "Yettisuv viloyatiga", "Sirdaryo viloyatiga"], "1886-yilgi Nizom bilan."),
        mcq("Toshkentda shahar Dumasi qachon joriy etildi?", ["1877-yil", "1865-yil", "1892-yil", "1905-yil"], "\"Shahar nizomi\" asosida."),
        mcq("Vaqf mulklari nimaga xizmat qilgan?", ["Masjid, maktab va madrasalarga", "Qo'shinni qurollantirishga", "Temiryo'l qurishga", "Ko'chmanchilarga"], "Xayriya mulki."),
    ], terms=[
        ("Vaqf", "diniy va xayriya ishlariga ajratilgan mulk"),
        ("Volost", "bir necha qishloqni birlashtirgan quyi hudud"),
        ("Uyezd", "viloyat tarkibidagi hudud"),
    ], dates=[
        ("1865-yil", "Muvaqqat nizom"),
        ("1877-yil", "Toshkent shahar Dumasi"),
        ("1886-yil", "Turkistonni boshqarish haqidagi Nizom"),
    ]),

    topic(5, "Turkistonda Rossiya imperiyasiga qarshi milliy-ozodlik harakatlari", TEXT[5], [
        tf("Vabo isyoni Toshkentda bo'lgan.", "T", "1892-yil 24-iyunda."),
        tf("Andijon qo'zg'oloniga Dukchi eshon rahbarlik qilgan.", "T", "Asl ismi Muhammad Ali."),
        tf("Ma'muriyat vabo choralarini xalqqa batafsil tushuntirgan.", "F", "Tushuntirilmagani isyonga sabab bo'lgan."),
        tf("Andijon qo'zg'olonidan so'ng mustamlaka hokimiyati ag'darilgan.", "F", "Qo'zg'olon bostirilgan."),
        mcq("Andijon qo'zg'oloni qachon bo'lgan?", ["1898-yil", "1892-yil", "1878-yil", "1916-yil"], "May oyida."),
        mcq("\"Toshotar\" voqeasi qaysi kasallik bilan bog'liq?", ["Vabo", "O'lat", "Chechak", "Bezgak"], "Afg'onistondan tarqalgan."),
        mcq("Mingtepadagi qo'zg'olonga kim boshchilik qilgan?", ["Yetimxon", "Po'latxon", "Putinsev", "Korolkov"], "1878-yilda."),
        mcq("Hunarmandlar nega kasod bo'ldi?", ["Arzon rus fabrika mollari ko'paygani uchun", "Xomashyo tugagani uchun", "Bozorlar yopilgani uchun", "Ular frontga olingani uchun"], "Raqobatga dosh berolmadi."),
    ], terms=[
        ("Eshon", "diniy rahnamo unvoni"),
        ("Dukchi", "yigiruv charxining dukini yasovchi usta"),
    ], dates=[
        ("1878-yil", "Yetimxon qo'zg'oloni"),
        ("1892-yil 24-iyun", "Vabo isyoni"),
        ("1898-yil", "Andijon qo'zg'oloni"),
    ], people=[
        ("Dukchi eshon", "Andijon qo'zg'oloni rahbari"),
        ("S. Putinsev", "Toshkent shahar boshlig'i"),
    ]),
]
