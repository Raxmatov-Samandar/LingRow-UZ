"""9-sinf «O'zbekiston tarixi» (2019) — 38–41-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Toshkentdagi birinchi gimnaziya 1896-yilda emas, 1870–1880-yillarda ochilgan — sana tushirildi.
- Semyonov-Tyanshanskiy "vulqonlar haqida ma'lumot to'plagan" emas, aksincha ular yo'qligini ko'rsatgan — tushirildi.
- Abdulla Qodiriyning "Baxtsiz kuyov" va "Juvonboz" asarlari 1910-yilda emas, 1915-yilda chiqqan; romanlari 1920-yillarda.
- U. Hojibekovning "Go'ro'g'li" operasi 1937-yilda yozilgan, "Arshin mol olon" 1913-yilda — 1910–1912-yilgi
  gastrollarga kirmaydi; faqat "Layli va Majnun" (1908) qoldirildi.
- "Padarkush" 1911-yilda yozilgan, 1914-yil 15-yanvarda Samarqandda sahnalashtirilgan.
- Fitratning "Munozara"si sahna asari emas, publitsistik asar — pyesalar qatoriga qo'shilmadi.
- Sitorai Mohi Xosa shahardan janubda emas, shimolda joylashgan.
- Xudoybergan Devonovning tug'ilgan va vafot etgan yillari manbalarda har xil (1878/1879, 1938/1940) — yozilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "IX bo'lim. Mustamlaka sharoitida Turkistonda madaniy hayot"

TEXT = {
    38: [
        "## An'anaviy maktab va madrasalar",
        "Turkistonda ta'lim asrlar davomida maktab va madrasalarda berilgan. Maktabda 5–6 yil davomida arab alifbosi, \"Haftiyak\" (Qur'onning yettidan bir qismi), \"Chor kitob\", So'fi Olloyor va Hofiz asarlari o'qitilar, matnlar asosan yod olinardi. Madrasa oliy ta'lim berib, diniy-huquqiy mutaxassislar tayyorlardi. Qizlarga alohida otinlar saboq berardi. Mustamlaka davrida bu maktablar saqlanib qoldi, lekin hukumat ularga mablag' ajratmadi.",
        "## Rus-tuzem maktablari",
        "General-gubernator Rozenbax mahalliy aholi orasida rus tili va madaniyatini yoyish, ma'muriyatga tarjimonlar tayyorlash uchun rus-tuzem maktablari loyihasini ishlab chiqdi. Birinchisi 1884-yilda Toshkentda Saidg'ani Saidazimboy uyida ochildi, 1911-yilga kelib ular 89 taga yetdi. O'quv kunining birinchi qismida rus o'qituvchisi, ikkinchisida mahalliy o'qituvchi dars berardi.",
        "## Yangi usul maktablari",
        "Jadidlar ochgan maktablarda din bilan birga tarix, matematika, geografiya va ona tili o'qitilar, o'quvchilarda Vatanga muhabbat tarbiyalanardi. Bunday maktablar Toshkent, Buxoro, Qo'qon, Andijon va Xivada ochildi. Ma'muriyat ularda o'z siyosatiga tahdid ko'rdi: turk va fors adabiyoti taqiqlandi, senzura kiritildi, 1911-yilda 50 ga yaqin maktab yopildi. Ayrim mutaassib ruhoniylar ham maktablarga qarshi chiqdi.",
        "## Milliy matbuot",
        "1870-yildan rasmiy \"Turkestanskiye vedomosti\" va uning o'zbekcha ilovasi \"Turkiston viloyatining gazeti\" chiqib turdi. 1906-yil 27-iyunda Ismoil Obidiy muharrirligida birinchi o'zbek milliy gazetasi \"Taraqqiy\" nashr etildi; bu kun O'zbekistonda matbuot xodimlari kuni sifatida nishonlanadi. Keyin Munavvarqorining \"Xurshid\", Avloniyning \"Shuhrat\" gazetalari, 1913–1915-yillarda \"Samarqand\", \"Sadoi Turkiston\", \"Sadoi Farg'ona\" va \"Oyna\" jurnali paydo bo'ldi.",
    ],
    39: [
        "## Tarix fani",
        "Jadidlar tarixni xonlar almashinuvi emas, xalq tarixi sifatida o'rgatishga intildi. Mulla Olim Maxdum hoji \"Tarixi Turkiston\" asarini o'zbek tilida bosmadan chiqardi. Muhammad Solih 25 yillik izlanishdan so'ng \"Tarixi jadidai Toshkent\"ni, Muhammad Yusuf Bayoniy \"Shajarai Xorazmshohiy\" va \"Xorazm tarixi\"ni yozdi. Arxeolog V. Vyatkin 1908-yilda Samarqandda Ulug'bek rasadxonasi qoldiqlarini topdi. 1895-yilda Arxeologiya havaskorlari to'garagi tuzildi.",
        "## Tabiiy fanlar",
        "Mustamlaka hukumati o'lka boyliklarini o'zlashtirish uchun uni o'rganishga qiziqdi. 1867-yilda mintaqaning bosh xaritasi tuzildi, Toshkentda meteorologiya stansiyasi ochildi. N. Seversov Pomirni, P. Semyonov-Tyanshanskiy Tyanshanni, A. Fedchenko Farg'ona va Zarafshon vodiylarini tekshirdi. 1870-yilda Toshkentda Turkiston xalq kutubxonasi, 1876-yilda Turkiston muzeyi (hozirgi O'zbekiston tarixi davlat muzeyi) tashkil etildi. 1871-yilda tuzilgan O'rta Osiyo olimlar jamiyati esa mablag' yo'qligidan 1893-yilda yopildi.",
        "## Adabiyot",
        "Muqimiy, Furqat, Zavqiy, Anbar otin, Avaz O'tar va Ahmad Donish xalq dardini qalamga oldi. Muqimiy \"Tanobchilar\" va \"Saylov\" kabi hajviyalar hamda sayohatnomalar yozdi. Zavqiy hukmdor va ruhoniylarni tanqid qilgani uchun qamaldi. Anbar otin ayollarning huquqsizligini yozib, ularni tenglikka chaqirdi.",
        "## Jadid adabiyoti",
        "Jadidlar xalqqa tushunarli bo'lgan nasr va dramaga murojaat qildi. Abdulla Qodiriy 1910-yillarda \"Baxtsiz kuyov\" pyesasi va \"Juvonboz\" hikoyasini yozdi. Behbudiyning \"Padarkush\" dramasi jaholat va ma'naviy qashshoqlikni, Nusratilla Qudratillaning \"To'y\" asari isrofgarchilikni qoraladi. 1911–1917-yillarda jadid teatrlarida 25 ta pyesa qo'yildi.",
    ],
    40: [
        "## Xalq teatri",
        "Yozma pyesalardan ancha oldin Turkistonda qiziqchi, masxaraboz va qo'g'irchoqbozlarning tomoshalari mashhur edi. Ular ochko'z boylar, chalasavod mullalar va amalparast beklarni kulgi qilardi. Qo'qonda Zokir eshon, Buxoroda To'la masxara uyushmalari dong taratgan, qo'g'irchoq teatrining bosh qahramoni Kachal Polvon edi. Xorazmda kulgili va xatarli o'yinlar alohida turkum edi.",
        "## Yangi teatrning kirib kelishi",
        "1870-yilda Turkistonga Samara teatri, 1910-yilda rus aktrisasi V. Komissarjevskaya truppasi keldi. 1910-yillarda tatar va ozarbayjon truppalarining gastrollari, ayniqsa U. Hojibekovning \"Layli va Majnun\"i o'zbek tomoshabinlariga katta ta'sir qildi.",
        "## Milliy teatr",
        "Jadidlar teatrni xalqni uyg'otish vositasi deb bildi; Behbudiy uni ibratxona deb atagan. Uning 1911-yilda yozgan \"Padarkush\" dramasi 1914-yil yanvarda Samarqandda sahnaga qo'yildi va o'zbek milliy teatrini boshlab berdi. O'sha yili Abdulla Avloniy Toshkentda \"Turon\" truppasini tuzib, u ham ishni \"Padarkush\"dan boshladi. 1916-yilda Qo'qonda Hamza Hakimzoda Niyoziy havaskorlar teatrini tashkil qilib, \"Zaharli hayot yoxud ishq qurbonlari\" pyesasini qo'ydi. Shu yillarda Mannon Uyg'ur va Ma'suma Qoriyeva san'atga kirib keldi.",
        "## Musiqa va foto",
        "Xalq orasida terma, lapar, yalla va ashula keng tarqalgan, baxshilar \"Alpomish\" va \"Go'ro'g'li\" dostonlarini kuylardi. Maqomlar mumtoz musiqaning eng yuksak namunasi edi. Shoir va bastakor Xiva xoni Muhammad Rahimxon II (Feruz) Xorazm maqomlariga homiylik qilib, ularni buzib ijro etishni taqiqladi. Uning himoyasida Xudoybergan Devonov 1903-yildan Xivani suratga olib, birinchi o'zbek fotografi va kinooperatori bo'ldi.",
    ],
    41: [
        "## Me'morchilik maktablari",
        "Iqtisodiy qiyinchilik va urushlarga qaramay, Buxoro va Xorazm ustalari an'anaviy me'morchilikni saqlab qoldi. Buxoroda Shirin Murodov, Ibrohim Hofizov kabi ustalar ishladi. Xorazm maktabi peshtoq va shiplarga bitilgan nafis arabiy yozuvlar, koshin va yog'och o'ymakorligi bilan ajralib turardi. Xivadagi Islomxo'ja minorasi 1908–1910-yillarda islohotchi bosh vazir Islomxo'ja tashabbusi va mablag'i bilan qurildi. Farg'ona vodiysida XIX asr oxirida bunyod etilgan Andijon jome masjidi milliy me'morchilikning yirik namunasidir.",
        "## Yevropa uslubi",
        "Paxsa va xom g'isht yonida pishiq to'rtburchak g'isht, tunuka, faner va oyna ishlatila boshlandi. Shaharlarning rus qismida kazarma, ma'muriy binolar va amaldorlar qarorgohlari qurildi.",
        "## Ikki uslub uyg'unligi",
        "Buxoro amirining yozgi saroyi Sitorai Mohi Xosada Sharq va G'arb an'analari birlashdi. Uning mashhur Oq zalini Shirin Murodov boshchiligidagi ganchkorlar ikki yilda bezadi. Amir bu yerda chet el elchilarini qabul qilardi. Xivadagi Nurullaboy saroyi (1904–1912) yetti xonali bo'lib, parket pol, koshinli pech va katta rangli oynalari bor edi; Nikolay II unga ikkita qandil sovg'a qilgan.",
        "## Tasviriy va amaliy san'at",
        "Ahmad Donish va Abdulxoliq maxdum kabi miniaturachilar an'anani davom ettirdi. Devoriy naqshlarda ilgari uchramagan manzaralar — kema, temiryo'l va hayvonlar paydo bo'lib, san'at real tasvirga yaqinlashdi. Naqsh san'atining markazi Buxoro edi: oq rang baxt va omad, qizil rang quvonch va salomatlik ramzi hisoblanardi.",
    ],
}

TOPICS = [
    topic(38, "Ta'lim tizimi. Matbuot", TEXT[38], [
        tf("Birinchi rus-tuzem maktabi 1884-yilda Toshkentda ochilgan.", "T", "Saidg'ani Saidazimboy uyida."),
        tf("\"Taraqqiy\" birinchi o'zbek milliy gazetasi hisoblanadi.", "T", "1906-yil 27-iyunda chiqqan."),
        tf("Jadid maktablarida faqat diniy fanlar o'qitilgan.", "F", "Tarix, matematika, geografiya ham o'qitilgan."),
        tf("Mustamlaka ma'muriyati yangi usul maktablarini qo'llab-quvvatlagan.", "F", "1911-yilda 50 ga yaqini yopilgan."),
        mcq("Rus-tuzem maktablari loyihasini kim ishlab chiqqan?", ["G. Rozenbax", "N. Ostroumov", "V. Vyatkin", "A. Fedchenko"], "General-gubernator (1884–1889)."),
        mcq("\"Taraqqiy\" gazetasining muharriri kim edi?", ["Ismoil Obidiy", "Munavvarqori", "Abdulla Avloniy", "Ahmadjon Bektemirov"], "Darslikda Ismoil Obidov deb berilgan."),
        mcq("Abdulla Avloniy qaysi gazetaga muharrirlik qilgan?", ["\"Shuhrat\"", "\"Xurshid\"", "\"Osiyo\"", "\"Taraqqiy\""], "1907–1908-yillarda."),
        mcq("\"Haftiyak\" nima?", ["Qur'onning yettidan bir qismi", "She'rlar devoni", "Haftalik gazeta", "Hisob darsligi"], "Maktabda alifbodan keyin o'qitilgan."),
    ], terms=[
        ("Rus-tuzem maktabi", "mahalliy bolalarga rus tilini o'rgatgan maktab"),
        ("Otin", "qizlarga dars bergan ayol o'qituvchi"),
        ("Senzura", "nashrlarni davlat nazorati"),
    ], dates=[
        ("1870-yil", "\"Turkestanskiye vedomosti\" chiqa boshladi"),
        ("1884-yil", "birinchi rus-tuzem maktabi"),
        ("1906-yil 27-iyun", "\"Taraqqiy\" gazetasi"),
        ("1911-yil", "50 ga yaqin jadid maktabi yopildi"),
    ], people=[
        ("Ismoil Obidiy", "\"Taraqqiy\" muharriri"),
        ("Munavvarqori", "\"Xurshid\" muharriri, jadid"),
        ("N. Ostroumov", "\"Turkiston viloyatining gazeti\" muharriri"),
    ]),

    topic(39, "Turkistonda ilm-fan taraqqiyoti", TEXT[39], [
        tf("Ulug'bek rasadxonasi qoldiqlarini V. Vyatkin topgan.", "T", "1908-yilda Samarqandda."),
        tf("Turkiston muzeyi 1876-yilda Toshkentda tashkil etilgan.", "T", "Hozirgi O'zbekiston tarixi davlat muzeyi."),
        tf("Muqimiy \"Padarkush\" dramasining muallifi.", "F", "Uni Behbudiy yozgan."),
        tf("O'rta Osiyo olimlar jamiyati uzluksiz 1917-yilgacha ishlagan.", "F", "1893-yilda mablag' yo'qligidan yopilgan."),
        mcq("\"Tarixi Turkiston\" asarini kim yozgan?", ["Mulla Olim Maxdum hoji", "Muhammad Solih", "Muhammad Yusuf Bayoniy", "Ahmad Donish"], "O'zbek tilida bosmadan chiqqan."),
        mcq("\"Tanobchilar\" hajviyasi kimniki?", ["Muqimiy", "Furqat", "Avaz O'tar", "Anbar otin"], "U sayohatnomalar ham yozgan."),
        mcq("\"To'y\" asarining muallifi kim?", ["Nusratilla Qudratilla", "Abdulla Qodiriy", "Hamza", "Fitrat"], "Isrofgar to'ylar tanqid qilingan."),
        mcq("Ayollar huquqsizligini she'rlarida yozgan qo'qonlik shoira kim?", ["Anbar otin", "Uvaysiy", "Nodira", "Ma'suma Qoriyeva"], "Ayollarni tenglikka chaqirgan."),
    ], terms=[
        ("Meteorologiya", "atmosfera va ob-havo haqidagi fan"),
        ("Felyeton", "illatlarni hajv qiluvchi maqola"),
        ("Nasr", "she'r bo'lmagan badiiy asar"),
    ], dates=[
        ("1870-yil", "Turkiston xalq kutubxonasi"),
        ("1876-yil", "Turkiston muzeyi"),
        ("1895-yil", "Arxeologiya havaskorlari to'garagi"),
        ("1908-yil", "Ulug'bek rasadxonasi topildi"),
    ], people=[
        ("V. Vyatkin", "arxeolog, rasadxonani topgan"),
        ("Muhammad Yusuf Bayoniy", "xorazmlik tarixchi"),
        ("Muqimiy", "hajvchi shoir"),
        ("Abdulla Qodiriy", "yozuvchi, jadid nasri vakili"),
    ]),

    topic(40, "Teatr va musiqa san'ati", TEXT[40], [
        tf("Qo'g'irchoq teatrining bosh qahramoni Kachal Polvon bo'lgan.", "T", "Bunday tomoshalar juda ommabop edi."),
        tf("\"Padarkush\" birinchi marta Samarqandda sahnalashtirilgan.", "T", "1914-yil yanvarda, Behbudiy rahbarligida."),
        tf("\"Turon\" truppasini Hamza tuzgan.", "F", "Uni Abdulla Avloniy Toshkentda tuzgan."),
        tf("Feruz Xorazm maqomlarini taqiqlagan.", "F", "Ularga homiylik qilgan."),
        mcq("Hamza 1916-yilda qaysi shaharda teatr tashkil qilgan?", ["Qo'qon", "Toshkent", "Buxoro", "Xiva"], "Birinchi spektakl — \"Zaharli hayot\"."),
        mcq("Birinchi o'zbek fotografi va kinooperatori kim?", ["Xudoybergan Devonov", "Mannon Uyg'ur", "Zokir eshon", "Shirin Murodov"], "1903-yildan Xivani suratga olgan."),
        mcq("Feruz taxallusi bilan kim tanilgan?", ["Muhammad Rahimxon II", "Asfandiyorxon", "Amir Olimxon", "Islomxo'ja"], "Xiva xoni, shoir va bastakor."),
        mcq("Teatrni ibratxona deb kim atagan?", ["Mahmudxo'ja Behbudiy", "Abdulla Avloniy", "V. Komissarjevskaya", "To'la masxara"], "Jadidlar teatrni tarbiya vositasi deb bilgan."),
    ], terms=[
        ("Maqom", "yirik turkumli mumtoz musiqa asari"),
        ("Baxshi", "doston kuylovchi xalq san'atkori"),
        ("Truppa", "teatr jamoasi"),
        ("Gastrol", "boshqa shaharlarda tomosha ko'rsatish"),
    ], dates=[
        ("1911-yil", "\"Padarkush\" yozildi"),
        ("1914-yil", "\"Padarkush\" sahnada, \"Turon\" truppasi"),
        ("1916-yil", "Hamzaning Qo'qondagi teatri"),
    ], people=[
        ("Mahmudxo'ja Behbudiy", "\"Padarkush\" muallifi"),
        ("Abdulla Avloniy", "\"Turon\" truppasi asoschisi"),
        ("Hamza Hakimzoda Niyoziy", "dramaturg, Qo'qon teatri tashkilotchisi"),
        ("Xudoybergan Devonov", "birinchi o'zbek fotografi va kinooperatori"),
    ]),

    topic(41, "Me'morchilik va tasviriy san'at", TEXT[41], [
        tf("Sitorai Mohi Xosa Buxoro amirining yozgi saroyi bo'lgan.", "T", "Unda chet el elchilari qabul qilingan."),
        tf("Islomxo'ja minorasi Xivada qurilgan.", "T", "1908–1910-yillarda."),
        tf("Nurullaboy saroyi Samarqandda joylashgan.", "F", "U Xivada."),
        tf("Bu davr devoriy naqshlarida hech qanday yangi tasvir paydo bo'lmagan.", "F", "Kema, temiryo'l va hayvonlar tasvirlandi."),
        mcq("Sitorai Mohi Xosaning Oq zalini kim boshchiligida bezashgan?", ["Usta Shirin Murodov", "Odina Muhammad Murod", "Ahmad Donish", "Islomxo'ja"], "Ganchkorlar ikki yil ishlagan."),
        mcq("Nurullaboy saroyiga Nikolay II nima sovg'a qilgan?", ["Ikkita qandil", "Minora soati", "Parket pol", "Gilam"], "Kichik elektr uskunasi bilan birga."),
        mcq("Naqsh san'atining markazi qaysi shahar edi?", ["Buxoro", "Toshkent", "Andijon", "Jizzax"], "Ustalar asriy an'anani rivojlantirgan."),
        mcq("Buxoro naqshida oq rang nimani anglatgan?", ["Baxt va omad", "Salomatlik", "Motam", "Boylik"], "Qizil — quvonch va salomatlik."),
    ], terms=[
        ("Ganch", "bezak uchun ishlatiladigan gips aralashma"),
        ("Peshtoq", "bino kirish qismining baland ravoqi"),
        ("Miniatura", "nafis kichik rasm"),
        ("Koshin", "sirlangan bezak g'isht yoki plitka"),
    ], dates=[
        ("1904–1912-yillar", "Nurullaboy saroyi qurilishi"),
        ("1908–1910-yillar", "Islomxo'ja minorasi"),
    ], people=[
        ("Shirin Murodov", "buxorolik ganchkor usta"),
        ("Islomxo'ja", "Xiva bosh vaziri, minora homiysi"),
        ("Ahmad Donish", "ma'rifatparvar va miniaturachi"),
    ]),
]
