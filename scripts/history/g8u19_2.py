"""8-sinf «O'zbekiston tarixi» (2019) — 5–8-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: Ashtarxon xonligi odatda XV asrning 60-yillarida tashkil topgan deb hisoblanadi (darslikda
"30-yillari") — "XV asrda" deb umumlashtirildi; 1688-yilgi Xivaning Buxoroga tobeligi qisqa muddatli bo'lgani
uchun ehtiyotkor bayon qilindi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Buxoro xonligi va Buxoro amirligi"

TEXT = {
    5: [
        "## Shayboniylar hokimiyatining tiklanishi",
        "Shayboniyxon halok bo'lgach, taxtga amakisi Ko'chkunchixon o'tirdi. 1511-yilda Bobur safaviylar yordamida Samarqandni uchinchi marta egalladi va shayboniylar vaqtincha hokimiyatdan ayrildi. Ammo 1512-yil 28-apreldagi jangda shayboniylar Bobur va uning ittifoqchilari qo'shinini tor-mor etib, Samarqandni qaytarib oldi. Ko'chkunchixon 1530-yilgacha, undan keyin o'g'li Abu Said (1530–1533) hukmronlik qildi.",
        "## Ubaydullaxon va Buxoro xonligi",
        "1533-yilda taxtga Shayboniyxonning ukasi Mahmud Sultonning o'g'li Ubaydullaxon (1533–1540) chiqdi va poytaxtni Samarqanddan Buxoroga ko'chirdi. U Buxoroni ota meros mulki deb bilgan, chunki Shayboniyxon uni Mahmud Sultonga bergan edi. Shu sababli davlat \"Buxoro xonligi\" deb atala boshladi. Ubaydullaxon Shoh Ismoil qo'shinlari hujumlarini qaytarib, Movarounnahrni safaviylar tazyiqidan saqlab qoldi, Hirotni egallagan Eron qo'shinini bir necha bor yengdi va ichki tarqoqlikka chek qo'ydi. Uning ma'naviy ustozi va do'sti \"Mir Arab\" nomi bilan mashhur Abdulla Yamaniy edi; xon g'alabani unga bag'ishlab, Buxoroda Mir Arab madrasasini qurdirdi — u hozir ham ilm maskani.",
        "## Taxt uchun kurashning kuchayishi",
        "Ubaydullaxondan keyin yana qo'shhokimiyatchilik boshlandi: Buxoroda uning o'g'li Abdulazizxon, Samarqandda Ko'chkunchixonning o'g'li Abdulatifxon hukmronlik qildi. Balx va Badaxshonda Pirmuhammadxon, Toshkent va Turkistonda Navro'z Ahmadxon, Karmana va Miyonqolda Iskandarxon amalda mustaqil bo'lib oldi. Navro'z Ahmadxon 1540-yilda Buxoroni egalladi, 1548-yilda Samarqand taxtiga o'tirib, o'z nomidan tanga zarb ettirdi. Iskandarxon va uning o'g'li Abdulla unga bo'ysunmay, Balxdagi amakisi yordamida kurashni davom ettirdi. Navro'z Ahmadxon 1556-yilda vafot etdi.",
    ],
    6: [
        "## Abdullaxon II ning hokimiyatga kelishi",
        "Navro'z Ahmadxon vafotidan so'ng tarqoqlik xavfi kuchaydi va kurash maydoniga Miyonqol hokimi Iskandar Sultonning o'g'li Abdullaxon II (1534–1598) chiqdi; u Jonibek Sultonning nabirasi edi. Unga Buxoro yaqinidagi Jo'ybor qishlog'ida yashagan nufuzli shayx Muhammad Islom katta madad berdi. Jo'ybor shayxlari o'z nasabini ota tomondan payg'ambar avlodiga, ona tomondan Chingizxonga bog'lagan; Muhammad Islom va uning o'g'li Abubakr Sa'd Buxoroda shayxulislom bo'lgan.",
        "## Davlatning markazlashtirilishi",
        "1556-yilda Abdullaxon Karmana va Shahrisabzda hokimiyatini tikladi, keyin Buxoro taxtini egallab, unga poytaxt maqomini qaytardi. Samarqand, Toshkent, Sayram, Turkiston va Farg'ona qilich kuchi bilan bo'ysundirildi. Raqiblar ta'na qilmasligi uchun u taxtga dastlab amakisi Pirmuhammadni, keyin otasi Iskandarxonni o'tqazdi va 1583-yilda otasi vafot etgach, rasman xon deb e'lon qilindi. Balx, Maymana, Badaxshondagi isyonlar bostirildi, safaviylarga qarshi kurashda Xurosonning sharqiy qismi egallandi. Natijada Movarounnahr, Xorazm va Sharqiy Xuroson bir hukmdor qo'lida birlashdi; Rossiyada bu davlat \"Buyuk Buxoro\" deb atalgan. Darslik bu natijani Amir Temurdan keyingi eng katta birlashish deb baholaydi.",
        "## Shayboniylar sulolasining tugashi",
        "Abdullaxon II markazga bo'ysunmagan shayboniy sultonlarga qarshi shafqatsiz kurashdi, ammo ichki nizolarni to'liq tugata olmadi — hatto valiahd o'g'li, Balx hokimi Abdulmo'min bilan ham kelisha olmadi. 1598-yilda Abdullaxon vafot etdi, taxtga chiqqan Abdulmo'min o'sha yili fitnachilar tomonidan o'ldirildi. Bu vaziyatdan foydalangan Eron shohi Abbos Nishopur, Mashhad, Hirotni egalladi, Xorazm esa mustaqilligini tikladi. 1601-yilda Pirmuhammad II Samarqand hokimi Boqi Muhammad bilan jangda halok bo'ldi va bir asr hukmronlik qilgan shayboniylar sulolasi barham topdi.",
    ],
    7: [
        "## Ashtarxoniylar kimlar edi",
        "Oltin O'rda parchalanganda XV asrda Volga bo'yida poytaxti Ashtarxon (hozirgi Astraxan) bo'lgan Ashtarxon xonligi tashkil topdi. 1556-yilda Rossiya bu xonlikni bosib olgach, xon xonadoni boshpana izlab tarqaldi. Shulardan biri — shayboniylarning qarindoshi Yormuhammadxon oilasi Buxoroga keldi. Iskandarxon ularni hurmat bilan kutib oldi va qizi Zuhrabegimni Yormuhammadning o'g'li Jonibek Sultonga turmushga berdi. Ulardan Din Muhammad, Boqi Muhammad va Vali Muhammad tug'ildi.",
        "## Hokimiyatning ashtarxoniylarga o'tishi",
        "Shayboniylardan taxt vorisi qolmagach, nufuzli kishilar taxtni Jonibek Sultonga taklif qildi, u esa o'g'li Din Muhammad foydasiga voz kechdi. Din Muhammad Shoh Abbos qo'shini bilan jangda halok bo'lgach, 1601-yilda Samarqand hokimi Boqi Muhammad Buxoro taxtiga o'tqazildi va ashtarxoniylar (joniylar) sulolasi hukmronligi boshlandi. Boqi Muhammad (1601–1605) 1602-yilda Balxni bo'ysundirdi, 1603-yilda safaviylar hujumini qaytardi. Undan keyin taxtga chiqqan Vali Muhammad amirlar isyoni tufayli qochishga majbur bo'ldi.",
        "## Imomqulixon va undan keyingilar",
        "Amirlar taxtga Imomqulixonni (1611–1642) o'tqazdi. U qozoqlar va jung'orlarga qarshi muvaffaqiyatli kurashib, 1613-yilda Toshkentni qozoqlardan ozod etdi; uning davrida markaziy hokimiyat nisbatan mustahkamlandi. Ukasi Nodir Muhammad (1642–1645) viloyatlarni o'g'il va qarindoshlariga bo'lib berganidan tarqoqlik kuchaydi. 1645-yilda amirlar uning o'g'li Abdulazizni xon qilib ko'tardi. Nodir Muhammad taxtni qaytarish uchun Hindistondagi Boburiylar podshohi Shoh Jahondan yordam so'radi, ammo Shoh Jahon Balxni o'zi egallamoqchi bo'ldi. Ichki kurashlardan Xiva xonlari foydalandi: 1655-yilda Abulg'oziyxon Buxoro atrofini talon-taroj qildi. Subhonqulixon (1681–1702) davrida Xiva xoni Anushaxon bir muddat Samarqandni egalladi; Subhonqulixon Badaxshon hokimi Mahmudbiy otaliq yordamida uni quvib chiqardi va Anushaxonga qarshi fitna uyushtirib, Xivani vaqtincha o'z ta'siriga oldi.",
    ],
    8: [
        "## Ubaydullaxon II ning islohotlari",
        "1702-yilda taxtga chiqqan Ubaydullaxon II (1702–1711) tarqoqlikni tugatishga intilib, isyonkor qabilalar, mahalliy hokimlar va ko'chmanchilarga qarshi urushlar olib bordi. Balx hokimi Mahmudbiy otaliq 1706-yilda o'zini xon deb e'lon qildi va xon uning mustaqilligini tan olishga majbur bo'ldi. Urushlar uchun pul kerak bo'lgani sababli Ubaydullaxon soliqlarni to'rt barobar oshirdi. 1708-yilda pul islohoti o'tkazildi: tarkibida 35% kumush bo'lgan bitta eski tangadan to'rtta yangi tanga zarb etilib, ular eskisiga teng qiymatda deb e'lon qilindi. Pulning qadri amalda to'rt barobar tushdi, savdogar va hunarmandlar mol sotmay qo'ydi, savdo susaydi. Xalq qo'zg'oloni shafqatsizlarcha bostirildi.",
        "## Fitna va Ubaydullaxonning o'limi",
        "Xon markaziy hokimiyatni kuchaytirish uchun yirik yer egalari va Jo'ybor shayxlarini soliqdan ozod bo'lish imtiyozidan mahrum qildi, tanhodorlarning daromadlarini qisqartirdi. Natijada ular uning ashaddiy dushmaniga aylandi. 1709-yilda Farg'ona vodiysi xonlikdan ajralib chiqdi. 1711-yilda fitnachilar Ubaydullaxonni o'ldirdi va taxtga uning ukasi Abulfayzxon o'tqazildi. Ubaydullaxon II mahalliy hokimlar o'zboshimchaligiga chek qo'yishga uringan so'nggi ashtarxoniy hukmdor sifatida tarixda qoldi.",
        "## Parokandalikning chuqurlashuvi",
        "Abulfayzxon amirlar qo'lida qo'g'irchoqqa aylandi, uning farmonlari saroydan nariga o'tmasdi. Muntazam qo'shin yo'qligi va iqtisodiy nochorlik bunga sabab bo'ldi. Mang'it qabilasidan Muhammad Hakimbiy otaliq katta nufuzga erishdi. Bunga norozi kenagas qabilasidan Shahrisabz hokimi Ibrohimbiy 1723-yilda Samarqandni egallab, kuyovi Rajab Sultonni taxtga o'tqazdi va Buxoroga yurdi. U ko'chmanchi qozoqlarni yordamga chaqirdi, ammo ular mamlakatni talon-taroj qila boshladi. Samarqand, Qarshi, Balx, Farg'ona va Badaxshon amalda mustaqil bo'lib oldi.",
    ],
}

TOPICS = [
    topic(5, "Buxoro xonligining tashkil topishi", TEXT[5], [
        tf("Ubaydullaxon 1533-yilda poytaxtni Buxoroga ko'chirgan.", "T", "Shu sababli davlat Buxoro xonligi deb atalgan."),
        tf("Mir Arab madrasasi Ubaydullaxon davrida qurilgan.", "T", "Xon uni ustozi Mir Arabga bag'ishlagan."),
        tf("1512-yilda Bobur shayboniylarni Movarounnahrdan butunlay haydab chiqargan.", "F", "1512-yilda shayboniylar Boburni yengib, Samarqandni qaytarib olgan."),
        tf("Navro'z Ahmadxon Xiva xoni bo'lgan.", "F", "U Toshkent va Turkiston hukmdori edi."),
        mcq("Shayboniyxondan keyin taxtga kim o'tirgan?", ["Ko'chkunchixon", "Ubaydullaxon", "Abu Said", "Abdullaxon II"], "Uning amakisi."),
        mcq("Ubaydullaxon kimning o'g'li edi?", ["Mahmud Sultonning", "Ko'chkunchixonning", "Suyunchxo'janing", "Jonibek Sultonning"], "Shayboniyxonning ukasi Mahmud Sultonning."),
        mcq("Ubaydullaxon asosan kimga qarshi kurashgan?", ["Safaviylarga", "Usmoniylarga", "Rossiyaga", "Boburiylarga"], "Shoh Ismoil qo'shinlariga."),
        mcq("Navro'z Ahmadxon qaysi yili vafot etgan?", ["1556", "1540", "1548", "1583"], "1556-yilda."),
    ], terms=[
        ("Xonlik", "xon boshqaradigan davlat"),
        ("Qo'shhokimiyatchilik", "bir vaqtda ikki hukmdor boshqaruvi"),
        ("Xutba", "juma namozida hukmdor nomi tilga olinadigan nutq"),
    ], dates=[
        ("1512-yil", "shayboniylar Samarqandni qaytarib oldi"),
        ("1533-yil", "poytaxt Buxoroga ko'chirildi"),
        ("1540-yil", "Navro'z Ahmadxon Buxoroni egalladi"),
    ], people=[
        ("Ubaydullaxon", "Buxoro xonligi asoschisi"),
        ("Mir Arab", "din peshvosi, Ubaydullaxonning ustozi"),
        ("Navro'z Ahmadxon", "Toshkent hukmdori"),
    ]),

    topic(6, "Abdullaxon II davrida Buxoro xonligining yuksalishi", TEXT[6], [
        tf("Abdullaxon II 1583-yilda rasman xon deb e'lon qilingan.", "T", "Otasi Iskandarxon vafotidan keyin."),
        tf("Abdullaxon II ga Jo'ybor shayxi Muhammad Islom madad bergan.", "T", "Jo'ybor shayxlari katta nufuzga ega edi."),
        tf("Abdullaxon II o'g'li Abdulmo'min bilan juda ahil bo'lgan.", "F", "U o'g'li bilan ham kelisha olmagan."),
        tf("Shayboniylar sulolasi 1650-yilda barham topgan.", "F", "1601-yilda barham topgan."),
        mcq("Rossiyada Abdullaxon II davlati qanday atalgan?", ["Buyuk Buxoro", "Turon", "Kichik Buxoro", "Turkiston"], "\"Velikaya Buxariya\"."),
        mcq("Abdullaxon II qaysi yili vafot etgan?", ["1598", "1583", "1601", "1556"], "1598-yilda."),
        mcq("Abdullaxon II vafotidan keyin Xurosonning bir qismini kim egallagan?", ["Shoh Abbos", "Shoh Ismoil", "Nodirshoh", "Shoh Jahon"], "Eron shohi Abbos."),
        mcq("Abdullaxon II amalda qaysi yili hokimiyatni egallagan?", ["1556", "1533", "1583", "1601"], "Rasman 1583-yilda."),
    ], terms=[
        ("Jo'ybor shayxlari", "Buxorodagi nufuzli diniy xonadon"),
        ("Valiahd", "taxt vorisi"),
        ("Markazlashgan davlat", "hokimiyat bir markazda to'plangan davlat"),
    ], dates=[
        ("1556-yil", "Abdullaxon II amalda hokimiyatga keldi"),
        ("1583-yil", "rasman xon"),
        ("1598-yil", "Abdullaxon II vafot etdi"),
        ("1601-yil", "shayboniylar sulolasi tugadi"),
    ], people=[
        ("Abdullaxon II", "Buxoro xoni"),
        ("Muhammad Islom", "Jo'ybor shayxi"),
        ("Abdulmo'min", "Abdullaxon II ning o'g'li"),
    ]),

    topic(7, "Buxoro xonligida ashtarxoniylar sulolasi hukmronligining o'rnatilishi", TEXT[7], [
        tf("Ashtarxon xonligini 1556-yilda Rossiya bosib olgan.", "T", "Shundan keyin xon oilasi Buxoroga kelgan."),
        tf("Imomqulixon 1613-yilda Toshkentni qozoqlardan ozod etgan.", "T", "U jung'orlarga qarshi ham kurashgan."),
        tf("Ashtarxoniylar sulolasining birinchi xoni Imomqulixon bo'lgan.", "F", "Birinchisi Boqi Muhammad (1601) edi."),
        tf("Shoh Jahon Nodir Muhammadga beg'araz yordam bergan.", "F", "U Balxni o'zi egallamoqchi bo'lgan."),
        mcq("Ashtarxoniylar hukmronligi qaysi yili boshlangan?", ["1601", "1556", "1611", "1645"], "Boqi Muhammad taxtga chiqqan yili."),
        mcq("Iskandarxon qizini kimga turmushga bergan?", ["Jonibek Sultonga", "Boqi Muhammadga", "Abdullaxonga", "Yormuhammadxonga"], "Yormuhammadning o'g'li Jonibek Sultonga."),
        mcq("1655-yilda Buxoro atrofini talagan Xiva xoni kim?", ["Abulg'oziyxon", "Anushaxon", "Elbarsxon", "Muhammad Rahimxon"], "Abulg'oziy Bahodirxon."),
        mcq("Imomqulixon qaysi yillarda hukmronlik qilgan?", ["1611–1642", "1601–1605", "1642–1645", "1681–1702"], "1611–1642."),
    ], terms=[
        ("Ashtarxoniylar (joniylar)", "Buxorodagi ikkinchi o'zbek sulolasi"),
        ("Otaliq", "shahzoda tarbiyachisi, yuqori mansab"),
    ], dates=[
        ("1556-yil", "Rossiya Ashtarxonni bosib oldi"),
        ("1601-yil", "ashtarxoniylar hukmronligi boshlandi"),
        ("1613-yil", "Toshkent qozoqlardan ozod etildi"),
        ("1655-yil", "Abulg'oziyxon yurishi"),
    ], people=[
        ("Boqi Muhammad", "ashtarxoniylarning birinchi xoni"),
        ("Imomqulixon", "Buxoro xoni"),
        ("Subhonqulixon", "Buxoro xoni"),
        ("Anushaxon", "Xiva xoni"),
    ]),

    topic(8, "Buxoro xonligida markaziy hokimiyatning zaiflashuvi", TEXT[8], [
        tf("Ubaydullaxon II soliqlarni to'rt barobar oshirgan.", "T", "Bu xalqni xonavayron qilgan."),
        tf("1709-yilda Farg'ona vodiysi Buxoro xonligidan ajralib chiqqan.", "T", "Keyinchalik u yerda Qo'qon xonligi tuzilgan."),
        tf("1708-yilgi pul islohoti savdoni jonlantirgan.", "F", "Pul qadrsizlanib, savdo susaygan."),
        tf("Abulfayzxon kuchli va mustaqil hukmdor bo'lgan.", "F", "U amirlar qo'lida qo'g'irchoqqa aylangan."),
        mcq("Ubaydullaxon II qaysi yili o'ldirilgan?", ["1711", "1702", "1708", "1723"], "Fitnachilar tomonidan."),
        mcq("Mang'it qabilasidan chiqqan nufuzli amir kim?", ["Muhammad Hakimbiy", "Ibrohimbiy", "Mahmudbiy", "Rajab Sulton"], "Muhammad Hakimbiy otaliq."),
        mcq("1723-yilda Samarqandda taxtga kim o'tqazilgan?", ["Rajab Sulton", "Abulfayzxon", "Ubaydullaxon", "Ibrohimbiy"], "Ibrohimbiyning kuyovi."),
        mcq("1708-yilgi islohotda bitta eski tangadan nechta yangi tanga zarb etilgan?", ["To'rtta", "Ikkita", "Uchta", "O'nta"], "Pul qadri amalda 4 barobar tushgan."),
    ], terms=[
        ("Parokandalik", "viloyatlarning markazga bo'ysunmasligi"),
        ("Tanhodor", "xizmat evaziga yer daromadini oluvchi"),
        ("Pul islohoti", "pul tizimini o'zgartirish"),
    ], dates=[
        ("1708-yil", "pul islohoti"),
        ("1709-yil", "Farg'ona ajralib chiqdi"),
        ("1711-yil", "Ubaydullaxon II o'ldirildi"),
        ("1723-yil", "Ibrohimbiy Samarqandni egalladi"),
    ], people=[
        ("Ubaydullaxon II", "Buxoro xoni"),
        ("Abulfayzxon", "Buxoro xoni"),
        ("Muhammad Hakimbiy", "mang'it amiri"),
        ("Ibrohimbiy", "Shahrisabz hokimi"),
    ]),
]
