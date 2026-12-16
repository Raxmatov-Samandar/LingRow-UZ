"""8-sinf «O'zbekiston tarixi» (2023) — 1–3-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Qo'shinlar soni (400 ming, 200 ming va h.k.) manbalardagi raqamlar sifatida berildi — tarixchilar ularni bo'rttirilgan deb hisoblaydi.
Irg'iz jangi darslikda 1216-yil; boshqa manbalarda 1218–1219-yillar ham uchraydi, shuning uchun savolda yil so'ralmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bo'lim. XIII asrda Movarounnahr va Xorazm"

TEXT = {
    1: [
        "## Saltanat hududi",
        "XIII asr boshida Xorazmshoh-anushteginiylar davlati hududining kengligi, nufuzi, xo'jaligi va madaniyati bilan ajralib turgan. Sulton Alouddin Muhammad (1200–1220) ajdodlaridan qolgan saltanatni ulkan imperiyaga aylantirdi. 1212-yilda u Movarounnahrda qoraxoniylar hukmronligiga chek qo'ydi, Kirmon, Mikron va Balujistonni egalladi, keyin Samarqandni poytaxt deb e'lon qildi. 1216-yilda G'azna, G'ur va Bomiyon olinib, davlat Sind daryosigacha yetdi va Hindiston bilan chegaradosh bo'ldi. 1217-yilga kelib saltanat Kaspiy dengizidan Hindistongacha bo'lgan yerlarni — Fors Iroqi, Mozandaron, Ozarbayjon, Shirvon, Fors, Mang'ishloq, Seyiston va boshqa viloyatlarni o'z ichiga olgan.",
        "## Xalifa bilan nizo",
        "Kuchaygan Xorazmshoh Bag'dod xalifasi nomini xutbadan chiqarib tashlashni buyurdi. Bu kurash xalifani Xorazmshohning sharqdagi yangi raqibi — mo'g'ullarga yaqinlashtirdi: manbalarga ko'ra, xalifa Chingizxon saroyiga maxfiy elchi yuborgan. Davlat ichida ham birlik yo'q edi: sultonning onasi Turkon Xotun katta ta'sirga ega bo'lib, qang'li urug'idan bo'lgan kelinining o'g'li Qutbiddin O'zloqshohni taxt vorisi qilib tayinlatgan edi.",
        "## Xorazmshoh qo'shini",
        "Saltanat asosan qang'li-qipchoq va turkmanlardan iborat muntazam qo'shinga ega bo'lib, qo'shinning katta qismini \"Lashkari berun\" deb atalgan nomuntazam armiya tashkil qilgan. Qo'shinda otliqlar ko'p bo'lgan; ular og'ir va yengil qurollangan hamda tuya mingan qismlarga bo'lingan, kamon, nayza, qilich va gurzi bilan jang qilgan. Mamluklardan iborat 10 ming kishilik tansoqchilar (xaros) qismi ham bo'lgan, urush paytida xalq lashkarlari tuzilgan. Jang tartibi avangard, o'ng qanot (maymana), so'l qanot (maysara) va markaz (qalb)dan iborat bo'lib, orqada qo'riqlovchi qism, dushmanni tor-mor etishni yakunlovchi zaxira (xofiya) turgan. Manbalar qo'shin sonini 400 mingga yetkazadi. Qal'alarni olishda manjaniq (tosh otuvchi), qamal mashinalari, \"toshbaqalar\", ko'chma minoralar va narvonlar ishlatilgan. Chegaralarda burjli devorli shahar-qal'alar qurilgan edi.",
    ],
    2: [
        "## Elchilik aloqalari",
        "Markaziy Osiyoda katta zafarlarga erishgan Sulton Muhammad Xitoyni ham egallashni o'ylagan, ammo sharqda Chingizxon boshchiligida kuchaygan mo'g'ullar haqida xabarlar kela boshladi. 1216-yilda u Sayyid Bahouddin Roziy boshchiligida Xitoyga elchilar yubordi; ularning maqsadi mo'g'ullar qo'shini, soni va quroli haqida ma'lumot to'plash edi. Chingizxon elchilarni izzat bilan kutib, o'zini \"kunchiqar\", Xorazmshohni esa \"kunbotar tomon podshosi\" deb atadi va do'stlik hamda savdo aloqalarini taklif qildi. Javob tariqasida u musulmon savdogarlari orqali qimmatbaho sovg'alar va maktub yubordi. Maktubda Xorazmshohni \"o'g'lim kabi e'zozlayman\" degan ibora bo'lib, bu sultonga haqoratdek tuyulgan.",
        "Elchilardan biri Mahmud Yalavochni (\"yalavoch\" — turkiylarda elchi, xabarchi) Xorazmshoh o'ziga xizmatga og'dirmoqchi bo'ldi. Hayotidan xavotirlangan Yalavoch sultonga yoqadigan gaplarni aytdi — mo'g'ullar kuchi siznikiga teng emas, dedi; ammo qaytgach, Xorazmshohlar davlatining kuchli va zaif tomonlari haqida bor haqiqatni Chingizxonga yetkazdi.",
        "## O'tror voqeasi",
        "Ko'proq ma'lumot to'plash uchun Chingizxon 100 mo'g'ul va 450 musulmon savdogaridan iborat katta karvon jo'natdi. 1218-yilda karvon chegaradagi O'tror shahriga kirib keldi. O'tror hokimi Inolchiq (G'oyirxon) ularni savdogar niqobidagi josuslar deb bilib, sultonga xabar berdi va karvon ahlini qirib, mollarini oldi; bitta odam qochib, Chingizxonga voqeani yetkazdi. Chingizxon Ibn Kafroj Bug'ro boshchiligida elchilar yuborib, Inolchiqni topshirishni talab qildi. Xorazmshoh buni haqorat deb bildi: elchi o'ldirildi, ikki mulozimining soqol-mo'ylovi qirib tashlandi. Bu voqea urushga bahona bo'ldi.",
        "## Mo'g'ul davlati va qo'shini",
        "1206-yilda Onon daryosi bo'yidagi qurultoyda Temuchin Chingizxon — ulug' xon deb e'lon qilingan, davlat \"Yeke mong'ol ulus\" deb atalgan. U intizomli qo'shin va 10 ming kishilik kezik (keshik) — xos soqchilar qismini tuzdi. 1218–1219-yillarda Gobi sahrosidan Tangritog'ning g'arbiy etaklarigacha bo'lgan yerlar birlashtirilib, mo'g'ullar Xorazmshoh chegarasiga yetib keldi. Jangda oldinda og'ir qurollangan otliqlar, orqada kamonchi suvoriylar turgan; ba'zi o'qlarga hushtak o'rnatilib, dushmanni vahimaga solgan. Asosiy hiyla — soxta chekinish bo'lib, ta'qibga tushgan dushman asosiy kuchlardan uzib qo'yilgan.",
        "## Ilk to'qnashuv",
        "Merkitlarni tor-mor etib qaytayotgan Jo'chixon qo'shini Xorazmshoh qo'shiniga duch keldi. Jo'chi jang qilish buyurilmaganini aytsa-da, sulton jang boshladi. Irg'iz daryosi bo'yidagi jangda Xorazmshohning 60 ming kishilik qo'shini mo'g'ullarning 20 ming kishilik qo'shini bilan to'qnashdi. Sulton dushman siquviga dosh berolmay qolganda, pistirmada turgan Jaloliddinning xos lashkari uni qutqardi. Kun bo'yi g'olib aniqlanmadi, kechasi mo'g'ullar gulxan yoqib qo'yib, jimgina chekinib ketdi.",
    ],
    3: [
        "## Mudofaa rejasi",
        "Chingizxon yurishga puxta tayyorlangan, savdogarlar orqali dushmanning ichki ahvolini yaxshi bilgan. Xorazmshoh saroyidagi harbiy kengashda esa birlik bo'lmadi. Jaloliddin va Xo'jand hokimi Temur Malik kuchlarni bir joyga to'plab, dushmanga zarba berishni taklif qildi. Ammo Sulton Muhammad bir joyga to'plangan qo'shin o'zini taxtdan ag'darishidan qo'rqib, kuchlarni shaharlarga bo'lib yubordi va mudofaa taktikasini tanladi; Samarqand va Buxoroni ayniqsa mustahkamlashni buyurdi.",
        "## Yurishning boshlanishi va O'tror",
        "1219-yilda Chingizxon o'g'illari bilan katta qo'shin tortib, sentyabrda chegaradan o'tdi; unga uyg'ur iduquti, qarluqlar xoni Arslonxon va Olmaliq hukmdori ham qo'shildi. O'tror yonida qo'shin to'rtga bo'lindi: Chig'atoy va O'qtoy O'trorni qamal qildi, Jo'chi Sirdaryo bo'yidagi Jand, Yangikent, Sig'noq shaharlariga, Aloq no'yon Xo'jand va Banokatga yuborildi, asosiy kuch Chingizxonning o'zi bilan Buxoro va Samarqand tomon yurdi. O'trorni G'oyirxon boshchiligidagi qo'shin besh oy himoya qildi, so'ng arkda yana bir oy jang qildi. Aybini his qilgan G'oyirxon oxirgi nafasigacha kurashdi: qurol tugagach, tomdagi sopollarni otib jang qildi. U tiriklayin qo'lga olinib, Chingizxon huzurida qatl etildi.",
        "## Buxoro va Samarqand",
        "1220-yil fevralida mo'g'ullar Buxoroga yetib keldi. Himoyachilarning bir qismi chekingach, qozi Badriddin boshchiligidagi oqsoqollar shaharni saqlab qolish uchun Chingizxon huzuriga bordi, ammo ko'p shaharliklar tunda hujumlarni davom ettirdi. Arkni qamal qilish 12 kun davom etdi; shahar talanib, yoqib yuborildi, kitoblar gulxanga tashlandi. Buxoroliklar Somoniylar maqbarasini qum bilan ko'mib, saqlab qolgani aytiladi. Mart oyida mo'g'ullar Samarqandga yurdi. Shahar katta qo'shin, jangovar fillar va bir necha yilga yetadigan zaxiraga ega edi. Uch kunlik jangdan keyin Chingizxon hiyla ishlatdi: soxta chekinish bilan shahar qo'shinining katta qismini pistirmaga tortib qirdi, so'ng Jo'yi arziz suv inshootini buzib, shaharni suvsiz qoldirdi. Omonlik va'da qilingan qang'li qo'shini taslim bo'lgach qirib tashlandi, 30 ming hunarmand asir qilib olib ketildi.",
        "## Temur Malik jasorati",
        "1220-yil bahorida Banokat uch kunlik qarshilikdan so'ng taslim bo'ldi, keyin mo'g'ullar Xo'jandga yurdi. Hokim Temur Malikning qal'asi Sirdaryo ikkiga ajralgan joyda, tik jarliklar orasida bo'lib, unga manjaniq toshi yetmasdi. Mo'g'ullar majburan to'plangan 50 mingga yaqin odamga tog'dan tosh tashitib, daryoni to'smoqchi bo'ldi. Temur Malik 12 ta qayiq yasatib, ularni o't olmasligi uchun namat va sirkali loy bilan qoplatdi; qayiqlardan mo'g'ullarga tinimsiz o'q yog'dirildi. Kuchlar tugagach, u daryo bo'ylab suzib, Jandgacha jang qilib bordi, keyin Jaloliddinga qo'shildi. Sulton halok bo'lgach, darvesh kiyimida Shomga ketdi, ko'p yillardan keyin vatanga qaytganda mo'g'ullar uni tanib, qatl etgan.",
        "## Sultonning so'nggi farmoni va Urganch",
        "Mo'g'ullar ta'qibidan qochgan Sulton Muhammad Kaspiy dengizidagi Ashura oroliga borib qoldi. U onasining tazyiqi bilan tayinlangan O'zloqshohning vorisligini bekor qilib, Jaloliddinni valiahd deb e'lon qildi va 1220-yil dekabrida vafot etdi. 1221-yil boshida Jaloliddin Urganchga keldi, lekin unga qarshi suiqasd va qipchoq sarkardalarining xiyonati sababli Temur Malik bilan Xurosonga ketdi. Urganch mudofaasi Turkon Xotunning qarindoshi Xumortegin qo'lida qoldi. Chingizxonning o'g'illari Jo'chi, Chig'atoy va O'qtoy Urganchni yetti oy qamal qildi. 76 yoshli shayx Najmiddin Kubro shaharni tark etish taklifini rad etib, \"Yo Vatan, yo sharofatli o'lim!\" deya jangga kirdi va halok bo'ldi. Har bir mahalla jang maydoniga aylandi. Oxiri tajribasiz Xumortegin taslim bo'ldi; 100 ming hunarmand asir olindi, mo'g'ullar Amudaryo to'g'onini buzib, shaharni suvga bostirdi.",
    ],
}

TOPICS = [
    topic(1, "XIII asr boshlarida Xorazm davlatida siyosiy vaziyat", TEXT[1], [
        tf("Muhammad Xorazmshoh 1212-yilda Movarounnahrda qoraxoniylar hukmronligiga chek qo'ydi.", "T", "Keyin Samarqandni poytaxt qildi."),
        tf("Xorazmshoh Bag'dod xalifasi bilan ittifoqda mo'g'ullarga qarshi kurashgan.", "F", "U xalifa bilan nizolashgan, xalifa esa mo'g'ullarga yaqinlashgan."),
        tf("Xorazmshoh qo'shinida mamluklardan iborat tansoqchilar qismi bo'lgan.", "T", "10 ming kishilik xaros qismi."),
        tf("Xorazmshoh qo'shinida jangovar fillar bo'lmagan.", "N", "Bu mavzuda bu haqda ma'lumot yo'q (keyingi mavzuda Samarqanddagi fillar tilga olinadi)."),
        mcq("Turkon Xotun kimni taxt vorisi qilib tayinlatgan edi?", ["Qutbiddin O'zloqshoh", "Jaloliddin", "Oqshoh", "G'iyosiddin"], "Qang'li urug'idan bo'lgan kelinining o'g'lini."),
        mcq("Xorazmshoh qo'shinining nomuntazam qismi qanday atalgan?", ["Lashkari berun", "Keshik", "Xofiya", "Maymana"], "\"Lashkari berun\"."),
        mcq("Qo'shinning o'ng qanoti qanday atalgan?", ["Maymana", "Maysara", "Qalb", "Xofiya"], "Maymana — o'ng, maysara — so'l, qalb — markaz."),
        mcq("Tosh otuvchi qamal quroli qanday atalgan?", ["Manjaniq", "Dabbobat", "Mataris", "Salolim"], "Manjaniq — katapulta."),
    ], terms=[
        ("Lashkari berun", "Xorazmshohning nomuntazam qo'shini"),
        ("Xaros", "mamluklardan iborat tansoqchilar qismi"),
        ("Maymana / maysara", "qo'shinning o'ng va so'l qanotlari"),
        ("Qalb", "qo'shin markazi"),
        ("Manjaniq", "tosh otuvchi qamal quroli"),
    ], dates=[
        ("1200–1220-yillar", "Alouddin Muhammad hukmronligi"),
        ("1212-yil", "qoraxoniylar hukmronligi tugatildi"),
        ("1216-yil", "G'azna, G'ur, Bomiyon egallandi"),
    ], people=[
        ("Alouddin Muhammad Xorazmshoh", "saltanatni imperiyaga aylantirgan sulton"),
        ("Turkon Xotun", "sultonning nufuzli onasi"),
    ]),

    topic(2, "Xorazm va Mo'g'ul davlati o'rtasidagi munosabatlar", TEXT[2], [
        tf("Bahouddin Roziy elchiligidan maqsad mo'g'ullar haqida ma'lumot to'plash edi.", "T", "Qo'shin soni, sifati va quroli haqida."),
        tf("O'tror hokimi karvonni sulton farmonini kutib, keyin qirdi.", "F", "Darslikka ko'ra, Inolchiq farmonni kutmay karvonni qirgan."),
        tf("Chingizxonning elchisi Ibn Kafroj Bug'ro o'ldirilgan.", "T", "Mulozimlarining soqoli qirib tashlangan."),
        tf("Mahmud Yalavoch keyinchalik Xorazmshoh xizmatida qolgan.", "F", "U qaytib, Chingizxonga bor haqiqatni yetkazgan."),
        mcq("O'tror voqeasi qaysi yili bo'lgan?", ["1218-yil", "1206-yil", "1220-yil", "1212-yil"], "1218-yilda."),
        mcq("O'tror hokimi kim edi?", ["Inolchiq (G'oyirxon)", "Temur Malik", "Xumortegin", "Malik Ingu"], "Inolchiq — sultonning tog'asi."),
        mcq("Chingizxon yuborgan karvonda nechta musulmon savdogari bo'lgan?", ["450", "100", "1000", "50"], "100 mo'g'ul va 450 musulmon savdogari."),
        mcq("Mo'g'ullarning asosiy jang hiylasi qaysi?", ["Soxta chekinish", "Tungi dengiz hujumi", "Fillar bilan hujum", "Qal'ani suvga bostirish"], "Soxta chekinish."),
    ], terms=[
        ("Yalavoch", "turkiylarda elchi, xabarchi"),
        ("Keshik (kezik)", "Chingizxonning xos soqchilari"),
        ("Yeke mong'ol ulus", "Chingizxon tuzgan davlat nomi"),
    ], dates=[
        ("1206-yil", "Temuchin Chingizxon deb e'lon qilindi"),
        ("1216-yil", "Bahouddin Roziy elchiligi"),
        ("1218-yil", "O'tror voqeasi"),
    ], people=[
        ("Bahouddin Roziy", "Xorazmshoh elchisi"),
        ("Mahmud Yalavoch", "Chingizxon elchisi"),
        ("Inolchiq (G'oyirxon)", "O'tror hokimi"),
        ("Jo'chixon", "Chingizxonning o'g'li"),
    ]),

    topic(3, "Muhammad Xorazmshohning mudofaa tadbirlari va uning oqibati", TEXT[3], [
        tf("Jaloliddin va Temur Malik kuchlarni bir joyga to'plashni taklif qilgan.", "T", "Sulton bu taklifni rad etgan."),
        tf("O'tror bir hafta ichida taslim bo'lgan.", "F", "U besh oy, ark esa yana bir oy himoya qilingan."),
        tf("Najmiddin Kubro Urganchni tark etish taklifini rad etgan.", "T", "\"Yo Vatan, yo sharofatli o'lim!\""),
        tf("Temur Malik umrining oxirigacha Shomda yashagan.", "F", "U vatanga qaytgan va mo'g'ullar uni qatl etgan."),
        mcq("Samarqandni mo'g'ullar qaysi inshootni buzib suvsiz qoldirgan?", ["Jo'yi arziz", "Ko'ksaroy", "Amudaryo to'g'oni", "Registon"], "Jo'yi arziz — Qo'rg'oshin novasi."),
        mcq("Muhammad Xorazmshoh qayerda vafot etgan?", ["Ashura orolida", "Urganchda", "Samarqandda", "Balxda"], "Kaspiy dengizidagi orolda, 1220-yil dekabrida."),
        mcq("Urganch qamali qancha davom etgan?", ["Yetti oy", "Uch kun", "Besh oy", "Bir yil"], "Yetti oy."),
        mcq("Urganch mudofaasi kimning qo'lida qolgan?", ["Xumortegin", "Jaloliddin", "Temur Malik", "Qutlug'xon"], "Turkon Xotunning qarindoshi Xumortegin."),
    ], terms=[
        ("Mudofaa taktikasi", "kuchlarni qal'alarga bo'lib himoyalanish"),
        ("Valiahd", "taxt vorisi"),
        ("Jo'yi arziz", "Samarqandning bosh suv inshooti"),
    ], dates=[
        ("1219-yil", "Chingizxon yurishi boshlandi"),
        ("1220-yil fevral", "Buxoro egallandi"),
        ("1220-yil mart", "Samarqand qamali"),
        ("1220-yil dekabr", "Muhammad Xorazmshoh vafoti"),
        ("1221-yil", "Urganch qamali"),
    ], people=[
        ("Temur Malik", "Xo'jand hokimi, qahramon sarkarda"),
        ("Najmiddin Kubro", "Urganch himoyasida halok bo'lgan shayx"),
        ("Xumortegin", "Urganchni taslim qilgan sarkarda"),
        ("Badriddin", "Buxoro qozisi"),
    ]),
]
