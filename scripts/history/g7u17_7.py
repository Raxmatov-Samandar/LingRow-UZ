"""7-sinf «O'zbekiston tarixi» (2017) — V bob, 30–34-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Amir Qazag'on Chig'atoy xoni emas, hokimiyatni qo'lga olgan turk amiri bo'lgan.
- Parijdagi oltin haykalcha haqidagi gap rivoyat — matnga kiritilmadi.
- Misr va Suriya Temurga qaramligini tan olgan, lekin Temur Misrga kirmagan.
- Anqara jangidagi qo'shin soni manbalarda turlicha — raqam berilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. Amir Temur va temuriylar davri tarixi"

TEXT = {
    30: [
        "## Tarqoq yurt",
        "XIV asr o'rtalarida Movarounnahr o'nga yaqin beklikka bo'lingan edi. Har bir bek o'zini mustaqil hukmdor deb bilgan. Ular bir-biri bilan urushgan. Bundan foydalanib Mo'g'uliston xonlari yurtga hujum qilgan va talagan.",
        "## Temurning yoshligi",
        "Amir Temur 1336-yil 9-aprelda Kesh yaqinidagi Xo'ja Ilg'or qishlog'ida tug'ildi. Otasi Tarag'ay barlos urug'ining obro'li beki, onasi Takina xotun edi. Temur yetti yoshidan o'qigan. U ot chopish, kamondan otish va ovni yaxshi ko'rgan. Bolalikdagi do'stlari keyin uning sarkardalari bo'ldi.",
        "## Siyosatga kirishi",
        "1360-yilda Mo'g'uliston xoni Tug'luq Temur bostirib keldi. Ko'p beklar qochib ketdi. 24 yoshli Temur esa xonning oldiga borib, Keshga hokim bo'ldi. Shu bilan yurtini talonchilikdan saqladi. Keyin u xonning o'g'li Ilyosxo'ja bilan kelisha olmadi. Temur Balx hokimi Amir Husayn bilan ittifoq tuzdi. 1364-yilda ular mo'g'ullarni quvib chiqardi.",
        "## Loy jangi",
        "1365-yil 22-mayda Chirchiq bo'yida katta jang bo'ldi. Kuchli yomg'irdan maydon loyga aylandi. Husayn vaqtida yordam bermadi va ittifoqchilar yengildi. Bu voqea \"Loy jangi\" deb ataladi.",
        "## Sarbadorlar",
        "Samarqandda qo'shin yo'q edi. Shaharni xalqning o'zi himoya qildi. Mudarris Mavlonozoda, hunarmand Abu Bakr Kalaviy va mergan Xurdaki Buxoriy ularga boshchilik qildi. Ular sarbadorlar deb atalgan. Mo'g'ullar yengilib, ketdi. 1366-yilda Husayn ikki rahbarni dorga osdirdi. Temur esa Mavlonozodani qutqarib qoldi. Keyin Husayn bilan Temurning orasi buzildi.",
    ],
    31: [
        "## Birlashish zarurligi",
        "Beklar urushi xalqni charchatgan edi. Dehqon ekinini, savdogar molini tinch olib yura olmasdi. Hamma kuchli va adolatli davlat tuzilishini xohlardi. Temur buni yaxshi tushundi. Uni ulamolar, harbiylar, savdogarlar va hunarmandlar qo'lladi.",
        "## Balx yurishi",
        "1370-yil bahorida Temur Husaynga qarshi yurdi. Termiz yaqinida unga Sayyid Baraka uchradi. U Temurga nog'ora va bayroq berdi. Bular hokimiyat belgisi edi. Yo'lda ko'p amirlar Temurga qo'shildi. Balx 10-aprelda taslim bo'ldi, Husayn o'ldirildi. Ertasi kuni qurultoy Temurni Movarounnahr amiri deb tan oldi.",
        "## Poytaxt Samarqand",
        "1370-yil yozida Samarqandda yana qurultoy bo'ldi. Unda davlat tizimi va qo'shin masalasi hal qilindi. Samarqand poytaxt bo'ldi. Shahar atrofiga yangi devor va qal'alar qurildi. Mo'g'ullar bosqinidan keyin bunday katta qurilish birinchi marta boshlangan edi.",
        "## Yurtni birlashtirish",
        "Temur Toshkent, Farg'ona va Sirdaryo bo'ylarini o'ziga bo'ysundirdi. Xorazm uzoq qarshilik ko'rsatdi. U yerga besh marta yurish qilindi. Xorazm 1388-yilda butunlay qo'shib olindi.",
        "## Xuroson",
        "1381-yilda Hirot egallandi. Saraxs va Sabzavor kabi shaharlar jangsiz taslim bo'ldi. Shunday qilib, Movarounnahr, Xorazm va Xuroson bitta davlatga birlashdi. Ichki urushlar to'xtadi. Savdo yo'llari xavfsiz bo'ldi, dehqonchilik va hunarmandchilik tiklandi. Samarqand esa dunyoning yirik shaharlaridan biriga aylana boshladi.",
    ],
    32: [
        "## Boshqaruv",
        "Markaziy boshqaruv ikki qism edi: dargoh va devon. Dargohga Temurning o'zi boshchilik qilgan. Devonni bosh vazir — devonbegi boshqargan. Alohida vazirlar qo'shin, soliq va moliya ishlarini yuritgan. Yo'llarda yomxonalar bo'lgan, xabarni choparlar tez yetkazgan. Temur saltanatni to'rt ulusga bo'lib, o'g'il va nabiralariga bergan. Ular soliqning bir qismini Samarqandga yuborgan.",
        "## Qo'shin",
        "Qo'shin o'nlik tizimda tuzilgan. O'n ming askar tuman, ming askar hazora, yuz askar qo'shun, o'n askar ayl deyilgan. Askarlar ko'chmanchi va o'troq aholidan olingan. Qo'shin markaz, o'ng va chap qanotga bo'lingan. Qanotni qo'riqlovchi maxsus qism qanbul deb atalgan. U dushmanni yon tomondan aylanib o'tgan.",
        "## Yurishlar",
        "Temur Oltin O'rda xoni To'xtamishga taxt olishda yordam bergan edi. Keyin To'xtamish unga hujum qila boshladi. 1395-yilda Terek bo'yida To'xtamish butunlay yengildi. Eron, Iroq va Suriyaga uch katta yurish bo'ldi. 1398-yilda Dehli olindi.",
        "## Anqara jangi",
        "1402-yil 20-iyulda Anqara yaqinida Temur Usmonli sultoni Boyazid Yildirimni yengdi. Sulton asirga tushdi. Yevropa qirollari Temurni tabrikladi. 1404-yil oxirida u Xitoyga yo'l oldi, lekin 1405-yil 18-fevralda O'trorda vafot etdi.",
        "## Temur tuzuklari",
        "\"Temur tuzuklari\" asarida davlatni boshqarish va qo'shin tuzish qoidalari yozilgan. Unda ishlarning ko'pi kengash va aql bilan, oz qismi qilich bilan hal qilingani aytiladi. \"Kuch — adolatda\" — Temurning mashhur shiori.",
    ],
    33: [
        "## Asosiy maqsadlar",
        "Temur chegaralarni tinch saqlashni, savdoni kengaytirishni va boshqa davlatlar bilan aloqani mustahkamlashni istagan. O'sha davrda eng kuchli davlatlar Temur davlati, Usmonli Turkiya, Misr va Oltin O'rda edi.",
        "## Sharqiy qo'shnilar",
        "Mo'g'uliston beklari Toshkent va Farg'onaga hujum qilib turardi. Avval muzokara qilindi, lekin foyda bermadi. Temur 1371–1390-yillarda yetti marta yurish qildi. Xitoyning Min imperatorlari qo'shnilarini o'ziga qaram deb bilgan. Temur bunga rozi bo'lmadi va ularning elchilarini boshqalardan yuqoriga o'tqazmadi.",
        "## Misr va Oltin O'rda",
        "Temur Misr sultoni Barquqqa do'stlik va savdo taklif qildi. Barquq esa elchilarni o'ldirdi. Misr, Turkiya va Oltin O'rda Temurga qarshi birlashmoqchi bo'ldi. Temur ularni birlashishga qo'ymay, navbat bilan yengdi: 1395-yilda To'xtamishni, 1402-yilda Boyazidni.",
        "## Yevropa bilan aloqa",
        "Temur Fransiya qiroli Karl VI va Angliya qiroli Genrix IV ga xat yozdi. U savdogarlar erkin yurishini taklif qildi. Fransiya bunga rozi bo'ldi. Ispaniyadagi Kastiliya qiroli Genrix III Klavixo boshchiligida elchi yubordi. Klavixo 1404-yilda Samarqandda bo'ldi va ko'rganlarini kundaligiga yozdi.",
        "## Savdo",
        "Temur Ipak yo'lini tikladi va karvonlarni himoya qildi. Samarqandga Hindistondan qimmatbaho tosh, Xitoydan ipak va choy kelgan. Klavixo Xitoydan kelgan 800 tuyali karvon haqida yozgan. Temur Samarqand atrofidagi qishloqlarga Damashq, Bag'dod, Misr kabi nomlar qo'ygan. U poytaxtini dunyodagi eng buyuk shahar deb ko'rsatmoqchi bo'lgan.",
    ],
    34: [
        "## Davlatchilikdagi xizmati",
        "Amir Temur 35 yil hukmronlik qildi. U mo'g'ullar zulmini tugatib, tarqoq beklikni bitta davlatga birlashtirdi. Kanallar qazildi, shaharlar obod bo'ldi. Hunarmandchilik, savdo va ilm rivojlandi.",
        "## Jahon tarixidagi o'rni",
        "Temur davlati Osiyo bilan Yevropani bog'ladi. Ipak yo'li tiklandi, savdo xavfsiz bo'ldi. Boyazid ustidan g'alaba Yevropaga Usmonlilar bosimini vaqtincha kamaytirdi. To'xtamishning yengilishi Oltin O'rdani zaiflashtirdi. Bu Rus knyazliklariga ham foyda berdi. Ammo Temurning yurishlari ko'p shaharlarga katta talafot yetkazganini ham unutmaslik kerak.",
        "## Yevropa olimlari Temur haqida",
        "Yevropaliklar XVI asrdan Temur haqida kitoblar yozgan. 1582-yilda Klavixo kundaligi Seviliyada bosildi. Ingliz yozuvchisi Kristofer Marlo \"Buyuk Temur\" dramasini yaratdi. Hozirgacha turli mamlakatlarda yuzlab asarlar chiqqan.",
        "## Sovet davrida",
        "Sovet davrida Temur asosan bosqinchi deb ko'rsatildi. 1968-yilda akademik Ibrohim Mo'minov uning davlatchilikdagi o'rni haqida risola yozdi. Olim buning uchun qattiq tanqid qilindi. Lekin uning ishi odamlarni tarixni xolis o'rganishga undadi.",
        "## Mustaqillik yillarida",
        "1996-yil \"Amir Temur yili\" deb e'lon qilindi. O'sha yili uning 660 yilligi YUNESKO bilan birga nishonlandi. Toshkentda Temuriylar tarixi muzeyi ochildi va \"Amir Temur\" ordeni ta'sis etildi. Toshkent, Samarqand va Shahrisabzda haykallar o'rnatildi. Keyin yoshlar uchun \"Temurbeklar maktabi\" harbiy litseylari paydo bo'ldi.",
    ],
}

TOPICS = [
    topic(30, "XIV asr o'rtalarida Movarounnahrda ijtimoiy-siyosiy vaziyat", TEXT[30], [
        tf("Amir Temur 1336-yilda tug'ilgan.", "T", "9-aprelda, Kesh yaqinida."),
        tf("Sarbadorlar mo'g'ullarga yordam bergan.", "F", "Ular mo'g'ullarga qarshi kurashgan."),
        tf("\"Loy jangi\" Chirchiq bo'yida bo'lgan.", "T", "1365-yil 22-mayda."),
        tf("Mavlonozodani Temur o'ldirtirgan.", "F", "Aksincha, o'limdan qutqargan."),
        mcq("\"Loy jangi\"da nega yengilishdi?", ["Husayn vaqtida yordam bermadi", "Temur kelmadi", "Ot yetmadi", "Qal'a yo'q edi"], "U maydonni tark etgan."),
        mcq("Temur qaysi urug'dan edi?", ["Barlos", "Jaloyir", "Qarluq", "Yag'mo"], "Otasi shu urug'ning beki bo'lgan."),
        mcq("Sarbadorlar qaysi shaharni himoya qildi?", ["Samarqandni", "Balxni", "Hirotni", "Urganchni"], "Shaharda muntazam qo'shin yo'q edi."),
        mcq("Temur Tug'luq Temur huzuriga nega bordi?", ["Keshni talonchilikdan saqlash uchun", "Xon bo'lish uchun", "Savdo qilish uchun", "Yordam berish uchun"], "U Kesh hokimi etib tayinlandi."),
    ], terms=[
        ("Sarbador", "\"boshi dorga tikilgan\", erk uchun kurashchi"),
        ("Beklik", "bek boshqaradigan mustaqil viloyat"),
    ], dates=[
        ("1336-yil 9-aprel", "Amir Temur tavalludi"),
        ("1365-yil 22-may", "\"Loy jangi\""),
        ("1366-yil", "sarbadorlar harakati bostirildi"),
    ], people=[
        ("Amir Husayn", "Balx hokimi"),
        ("Ilyosxo'ja", "Tug'luq Temurning o'g'li"),
        ("Mavlonozoda", "sarbadorlar rahbari"),
    ]),

    topic(31, "Amir Temur — markazlashgan davlat asoschisi", TEXT[31], [
        tf("Samarqand 1370-yilda poytaxt bo'ldi.", "T", "Qurultoyda e'lon qilingan."),
        tf("Nog'ora va bayroq savdo belgisi edi.", "F", "Ular hokimiyat ramzi."),
        tf("Xorazmga besh marta yurish qilingan.", "T", "1388-yilda bo'ysundirildi."),
        tf("Amir Husayn Temurdan keyin taxtga chiqdi.", "F", "U 1370-yilda o'ldirildi."),
        mcq("Temurga nog'ora va bayroqni kim berdi?", ["Sayyid Baraka", "Klavixo", "Mavlonozoda", "Tug'luq Temur"], "Termiz yaqinida."),
        mcq("Hirot qachon egallandi?", ["1381-yil", "1402-yil", "1370-yil", "1360-yil"], "Xuroson shundan keyin birlashtirildi."),
        mcq("Balx qachon taslim bo'ldi?", ["1370-yil 10-aprel", "1365-yil 22-may", "1405-yil 18-fevral", "1388-yil iyul"], "Ertasi kuni qurultoy bo'ldi."),
        mcq("Birlashgan davlatning foydasi nima bo'ldi?", ["Ichki urush to'xtab, savdo tiklandi", "Soliq yo'qoldi", "Shaharlar kamaydi", "Qo'shin tarqatildi"], "Yo'llar xavfsiz bo'ldi."),
    ], terms=[
        ("Markazlashgan davlat", "bitta markazdan boshqariladigan davlat"),
        ("Qurultoy", "zodagonlarning umumiy yig'ini"),
    ], dates=[
        ("1370-yil", "Amir Temur hokimiyatga keldi"),
        ("1381-yil", "Hirot olindi"),
        ("1388-yil", "Xorazm qo'shib olindi"),
    ], people=[("Sayyid Baraka", "Temurning piri, din olimi")]),

    topic(32, "Amir Temur saltanatining tashkil topishi", TEXT[32], [
        tf("Tuman — o'n ming askar.", "T", "Qo'shin o'nlik tizimda tuzilgan."),
        tf("Anqara jangida Boyazid g'alaba qozondi.", "F", "U yengilib, asirga tushdi."),
        tf("Devonni devonbegi boshqargan.", "T", "U bosh vazir edi."),
        tf("Temur Xitoyda vafot etgan.", "F", "U O'trorda vafot etgan."),
        mcq("Terek jangida kim yengildi?", ["To'xtamish", "Boyazid", "Barquq", "Husayn"], "1395-yilda."),
        mcq("Qanbulning vazifasi nima?", ["Qanotni qo'riqlash va aylanib o'tish", "Soliq yig'ish", "Ovqat pishirish", "Yo'l qurish"], "Bu Temurning harbiy yangiligi."),
        mcq("\"Kuch — adolatda\" kimning shiori?", ["Amir Temurning", "Chingizxonning", "Boyazidning", "Klavixoning"], "Adolat davlatni kuchli qiladi degani."),
        mcq("Ulus hokimlari Samarqandga nima yuborgan?", ["Soliqning bir qismini", "Faqat xat", "Hech narsa", "Kitoblar"], "Yurishda qo'shin bilan ham qatnashgan."),
    ], terms=[
        ("Devonbegi", "bosh vazir"),
        ("Tuman", "o'n ming askarlik qism"),
        ("Hazora", "ming askarlik qism"),
        ("Qanbul", "qo'shin qanotini himoyalovchi qism"),
    ], dates=[
        ("1395-yil", "Terek jangi"),
        ("1398–1399-yillar", "Hindiston yurishi"),
        ("1402-yil 20-iyul", "Anqara jangi"),
        ("1405-yil 18-fevral", "Amir Temur vafoti"),
    ], people=[
        ("To'xtamish", "Oltin O'rda xoni"),
        ("Boyazid Yildirim", "Usmonli sultoni"),
    ]),

    topic(33, "Amir Temurning tashqi siyosati", TEXT[33], [
        tf("Klavixo Samarqandga 1404-yilda kelgan.", "T", "U Kastiliya elchisi edi."),
        tf("Misr sultoni Barquq Temur elchilarini hurmat bilan kutib oldi.", "F", "U elchilarni o'ldirgan."),
        tf("Temur Yevropa bilan erkin savdoni taklif qilgan.", "T", "Fransiya rozi bo'lgan."),
        tf("Temur Xitoy ustunligini tan olgan.", "F", "U Xitoy elchilarini yuqoriga o'tqazmagan."),
        mcq("Klavixo kimning elchisi edi?", ["Genrix III ning", "Karl VI ning", "Genrix IV ning", "Barquqning"], "Kastiliya — hozirgi Ispaniyada."),
        mcq("Temur dushman ittifoqini qanday yengdi?", ["Navbat bilan, alohida-alohida", "Hammasi bilan bir kunda", "Oltin berib", "Qal'ada kutib"], "Birlashishiga yo'l qo'ymadi."),
        mcq("Qishloqlarga nega mashhur shahar nomlari berildi?", ["Samarqandning buyukligini ko'rsatish uchun", "Aholi so'ragani uchun", "Soliq uchun", "Adashtirish uchun"], "Damashq, Bag'dod, Misr kabi."),
        mcq("Mo'g'ulistonga nechta yurish bo'lgan?", ["7", "2", "15", "1"], "1371–1390-yillarda."),
    ], terms=[
        ("Elchi", "bir davlatning boshqasiga yuborgan vakili"),
        ("Ittifoq", "davlatlarning birgalikda harakat qilish kelishuvi"),
    ], dates=[
        ("1371–1390-yillar", "Mo'g'ulistonga yurishlar"),
        ("1403-yil", "Karl VI ning javob xati"),
        ("1404-yil", "Klavixo Samarqandda"),
    ], people=[
        ("Klavixo", "ispan elchisi va kundalik muallifi"),
        ("Karl VI", "Fransiya qiroli"),
        ("Genrix IV", "Angliya qiroli"),
    ]),

    topic(34, "Amir Temurning jahon tarixida tutgan o'rni", TEXT[34], [
        tf("1996-yil \"Amir Temur yili\" bo'lgan.", "T", "660 yillik nishonlangan."),
        tf("Sovet davrida Temur doim maqtalgan.", "F", "U asosan bosqinchi deb ko'rsatilgan."),
        tf("Klavixo kundaligi Seviliyada bosilgan.", "T", "1582-yilda."),
        tf("Temur bor-yo'g'i besh yil hukmronlik qilgan.", "F", "35 yil hukmronlik qilgan."),
        mcq("1968-yilda Temur haqida risola yozgan olim kim?", ["Ibrohim Mo'minov", "Marlo", "Klavixo", "Grekov"], "U buning uchun tanqid qilingan."),
        mcq("\"Buyuk Temur\" dramasi muallifi kim?", ["Kristofer Marlo", "Shekspir", "Shayxzoda", "Perondino"], "Ingliz dramaturgi."),
        mcq("To'xtamishning yengilishi kimga foyda berdi?", ["Rus knyazliklariga", "Misrga", "Xitoyga", "Oltin O'rdaga"], "Oltin O'rda zaiflashdi."),
        mcq("Temur davlatining savdoga xizmati nima?", ["Ipak yo'lini tikladi", "Dengiz kanali qazdi", "Savdoni taqiqladi", "Pulni bekor qildi"], "Sharq va G'arb bog'landi."),
    ], terms=[
        ("Sohibqiron", "\"baxtli yulduz egasi\", Temurning laqabi"),
        ("Risola", "ilmiy kichik asar"),
    ], dates=[
        ("1370–1405-yillar", "Amir Temur hukmronligi"),
        ("1968-yil", "Ibrohim Mo'minov risolasi"),
        ("1996-yil", "660 yillik yubiley"),
    ], people=[("Ibrohim Mo'minov", "faylasuf olim")]),
]
