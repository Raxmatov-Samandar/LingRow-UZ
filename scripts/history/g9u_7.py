"""9-sinf «O'zbekiston tarixi» (2019) — 29–32-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- "673 ming kishi o'ldirildi" degan raqam ishonchli manbaga tayanmaydi — tushirildi; qurbonlar soni
  "o'n minglab", qochqinlar "yuz minglab" deb umumlashtirildi (qochqinlarning ko'pi Yettisuvdan Xitoyga ketgan).
- Antanta tarkibiga Rossiya, Angliya va Fransiya kirgan; urush 1914-yil 1-avgustda (Rossiya uchun) boshlangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "VII bo'lim. Turkiston va Birinchi jahon urushi"

TEXT = {
    29: [
        "## Urush va imperiya",
        "XX asr boshida yirik davlatlar mustamlakalar uchun keskin raqobatga kirishdi. Birinchi jahon urushida Rossiya Angliya va Fransiya bilan birga Antanta ittifoqi tomonida qatnashdi. G'arbiy Yevropadan ancha orqada qolgan Rossiya iqtisodiyoti urush yukini ko'tara olmadi: moliya inqirozga uchradi, temiryo'llarda tartibsizlik boshlandi, xo'jalik aloqalari uzildi. Podsho hukumati xarajatlarning katta qismini mustamlakalar, jumladan Turkiston zimmasiga yukladi.",
        "## Turkistonga ta'siri",
        "Safarbarlik bilan o'lkadagi 19–43 yoshli yevropalik erkaklar frontga chaqirildi — bu hosil yig'imi paytiga to'g'ri kelib, ko'chib kelganlar oilalarini boquvchisiz qoldirdi. 1914-yilda Turkistonda \"favqulodda muhofaza holati\" e'lon qilinib, tartibni buzganlar 50 so'mgacha jarima yoki 3 oygacha qamoq bilan jazolanadigan bo'ldi. Urushning bir yilida soliqlar 50 foizga oshdi, maorif va madaniyatga xarajatlar kamaydi, mayda kredit deyarli yo'qoldi. 1915-yildan paxtaga qat'iy davlat narxi joriy etildi: umumiy qimmatchilik sharoitida bu narx paxtakorning xarajatini ham qoplamasdi. Qishloq xo'jaligi vayron bo'lib, oziq-ovqat taqchil va qimmat bo'ldi.",
        "## 1916-yil 25-iyun farmoni",
        "Front ortida mudofaa inshootlari qurish, yuk tashish va boshqa ishlar uchun qo'l yetishmay qoldi. Shunda hukumat ilgari harbiy xizmatga olinmagan mustamlaka xalqlaridan foydalanishga qaror qildi. 1916-yil 25-iyunda Nikolay II Turkiston, Sibir va Kavkazning 19 yoshdan 43 yoshgacha bo'lgan erkaklarini front ortidagi ishlarga — mardikorlikka safarbar qilish haqida farmon chiqardi.",
    ],
    30: [
        "## Mardikorlik ro'yxatlari",
        "Farmonga ko'ra Sirdaryo viloyatidan 87 ming, Samarqanddan 38 ming, Farg'onadan 50 ming kishi olinishi kerak edi; Farg'onada bu har besh xonadondan bir kishi degani edi. Ishchi kuchining ketishi oilalarni ochlikka, qishloq xo'jaligini inqirozga mahkum etardi. Ro'yxat tuzishda ham adolatsizlik avj oldi: boylar pora berib o'g'illarini ro'yxatdan chiqarar, kambag'al oilaning yolg'iz boquvchisi esa yozib qo'yilardi.",
        "## Ogohlantirish e'tiborsiz qoldi",
        "Farg'ona harbiy gubernatori A. Gippius safarbarlik katta g'alayonga olib kelishi mumkinligini yuqoriga xabar qildi. Ammo markaz buni podsho farmonini bajarmaslik deb bilib, uni lavozimidan bo'shatdi.",
        "## Qo'zg'olon o'lka bo'ylab",
        "4-iyulda Xo'jandda ko'p sonli aholi mardikorlikdan bosh tortdi, 5-iyulda Urgutda, keyin Samarqand atrofidagi boshqa qishloqlarda chiqishlar bo'ldi: odamlar ro'yxatlarni yirtib, ularni tuzgan amaldorlarni kaltakladi. 9-iyulda Andijonda, 10-iyulda Eski Marg'ilonda 25 mingga yaqin kishi norozilik bildirdi; Marg'ilonda harbiylar 63 kishini otib o'ldirdi. 11-iyulda Toshkentda Beshyog'ochdagi politsiya mahkamasi oldiga to'plangan olomonni o'qqa tutishdi: 11 kishi halok bo'ldi. Shu yerda Rizvonbibi Ahmadjonova \"o'ldirsangiz ham o'g'illarimizni bermaymiz\" deb chiqib, og'ir yaralandi. Namanganda ham qurolsiz olomonga qarshi askarlar tashlandi. Harakatda dehqon, hunarmand, ishchi, mayda savdogar, ayollar va bolalar ham qatnashgan.",
    ],
    31: [
        "## Sabablari",
        "Jizzax aholisi asosan g'alla yetishtirardi. Yerlarning ko'chib kelganlarga berilishi va soliqlarning oshishi ularning ahvolini og'irlashtirgan edi. Jizzax uyezdidan 11 ming mardikor olinishi belgilandi. 3-iyulda farmon e'lon qilinishi bilan norozilik boshlandi, 5-iyulda ilk g'alayonlar bo'ldi. Qo'zg'olonga Nazirxo'ja eshon va Abdurahmon jevachi rahbarlik qildi, Toshkent va Samarqandga ham vakillar yuborildi.",
        "## Qo'zg'olon",
        "13-iyulda Damin kulol boshchiligidagi hunarmandlar oqsoqol Mirzayor Xudoyorovdan ro'yxatni talab qildi; u asosan kambag'allardan tuzilgan edi. Oqsoqol ro'yxatni bermay odamlarni haqorat qilgach, ketmon va tayoq bilan qurollangan olomon yangi shaharga yo'l oldi, uyezd boshlig'i ularni to'xtata olmadi. Qo'zg'olonchilar temiryo'l stansiyalari, telegraf simlari va ko'priklarni buzdi. 14-iyulda Abdurahmon jevachi uyida yig'ilish o'tkazilib, Jizzax yaqinidagi Kuyaboshida birlashishga kelishildi.",
        "## Bostirilishi",
        "18-iyulda Turkistonda harbiy holat e'lon qilindi. Polkovnik Ivanov boshchiligida 13 rota soldat, artilleriya va kazaklar — 2,5 ming kishilik qo'shin Jizzaxni to'p va pulemyotdan o'qqa tutdi, keyin Zomin va Sangzorga yurdi. Abdurahmon jevachi 600 kishi bilan 20–21-iyulda qarshilik ko'rsatdi, lekin yengildi. Qishloqlar yoqildi, qariyalar, ayollar va bolalar ham jazodan chetda qolmadi, 3 ming kishi hibsga olindi. Abdurahmon jevachi, Nazirxo'ja eshon va boshqa rahbarlar o'limga hukm qilindi, ko'p oilalar uylaridan cho'lga haydaldi. Voqealar tarixda \"Jizzax fojiasi\" nomini oldi.",
    ],
    32: [
        "## Xarakteri",
        "1916-yilgi qo'zg'olon milliy-ozodlik xarakteriga ega edi: uning asosiy kuchi xalq ommasi bo'lib, u toptalgan huquqlar va din uchun mustamlakachilikka qarshi kurashdi. Bir rus amaldori o'shanda urush frontlariga \"yangi Turkiston fronti\" qo'shildi, degan edi. Qo'zg'olonda barcha tabaqalar, hatto qariyalar va ayollar ham qatnashdi.",
        "## Mag'lubiyat sabablari",
        "Qo'zg'olonchilar asosan harbiy ishdan bexabar dehqon va hunarmandlar bo'lib, oddiy ish qurollari bilan zamonaviy qo'shinga qarshi chiqdi. Ular turli joylarda alohida harakat qilib, yagona rahbarlik, birdamlik va harbiy reja yo'q edi.",
        "## Oqibatlari",
        "Qo'zg'olon xalqqa katta talafot keltirdi: qo'zg'olonchi qishloqlar yoqildi, yozda bo'lgani uchun ekin va hosil nobud bo'lib, aholi qish uchun oziq-ovqat zaxirasidan ayrildi. O'n minglab kishi halok bo'ldi, yuz minglab kishi, ayniqsa Yettisuvdagi qozoq va qirg'izlar, chet elga qochdi, ko'p mol-mulk musodara qilindi.",
        "## Ahamiyati",
        "1916-yilgi qo'zg'olon butun mustamlaka davridagi eng keng va kuchli xalq harakati bo'ldi. U Turkiston xalqlarining ozodlik tuyg'usi so'nmaganini ko'rsatdi va hukumatni ayrim yon berishlarga majbur qildi. Jizzax voqealari Fozil Yo'ldosh o'g'lining \"Jizzax qo'zg'oloni\" dostonida aks etgan.",
    ],
}

TOPICS = [
    topic(29, "Birinchi jahon urushining boshlanishi va uning Turkistonga ta'siri", TEXT[29], [
        tf("Rossiya Birinchi jahon urushida Antanta tomonida qatnashgan.", "T", "Angliya va Fransiya bilan."),
        tf("1915-yildan paxtaga qat'iy davlat narxi joriy etilgan.", "T", "U paxtakor xarajatini qoplamasdi."),
        tf("Urush yillarida Turkistonda soliqlar kamaytirilgan.", "F", "Bir yilda 50 foizga oshgan."),
        tf("1916-yil farmoni faqat Turkistonga tegishli edi.", "F", "Sibir va Kavkaz ham kiritilgan."),
        mcq("Mardikorlik haqidagi farmon qachon chiqdi?", ["1916-yil 25-iyun", "1914-yil 1-avgust", "1917-yil fevral", "1898-yil 17-may"], "Nikolay II farmoni."),
        mcq("Farmon qaysi yoshdagi erkaklarni safarbar qildi?", ["19–43", "16–60", "25–35", "18–21"], "Front ortidagi ishlar uchun."),
        mcq("1914-yilda Turkistonda qanday holat e'lon qilindi?", ["Favqulodda muhofaza holati", "Respublika", "Muxtoriyat", "Tinchlik"], "Nazorat va jazo kuchaydi."),
        mcq("Antantaga qaysi davlatlar kirgan?", ["Rossiya, Angliya, Fransiya", "Germaniya, Avstriya-Vengriya", "Turkiya, Bolgariya", "Yaponiya, Xitoy"], "Uchlik ittifoqqa qarshi blok."),
    ], terms=[
        ("Antanta", "Rossiya, Angliya va Fransiya ittifoqi"),
        ("Safarbarlik", "aholini urush yoki ishga chaqirish"),
        ("Mardikor", "front ortidagi ishlarga olingan ishchi"),
    ], dates=[
        ("1914-yil", "favqulodda muhofaza holati"),
        ("1915-yil", "paxtaga qat'iy narx"),
        ("1916-yil 25-iyun", "mardikorlik farmoni"),
    ], people=[
        ("Nikolay II", "Rossiya imperatori (1894–1917)"),
    ]),

    topic(30, "Turkistonda 1916-yilgi qo'zg'olonning boshlanishi", TEXT[30], [
        tf("1916-yil 4-iyulda Xo'jandda norozilik bo'lgan.", "T", "Aholi mardikorlikdan bosh tortgan."),
        tf("Boylar pora berib o'g'illarini ro'yxatdan chiqargan.", "T", "Kambag'allar esa yozilgan."),
        tf("Gubernator Gippius ogohlantirgani uchun mukofotlangan.", "F", "U lavozimidan bo'shatilgan."),
        tf("Qo'zg'olonda ayollar qatnashmagan.", "F", "Masalan, Rizvonbibi Ahmadjonova."),
        mcq("Sirdaryo viloyatidan qancha mardikor olinishi kerak edi?", ["87 ming", "38 ming", "50 ming", "11 ming"], "Eng ko'p."),
        mcq("Toshkentda qo'zg'olonchilar qayerga to'plangan?", ["Beshyog'ochdagi politsiya mahkamasiga", "Oqmasjidga", "Kogonga", "Arkka"], "11-iyulda."),
        mcq("Eski Marg'ilonda necha kishi yig'ilgan?", ["25 mingga yaqin", "400", "1500", "100 ming"], "10-iyulda."),
        mcq("Qo'zg'olon dastlab qayerdan boshlandi?", ["Xo'jand", "Xiva", "Buxoro", "Nukus"], "4-iyulda."),
    ], terms=[
        ("Mardikorlik", "front ortidagi majburiy ish"),
        ("Rota", "harbiy bo'linma"),
    ], dates=[
        ("1916-yil 4-iyul", "Xo'jand chiqishi"),
        ("1916-yil 11-iyul", "Toshkent voqeasi"),
    ], people=[
        ("A. Gippius", "Farg'ona gubernatori"),
        ("Rizvonbibi Ahmadjonova", "Toshkent qo'zg'oloni faoli"),
    ]),

    topic(31, "Jizzax qo'zg'oloni", TEXT[31], [
        tf("Jizzax qo'zg'oloniga Nazirxo'ja eshon rahbarlik qilgan.", "T", "Abdurahmon jevachi bilan birga."),
        tf("Qo'zg'olonchilar temiryo'l va telegrafni buzgan.", "T", "13-iyulda."),
        tf("Qo'zg'olonchilar zamonaviy qurollar bilan qurollangan.", "F", "Ketmon va tayoq bilan chiqqan."),
        tf("Bostirishga polkovnik Ivanov boshchilik qilgan.", "T", "2,5 ming kishilik qo'shin bilan."),
        mcq("Jizzax uyezdidan qancha mardikor olinishi kerak edi?", ["11 ming", "87 ming", "50 ming", "1 ming"], "Samarqand viloyatining uyezdi."),
        mcq("Ro'yxatni bermagan oqsoqol kim?", ["Mirzayor Xudoyorov", "Damin kulol", "Abdurahmon jevachi", "Ivanov"], "U odamlarni haqorat qilgan."),
        mcq("\"Jevachi\" so'zi nimani bildiradi?", ["Qurol-aslahaxona boshlig'i", "Qozi", "Savdogar", "Tabib"], "Jeva — qurol."),
        mcq("Jizzax voqealari qaysi dostonda aks etgan?", ["Fozil Yo'ldosh o'g'lining \"Jizzax qo'zg'oloni\"", "\"Alpomish\"", "\"Qirqqiz\"", "\"Bo'zatov\""], "Xalq baxshisi asari."),
    ], terms=[
        ("Jevachi", "qurol-aslahaxona boshlig'i"),
        ("Pulemyot", "tez otar avtomatik qurol"),
        ("Harbiy holat", "hokimiyat harbiylarga o'tadigan holat"),
    ], dates=[
        ("1916-yil 13-iyul", "Jizzaxda qo'zg'olon"),
        ("1916-yil 18-iyul", "Turkistonda harbiy holat"),
    ], people=[
        ("Nazirxo'ja eshon", "Jizzax qo'zg'oloni rahbari"),
        ("Abdurahmon jevachi", "Jizzax qo'zg'oloni rahbari"),
        ("Damin kulol", "hunarmandlar yetakchisi"),
    ]),

    topic(32, "Turkistonda 1916-yilgi voqealarning oqibatlari va ahamiyati", TEXT[32], [
        tf("1916-yilgi qo'zg'olon milliy-ozodlik xarakterida edi.", "T", "Asosiy kuch xalq ommasi."),
        tf("Qo'zg'olon tufayli ko'p hosil nobud bo'lgan.", "T", "U yozda bo'lgan."),
        tf("Qo'zg'olonchilarda yagona rahbarlik va aniq reja bo'lgan.", "F", "Ular alohida-alohida harakat qilgan."),
        tf("Qo'zg'olon hukumatni hech qanday yon berishga majbur qilmagan.", "F", "U ayrim yengilliklarga majbur bo'lgan."),
        mcq("Rus amaldori vaziyatni qanday baholagan?", ["Yangi Turkiston fronti qo'shildi", "O'lka tinch", "Bu oddiy janjal", "Urush tugadi"], "Qo'zg'olon ko'lamini ko'rsatadi."),
        mcq("Mag'lubiyat sabablaridan biri qaysi?", ["Harbiy tayyorgarlik yo'qligi", "Qurolning ko'pligi", "Chet el yordami", "Qishki sovuq"], "Asosan dehqon va hunarmandlar edi."),
        mcq("Ko'pchilik qochqinlar qayerga ketgan?", ["Chet elga (Xitoyga)", "Moskvaga", "Kavkazga", "Qrimga"], "Ayniqsa Yettisuvdan."),
        mcq("1916-yilgi qo'zg'olon mustamlaka davrida qanday o'rinda turadi?", ["Eng keng va kuchli harakat", "Eng kichik", "Yagona saroy fitnasi", "Faqat shahar harakati"], "U butun o'lkani qamradi."),
    ], terms=[
        ("Musodara", "mulkni majburan tortib olish"),
        ("Milliy-ozodlik harakati", "mustamlakaga qarshi xalq kurashi"),
    ], dates=[
        ("1916-yil yozi", "o'lka bo'ylab qo'zg'olonlar"),
    ], people=[
        ("Fozil Yo'ldosh o'g'li", "baxshi, doston muallifi"),
    ]),
]
