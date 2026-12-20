"""10-sinf «O'zbekiston tarixi» (2022) — 25–28-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar va qo'shimchalar:
- 27-mavzu darslikda 1945-yilgi gazeta xabari (qo'shimcha o'qish); Sobir Rahimovning qisqa tarjimayi holi qo'shildi.
- Berlin operatsiyasi 2-mayda shahar taslim bo'lishi bilan tugagan; taslim hujjati 8-mayga o'tib 9-mayda imzolangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. O'zbekiston Ikkinchi jahon urushi yillarida"

TEXT = {
    25: [
        "## Urush boshlanishi",
        "1941-yil 22-iyunda Germaniya SSSRga hujum qildi. Ertasi kuni Toshkentda ko'p ming kishilik miting o'tdi. Hokimiyat Davlat mudofaa komitetiga to'plandi. Urush yillarida O'zbekistondan 1 million 951 mingga yaqin kishi safarbar etildi.",
        "## Evakuatsiya va mehr-oqibat",
        "Front hududlaridan O'zbekistonga 1,5 million kishi ko'chirildi, ularning 200 mingdan ortig'i yetim bolalar edi. Toshkentlik temirchi Shoahmad Shomahmudov va Bahri Akromova 14 bolani, kattaqo'rg'onlik Hamid Samadov 13 bolani, samarqandlik Fotima Qosimova 10 bolani asrab oldi. 120 dan ortiq gospital yaradorlarni davoladi.",
        "## Sanoat front xizmatida",
        "Respublikaga 151 ta korxona ko'chirib keltirildi, qisqa muddatda ishga tushirildi. 300 ga yaqin korxona samolyot, aviamotor, bomba, mina, radiolampa va boshqa harbiy mahsulot ishlab chiqardi. Frontga ketganlar o'rnini ayollar, qariyalar va o'smirlar egalladi. Kattalar kuniga 11 soatgacha ishladi.",
        "## Qishloq xo'jaligi",
        "Dehqonlar davlatga 4 million tonnadan ortiq paxta va 1,2 million tonnadan ortiq don topshirdi. Qand lavlagi yetishtirila boshlandi, kanallar qazildi. Mashina va otlarning bir qismi frontga ketgani uchun ishning ko'pi qo'lda bajarildi.",
        "## Xalq yordami",
        "Aholi mudofaa jamg'armasiga 650 million rublga yaqin pul, zargarlik buyumlari va zayom berdi. Bu mablag'ga tank, samolyot va zirhli poyezdlar qurildi. Respublikaga bu yillarda Usmon Yusupov rahbarlik qildi.",
    ],
    26: [
        "## Dastlabki janglar",
        "O'zbekistonliklar urushning birinchi kunidan jang qildi. Brest qal'asida Avazmat Niyozmatov halok bo'ldi. Qo'chqor Turdiyev 1942-yilda o'zbeklardan birinchi bo'lib Sovet Ittifoqi Qahramoni unvonini oldi. Moskva ostonasida Zebo G'aniyeva snayper sifatida nom chiqardi.",
        "## Burilish davri",
        "Respublikada 9 ta o'qchi brigada va 5 ta otliq diviziya tuzildi, ularga asosan mahalliy yigitlar olindi. Stalingraddagi mashhur \"Pavlov uyi\"ni Kamol Turg'unov himoya qildi. Kavkazda Samig' Abdullayev 3 mingga yaqin minani zararsizlantirdi. Kursk jangida va Dneprni kechib o'tishda ham minglab yurtdoshlarimiz qatnashdi.",
        "## Yevropada",
        "1944–1945-yillarda o'zbekistonliklar Polsha, Vengriya, Chexoslovakiya va boshqa mamlakatlarni ozod qildi. Asirlikdan qochganlar Italiya va Fransiyadagi Qarshilik harakatiga qo'shildi. Berlin olinishida Botir Boboyev Oderni birinchilardan bo'lib kechib o'tdi. Uchuvchi Abdusamat Taymetov taslim hujjatini Moskvaga olib borgan ekipajda edi.",
        "## Mukofot va qurbonlar",
        "200 mingdan ortiq kishi orden va medal oldi, 301 nafari Qahramon bo'ldi. 538 mingdan ziyod yurtdoshimiz halok bo'ldi, 158 mingdan ortig'i bedarak ketdi.",
        "## Xotira",
        "1999-yildan 9-may Xotira va qadrlash kuni sifatida nishonlanadi. Shu yili Toshkentda Xotira maydoni, 2020-yilda \"Shon-sharaf\" muzeyi joylashgan G'alaba bog'i ochildi. Uning markazidagi \"Matonat madhiyasi\" besh o'g'lidan ayrilgan Zulfiya Zokirova va barcha onalarga bag'ishlangan.",
    ],
    27: [
        "## Birinchi o'zbek generali",
        "Sobir Rahimov 1902-yilda Toshkentda kambag'al oilada tug'ilgan, yoshligida ota-onasidan ayrilib, yollanma ishlarda mehnat qilgan. 1922-yilda harbiy xizmatga kirgan va oddiy kursantdan sarkardagacha bo'lgan yo'lni bosib o'tgan. 1930-yillardagi qatag'on uni ham chetlab o'tmagan, biroq keyin oqlangan.",
        "## Jang yo'li",
        "Urushda u dastlab polkka qo'mondonlik qildi, so'ng Kavkaz uchun janglarda 395-o'qchi diviziyani boshqardi. 1943-yil 19-martda unga general-mayor unvoni berildi. Keyinroq u 37-gvardiyachi diviziyaga qo'mondon bo'lib, Belorussiya va Polshani ozod qilishda qatnashdi.",
        "## So'nggi jang",
        "1945-yil 25-martda Polshaning Gdansk shahri uchun jangda general og'ir yaralandi va ertasi kuni vafot etdi. G'alabagacha bir yarim oy qolgan edi.",
        "## Toshkent bilan vidolashuv",
        "1945-yil may oyi oxirida uning xoki solingan idish Toshkentga keltirildi va Oliy Sovet zaliga qo'yildi. Ikki kun ichida o'n minglab odam u bilan vidolashdi. Motam mitingida hukumat rahbari Abduraxmonov, Hasan ota Islomov va Usmon Yusupov so'zga chiqdi. Idish marmar tosh ichiga joylashtirildi, gazeta uning haykali o'rnatilishini xabar qildi.",
        "## Xotirasi",
        "1965-yilda unga vafotidan keyin Sovet Ittifoqi Qahramoni unvoni berildi. Bugun uning siymosi G'alaba bog'idagi \"Mangu jasorat\" monumentining markazida turadi.",
    ],
    28: [
        "## Adabiyot",
        "Urushning birinchi kunlaridan Oybekning \"Yovga o'lim!\" va Hamid Olimjonning \"Qo'lingga qurol ol!\" she'rlari xalqni kurashga chorladi. G'afur G'ulom \"Sen yetim emassan\" she'rida yetim bolalarga mehr ko'rsatgan xalqni ulug'ladi. Sulton Jo'ra kabi bir qancha shoir frontda halok bo'ldi. 1944-yilda Oybekning \"Navoiy\" romani bosildi, shu yili qatag'on qilingan shoir Usmon Nosir lagerda vafot etdi.",
        "## Ko'chib kelgan ijodkorlar",
        "Toshkentda Aleksey Tolstoy, Anna Axmatova, Korney Chukovskiy va Yakub Kolas yashab ijod qildi. O'zbek adiblari bilan birga to'plamlar chiqarildi.",
        "## San'at",
        "Muxtor Ashrafiy 1942-yilda \"Qahramonlik simfoniyasi\"ni yozib, mukofot pulini tank va samolyot qurishga topshirdi. 30 dan ortiq san'atkorlar brigadasi frontda 35 mingdan ko'p konsert berdi. Ular orasida Tamaraxonim, Halima Nosirova va Sora Eshonto'rayeva bor edi.",
        "## Fan",
        "O'zbekistonga 22 ta ilmiy institut va 16 ta oliy o'quv yurti ko'chib keldi. 1943-yil 4-noyabrda O'zbekiston Fanlar akademiyasi ochildi, matematik Toshmuhammad Qori-Niyoziy uning birinchi prezidenti bo'ldi.",
        "## Din",
        "Hukumat urush sharoitida dindorlarga bosimni vaqtincha yumshatdi. 1943-yil oktabrda Toshkentda O'rta Osiyo va Qozog'iston musulmonlari diniy boshqarmasi tuzildi, muftiy etib Eshon Boboxon saylandi. 1944-yilda birinchi guruh hajga bordi, lekin keyin cheklovlar yana qaytdi.",
    ],
}

TOPICS = [
    topic(25, "O'zbekiston Ikkinchi jahon urushi yillarida", TEXT[25], [
        tf("Shomahmudovlar oilasi 14 bolani asrab olgan.", "T", "Bolalar turli millatga mansub edi."),
        tf("O'zbekistonga 1,5 million kishi evakuatsiya qilingan.", "T", "200 mingdan ortig'i yetim bolalar."),
        tf("Urushda zavodlarda faqat erkaklar ishlagan.", "F", "Ayol, qariya va o'smirlar ham."),
        tf("O'zbekistonda qurol-aslaha ishlab chiqarilmagan.", "F", "300 ga yaqin korxona harbiy mahsulot chiqargan."),
        mcq("Germaniya SSSRga qachon hujum qildi?", ["1941-yil 22-iyun", "1939-yil 1-sentabr", "1940-yil 9-may", "1942-yil 27-mart"], "Urushning birinchi kuni."),
        mcq("O'zbekistonga nechta korxona ko'chirildi?", ["151", "22", "45", "600"], "Front hududlaridan."),
        mcq("Urush yillarida respublika rahbari kim edi?", ["Usmon Yusupov", "Akmal Ikromov", "Sharof Rashidov", "Fayzulla Xo'jayev"], "Kompartiya birinchi kotibi."),
        mcq("Urush davrida ekilgan yangi ekin qaysi?", ["Qand lavlagi", "Choy", "Kofe", "Banan"], "Bir necha qand zavodi qurilgan."),
    ], terms=[
        ("Evakuatsiya", "aholi va korxonalarni xavfli hududdan ko'chirish"),
        ("Gospital", "harbiy kasalxona"),
        ("Safarbarlik", "armiyaga chaqirish"),
    ], dates=[("1941-yil 22-iyun", "urush boshlandi")], people=[
        ("Shoahmad Shomahmudov", "14 bolani asrab olgan temirchi"),
        ("Usmon Yusupov", "respublika rahbari"),
        ("Yo'ldosh Oxunboboyev", "frontga borgan delegatsiya rahbari"),
    ]),

    topic(26, "O'zbekistonliklarning frontdagi jasorati va qahramonliklari", TEXT[26], [
        tf("Kamol Turg'unov \"Pavlov uyi\"ni himoya qilgan.", "T", "Stalingradda."),
        tf("Zebo G'aniyeva snayper bo'lgan.", "T", "Moskva va Leningrad tomon janglarida."),
        tf("O'zbekistonliklar faqat SSSR hududida jang qilgan.", "F", "Yevropa mamlakatlarini ham ozod qilgan."),
        tf("9-may 1999-yildan Xotira va qadrlash kuni.", "T", "O'zbekistonda shunday nishonlanadi."),
        mcq("O'zbeklardan birinchi Sovet Ittifoqi Qahramoni kim?", ["Qo'chqor Turdiyev", "Sobir Rahimov", "Botir Boboyev", "Kamol Turg'unov"], "1942-yil 27-mart."),
        mcq("Nechta o'zbekistonlik Qahramon unvonini olgan?", ["301", "70", "1000", "87"], "70 nafari Slava ordenining to'liq sohibi."),
        mcq("\"Matonat madhiyasi\" kimlarga bag'ishlangan?", ["Onalarga", "Shoirlarga", "Uchuvchilarga", "Olimlarga"], "Zulfiya Zokirova timsolida."),
        mcq("G'alaba bog'i qachon ochildi?", ["2020-yil", "1999-yil", "1965-yil", "2010-yil"], "G'alabaning 75 yilligida."),
    ], terms=[
        ("Snayper", "mohir mergan"),
        ("Qarshilik harakati", "bosib olingan Yevropadagi ozodlik kurashi"),
        ("Bedarak yo'qolgan", "taqdiri noma'lum qolgan"),
    ], dates=[
        ("1942-yil 27-mart", "birinchi o'zbek Qahramoni"),
        ("1945-yil 9-may", "G'alaba kuni"),
        ("1999-yil", "Xotira maydoni"),
    ], people=[
        ("Qo'chqor Turdiyev", "birinchi o'zbek Qahramoni"),
        ("Samig' Abdullayev", "minachi, Qahramon"),
        ("Zulfiya Zokirova", "besh o'g'li frontda halok bo'lgan ona"),
    ]),

    topic(27, "Gvardiyachi general-mayor Sobir Rahimovning dafn qilinishi", TEXT[27], [
        tf("Sobir Rahimov birinchi o'zbek generali.", "T", "1943-yilda general-mayor bo'lgan."),
        tf("U Stalingradda halok bo'lgan.", "F", "Gdansk uchun jangda yaralangan."),
        tf("Toshkentda u bilan o'n minglab odam vidolashgan.", "T", "1945-yil may oyida."),
        tf("Qahramon unvoni unga tirikligida berilgan.", "F", "1965-yilda, vafotidan keyin."),
        mcq("Sobir Rahimov qachon vafot etgan?", ["1945-yil mart", "1943-yil mart", "1941-yil oktabr", "1965-yil may"], "G'alabaga oz qolganda."),
        mcq("U Kavkazda qaysi diviziyani boshqargan?", ["395-o'qchi", "316-o'qchi", "47-o'qchi", "150-o'qchi"], "Keyin 37-gvardiyachi diviziyani."),
        mcq("Uning siymosi qaysi monument markazida?", ["\"Mangu jasorat\"", "\"Matonat madhiyasi\"", "\"Shahidlar xotirasi\"", "\"Motamsaro ona\""], "G'alaba bog'ida."),
        mcq("Gdansk qaysi mamlakatda?", ["Polshada", "Vengriyada", "Avstriyada", "Ruminiyada"], "O'sha paytda Dansig deb ham atalgan."),
    ], terms=[
        ("Gvardiya", "jangda ajralib turgan saralangan qo'shin"),
        ("Diviziya", "bir necha polkdan iborat qo'shin"),
    ], dates=[
        ("1943-yil 19-mart", "general-mayor unvoni"),
        ("1945-yil 26-mart", "Sobir Rahimov vafot etdi"),
        ("1965-yil", "Qahramon unvoni"),
    ], people=[("Sobir Rahimov", "birinchi o'zbek generali, 1902–1945")]),

    topic(28, "O'zbekiston fani va madaniyati g'alaba uchun xizmatda", TEXT[28], [
        tf("\"Sen yetim emassan\" she'ri muallifi — G'afur G'ulom.", "T", "Yetimlarga mehr haqida."),
        tf("Fanlar akademiyasi 1943-yilda tashkil etilgan.", "T", "4-noyabrda."),
        tf("Diniy boshqarma urushdan ancha oldin tuzilgan.", "F", "1943-yil oktabrda."),
        tf("Muxtor Ashrafiy mukofot pulini o'ziga olgan.", "F", "Tank va samolyot qurishga bergan."),
        mcq("Fanlar akademiyasining birinchi prezidenti kim?", ["Toshmuhammad Qori-Niyoziy", "Oybek", "Muxtor Ashrafiy", "Eshon Boboxon"], "Matematik olim."),
        mcq("\"Navoiy\" romanini kim yozgan?", ["Oybek", "G'afur G'ulom", "Abdulla Qahhor", "Mirtemir"], "1944-yilda bosilgan."),
        mcq("Birinchi muftiy kim bo'ldi?", ["Eshon Boboxon", "Munavvarqori", "Behbudiy", "Hasan Islomov"], "O'rta Osiyo va Qozog'iston diniy boshqarmasi."),
        mcq("Toshkentda urush yillari qaysi shoira yashagan?", ["Anna Axmatova", "Nodira", "Uvaysiy", "Anbar otin"], "Evakuatsiya qilingan."),
    ], terms=[
        ("Muftiy", "musulmonlarning oliy diniy rahbari"),
        ("Simfoniya", "orkestr uchun yirik musiqa asari"),
        ("Antologiya", "tanlangan asarlar to'plami"),
    ], dates=[
        ("1943-yil 20-oktabr", "musulmonlar qurultoyi"),
        ("1943-yil 4-noyabr", "Fanlar akademiyasi"),
    ], people=[
        ("G'afur G'ulom", "shoir"),
        ("Toshmuhammad Qori-Niyoziy", "akademik"),
        ("Eshon Boboxon", "muftiy"),
    ]),
]
