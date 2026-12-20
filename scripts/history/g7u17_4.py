"""7-sinf «O'zbekiston tarixi» (2017) — III bob, 17–21-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Shirvon Armaniston emas, hozirgi Ozarbayjon hududidagi tarixiy o'lka.
- Jaloliddin «mo'g'ullarni Sharqiy Yevropaga qo'ymagan» degan da'vo kiritilmadi: Jebe va Subutoy 1223-yilda Kalka bo'yida ruslarni yenggan.
- Urganch qamali darslikda 7 oy; boshqa manbalarda 4–5 oy — matnda «bir necha oy».
- Qo'shin sonlari (110 ming, 100 ming asir) o'rta asr mualliflarining taxminlari; matnga qat'iy raqam sifatida kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Movarounnahrda mustaqil davlatlarning tashkil topishi"

TEXT = {
    17: [
        "## Ma'muniylar",
        "X asrda Xorazm ikki qismga bo'lingan edi. 995-yilda Gurganch hokimi Ma'mun ibn Muhammad Katni olib, yurtni birlashtirdi. Poytaxt Gurganch bo'ldi. Ma'mun xorazmshoh unvonini oldi. Uning sulolasi davrida fan rivojlandi. 1017-yilda Mahmud G'aznaviy Xorazmni bosib oldi.",
        "## Anushteginiylar",
        "XI asr o'rtasida Xorazm Saljuqiylarga qaram bo'ldi. Ular Anushteginni bu yerga noib qildi. Uning o'g'li Qutbiddin Muhammad xorazmshoh unvonini oldi, lekin Saljuqiylarga sodiq qoldi. Nabirasi Otsiz (1127–1156) mustaqillik uchun kurashdi. U Sirdaryo quyi oqimi va Mang'ishloqni bo'ysundirdi.",
        "## Takash davri",
        "1153-yilda o'g'uzlar Saljuqiy sulton Sanjarni yengdi. Saljuqiylar davlati parchalana boshladi. Xorazmshoh Takash (1172–1200) bundan foydalandi. U Nishopur, Ray va Marvni oldi. 1194-yilda Eronning g'arbidagi Saljuqiylarni yengdi. Xorazm katta davlatga aylandi.",
        "## Alovuddin Muhammad",
        "Uning o'g'li Muhammad (1200–1220) yerlarni yanada kengaytirdi. U 1210-yilda qoraxitoylarni yengdi, Movarounnahrni ozod qildi. Davlat Orol va Kaspiydan Iroqqacha, Yettisuvdan G'aznagacha cho'zildi. Muhammadni \"Iskandari soniy\" — ikkinchi Iskandar deb ulug'lashgan.",
        "## Ichki zaiflik",
        "Tashqaridan kuchli ko'ringan davlat ichida norozilik ko'p edi. Soliqlar og'ir, amaldorlar zolim bo'lgan. 1210-yilda O'tror, 1212-yilda Samarqand qo'zg'oldi. Shoh qo'zg'olonlarni qonli bostirdi. Viloyat hokimlari ham unga chin dildan bo'ysunmagan. Shuning uchun bu ulkan davlat uzoq yashamadi.",
    ],
    18: [
        "## Chingizxon davlati",
        "1206-yilda mo'g'ul qabilalari qurultoyi Temuchinni ulug' xon qilib sayladi. U Chingizxon nomini oldi. Tez orada Mo'g'ullar davlati Xorazm chegarasiga yetdi.",
        "## Elchilar",
        "Ikki hukmdor bir-birini kuzatib turgan. 1216-yilda Xorazmshoh Bahouddin Roziy boshchiligida elchi yubordi. Chingizxon uni yaxshi kutib oldi va savdo qilishni taklif etdi. 1218-yilda uning elchisi, xorazmlik Mahmud Yalavoch Buxoroga keldi. Chingizxon Muhammadni \"o'g'lim qatorida ko'raman\" degan. Sharqda bu qaramlik ma'nosini berardi. Shohga bu gap yoqmadi. U Yalavochdan josus bo'lishni so'radi.",
        "## O'tror fojiasi",
        "1218-yilda mo'g'ullardan katta karvon keldi: 500 tuya va 450 savdogar. O'tror hokimi G'oyirxon (Inolchiq) ularni josus deb o'ldirdi va molini oldi. Faqat bitta tuyakash qochib qutuldi.",
        "## Urushga bahona",
        "Chingizxon elchi yuborib, aybdorni berishni talab qildi. Xorazmshoh elchini o'ldirtirdi, hamrohlarining soqolini qirqtirib, haqorat qildi. Elchini o'ldirish o'sha davrda urush e'lon qilish bilan teng edi.",
        "## Davlat nega tayyor emas edi?",
        "Xorazm qo'shini ko'p edi, ammo birligi yo'q edi. Hokimlar o'z bilganicha ish yuritgan. Shohning onasi Turkon xotun qipchoq sarkardalari bilan birga o'g'liga qarshi turgan. Davlat kengashi tuzildi, lekin foyda bermadi. Xalq og'ir soliqdan norozi edi. Chingizxon bularning hammasini savdogarlar orqali bilgan.",
    ],
    19: [
        "## Noto'g'ri reja",
        "Urush oldidan harbiy kengash bo'ldi. Jaloliddin va Xo'jand hokimi Temur Malik hamma kuchni bir joyga yig'ishni taklif qildi. Xorazmshoh rozi bo'lmadi. U katta qo'shin o'zini taxtdan ag'darishidan qo'rqdi. Askarlar shaharlarga bo'lib yuborildi.",
        "## O'tror va Buxoro",
        "1219-yil kuzida mo'g'ullar O'trorni qamal qildi. Shahar besh oy turdi. Sarkarda Qoracha hojib taslim bo'ldi, uni ham o'ldirishdi. G'oyirxon oxirigacha jang qildi. 1220-yil fevralda Buxoro olindi, talandi va yoqildi. Kutubxonalar ham kuydi.",
        "## Samarqand va Xo'jand",
        "1220-yil martda Samarqand uch kun jangdan keyin olindi. Chingizxon omonlik va'da qilib, so'zida turmadi. Xo'jandda Temur Malik qattiq qarshilik ko'rsatdi. U ming jangchi bilan Sirdaryodagi orolga o'tdi. Keyin qayiqlarda jang qilib, Xorazmga yetib bordi.",
        "## Urganch",
        "1221-yilda poytaxt Urganch qamal qilindi. Shahar bir necha oy taslim bo'lmadi. Har bir ko'cha uchun jang ketdi. Mo'g'ullar hech qayerda bunchalik ko'p askar yo'qotmagan. Oxirida ular to'g'onni buzib, shaharni suvga bostirdi. Hunarmandlar Mo'g'ulistonga haydab ketildi.",
        "## Najmiddin Kubro",
        "Keksa shayx Najmiddin Kubro ham himoyachilar safida edi. Chingizxon unga shahardan chiqib ketishni taklif qildi. U xalqini tashlab ketmasligini aytdi. Shayx shogirdlari bilan jang qilib, halok bo'ldi. Rivoyatga ko'ra, dushman uning qo'lidan bayroqni olib qo'ya olmagan.",
    ],
    20: [
        "## Taxtning o'tishi",
        "Muhammad Xorazmshoh shaharma-shahar qochdi. 1220-yil dekabrda u Kaspiy dengizidagi orolda vafot etdi. O'limidan oldin o'g'li Jaloliddinni vorisi qildi. Jaloliddin Urganchda qola olmadi, chunki sarkardalar unga qarshi edi. U G'aznaga borib, qo'shin yig'di.",
        "## Parvon jangi",
        "Avval u Valiyon qal'asi yonida mo'g'ullarni yengdi. 1221-yilda Parvon dashtida Shiki Xutuxu no'yon qo'shinini tor-mor qildi. Bu mo'g'ullarning shu urushdagi eng katta mag'lubiyati edi. Xabar tarqalgach, bir necha shaharda xalq qo'zg'oldi.",
        "## O'lja janjali",
        "Afsuski, g'alabadan keyin sarkardalar o'lja talashdi. Sayfuddin Ag'roq va boshqalar qo'shinini olib ketdi. Jaloliddin kuchining yarmidan ayrildi. Chingizxon bundan foydalanib, o'zi yurish boshladi.",
        "## Sind jangi",
        "1221-yil 25-noyabrda Sind (Hind) daryosi bo'yida jang bo'ldi. Jaloliddin qattiq kurashdi, ammo qurshovda qoldi. U ot bilan baland qirg'oqdan daryoga sakrab, narigi tomonga o'tdi. Bir necha ming askari ham suzib chiqdi. Chingizxon qoyil qolib, \"O'g'il mana shunday bo'lishi kerak\" degan ekan.",
        "## Istilo oqibatlari",
        "Samarqand, Buxoro, Urganch va Marv xarobaga aylandi. Marvdagi katta to'g'on buzildi, dalalar qurib qoldi. Aholi keskin kamaydi. Eng yaxshi ustalar olib ketildi. Kitoblar yoqildi, savdo yo'llari bo'shab qoldi. Yurt uzoq yillar o'nglana olmadi.",
    ],
    21: [
        "## Hindistondagi davr",
        "Daryodan o'tgach, Jaloliddin tarqoq askarlarini yig'di. U Shatra hokimini yengdi va Shimoliy Hindistonda o'z hokimiyatini o'rnatdi. Uning nomi bilan tanga chiqarildi. Ammo mahalliy hukmdorlar unga qarshi birlasha boshladi. Uch yildan keyin, 1224-yilda u Eronga qaytdi.",
        "## Eronda",
        "Kirmon, Fors va Isfahon uni sulton deb tan oldi. Jaloliddin musulmon hukmdorlarni mo'g'ullarga qarshi birlashishga chaqirdi. Lekin Bag'dod xalifasi undan ko'proq qo'rqardi. U qo'shin yubordi va Basra yaqinida yengildi.",
        "## Ozarbayjon va Gurjiston",
        "1225-yilda Jaloliddin Tabrizni olib, poytaxt qildi. O'sha yili Garni yonida gurjilarni yengdi. 1226-yilda Tiflis olindi. 1227-yilda Isfahon yaqinida mo'g'ul sarkardasi Taynol bilan jang qildi. Taynol uning jasoratiga qoyil qolgan.",
        "## Xiyonatlar",
        "Qo'shni hukmdorlar uning kuchayishini istamadi. Ukasi G'iyosiddin qo'shini bilan ketib qoldi. Vaziri Sharofulmulk dushmanlarga yashirin xat yozdi. 1230-yilda Ko'niya va boshqa davlatlarning birlashgan qo'shini Arzinjon yonida Jaloliddinni yengdi.",
        "## So'nggi kunlar",
        "1231-yilda mo'g'ullar uning qarorgohiga kechasi hujum qildi. Jaloliddin Kurdiston tog'lariga chiqib ketdi va o'sha yerda kurdlar qo'lida halok bo'ldi. U 33 yoshda edi. O'n bir yil davomida u mo'g'ullarga qarshi eng katta kuch bo'lib qoldi. Uning vafotidan keyin Eronni mo'g'ullar osonroq egalladi. Birlik bo'lmasa, jasorat ham yetarli emasligini shu voqea ko'rsatadi.",
    ],
}

TOPICS = [
    topic(17, "Xorazm davlati va uning yuksalishi", TEXT[17], [
        tf("995-yilda Ma'mun Xorazmni birlashtirdi.", "T", "Poytaxt Gurganch bo'ldi."),
        tf("Otsiz Saljuqiylardan mustaqil bo'lish uchun kurashmagan.", "F", "Xorazm mustaqilligi uning nomi bilan bog'liq."),
        tf("Takash 1194-yilda Saljuqiylarni yengdi.", "T", "Eronda."),
        tf("Muhammad davrida xalqning ahvoli juda yaxshi edi.", "F", "Soliqlar og'ir, qo'zg'olonlar bo'lgan."),
        mcq("\"Iskandari soniy\" kimning laqabi?", ["Alovuddin Muhammadning", "Otsizning", "Takashning", "Ma'munning"], "\"Ikkinchi Iskandar\" degani."),
        mcq("Anushtegin kimning noibi edi?", ["Saljuqiylarning", "Arablarning", "Mo'g'ullarning", "Somoniylarning"], "Keyin avlodi mustaqil bo'ldi."),
        mcq("1212-yilda qaysi shahar qo'zg'oldi?", ["Samarqand", "Marv", "Kat", "Balx"], "Qo'zg'olon qonli bostirildi."),
        mcq("Muhammad 1210-yilda kimni yengdi?", ["Qoraxitoylarni", "Mo'g'ullarni", "Arablarni", "G'aznaviylarni"], "Movarounnahr ulardan ozod bo'ldi."),
    ], terms=[
        ("Ma'muniylar", "995–1017-yillarda Xorazmni boshqargan sulola"),
        ("Anushteginiylar", "Xorazmshohlarning so'nggi sulolasi"),
    ], dates=[
        ("995-yil", "Xorazmning birlashuvi"),
        ("1127–1156-yillar", "Otsiz hukmronligi"),
        ("1194-yil", "Saljuqiylar ustidan g'alaba"),
        ("1210-yil", "qoraxitoylar yengildi"),
    ], people=[
        ("Otsiz", "mustaqillik uchun kurashgan xorazmshoh"),
        ("Takash", "davlatni kengaytirgan xorazmshoh"),
        ("Alovuddin Muhammad", "1200–1220-yillardagi xorazmshoh"),
    ]),

    topic(18, "Xorazmshoh va Chingizxon munosabatlari", TEXT[18], [
        tf("O'trorda savdo karvoni talangan.", "T", "Buni G'oyirxon qilgan."),
        tf("Xorazmshoh Chingizxonga aybdorni topshirdi.", "F", "U elchini o'ldirtirdi."),
        tf("Mahmud Yalavoch xorazmlik savdogar edi.", "T", "U Chingizxonga elchi bo'lgan."),
        tf("Turkon xotun o'g'lini hamisha qo'llagan.", "F", "U sarkardalar bilan birga o'g'liga qarshi turgan."),
        mcq("Temuchin qachon Chingizxon bo'ldi?", ["1206-yil", "1218-yil", "1155-yil", "1227-yil"], "Qurultoyda saylangan."),
        mcq("Karvonda nechta savdogar bor edi?", ["450", "50", "1000", "27"], "500 tuya bilan."),
        mcq("\"O'g'lim qatorida ko'raman\" gapi nimani anglatgan?", ["Qaram qilish niyatini", "Qarindoshlikni", "Urush tugashini", "Sovg'ani"], "Sharq diplomatiyasida shunday tushunilgan."),
        mcq("Xorazmning asosiy zaifligi nima edi?", ["Ichki birlik yo'qligi", "Askari yo'qligi", "Shahari yo'qligi", "Tangasi yo'qligi"], "Qo'shin ko'p, lekin kelishuv yo'q edi."),
    ], terms=[
        ("Qurultoy", "mo'g'ul va turk zodagonlarining yig'ilishi"),
        ("Diplomatiya", "davlatlar o'rtasidagi muzokara ishlari"),
        ("Josus", "yashirin ma'lumot yig'uvchi"),
    ], dates=[
        ("1206-yil", "Mo'g'ullar davlati tuzildi"),
        ("1216-yil", "Xorazmshoh elchilari Chingizxon huzurida"),
        ("1218-yil", "O'tror fojiasi"),
    ], people=[
        ("Chingizxon", "mo'g'ullar ulug' xoni"),
        ("Mahmud Yalavoch", "Chingizxon elchisi"),
        ("G'oyirxon (Inolchiq)", "O'tror hokimi"),
        ("Turkon xotun", "Xorazmshohning onasi"),
    ]),

    topic(19, "Muhammad Xorazmshohning mudofaa tadbirlari", TEXT[19], [
        tf("Xorazmshoh qo'shinni shaharlarga bo'lib yubordi.", "T", "Bu katta xato bo'ldi."),
        tf("Temur Malik Buxoroni himoya qilgan.", "F", "U Xo'jandni himoya qilgan."),
        tf("Najmiddin Kubro Urganchda halok bo'ldi.", "T", "U shahardan ketishni rad etgan."),
        tf("O'tror bir kunda taslim bo'lgan.", "F", "Qamal besh oy davom etgan."),
        mcq("Mo'g'ullar yurishi qachon boshlandi?", ["1219-yil kuzi", "1206-yil bahori", "1231-yil", "1194-yil"], "O'trordan boshlandi."),
        mcq("Jaloliddin nimani taklif qildi?", ["Kuchni bir joyga yig'ishni", "Darhol taslim bo'lishni", "Elchi yuborishni", "Poytaxtni tashlashni"], "Temur Malik ham shunday fikrda edi."),
        mcq("Urganch qanday vayron qilindi?", ["To'g'on buzilib, suv bosdi", "Zilzila bo'ldi", "Aholi o'zi yoqdi", "Qum bosdi"], "Uzoq qamaldan keyin."),
        mcq("Nega shoh qo'shinni birlashtirmadi?", ["Taxtdan ag'darishlaridan qo'rqdi", "Askar yetmadi", "Ot yo'q edi", "Qish edi"], "Sarkardalarga ishonmagan."),
    ], terms=[
        ("Qamal", "shaharni o'rab olish"),
        ("Mudofaa", "dushmandan himoyalanish"),
        ("Kubroviylik", "Najmiddin Kubro asos solgan tasavvuf yo'li"),
    ], dates=[
        ("1219-yil", "O'tror qamali boshlandi"),
        ("1220-yil", "Buxoro va Samarqand olindi"),
        ("1221-yil", "Urganch olindi"),
    ], people=[
        ("Temur Malik", "Xo'jand himoyachisi"),
        ("Najmiddin Kubro", "shayx, Urganch himoyachisi"),
    ]),

    topic(20, "Jaloliddin Manguberdining taxtga o'tirishi", TEXT[20], [
        tf("Parvon jangida Jaloliddin g'alaba qozondi.", "T", "Mo'g'ullar katta mag'lubiyatga uchradi."),
        tf("Muhammad Xorazmshoh Samarqandda halok bo'lgan.", "F", "U Kaspiydagi orolda vafot etgan."),
        tf("Jaloliddin Sind daryosidan ot bilan o'tgan.", "T", "Chingizxon unga qoyil qolgan."),
        tf("Istilodan keyin shaharlar darhol gulladi.", "F", "Ular uzoq vaqt xaroba bo'lib qoldi."),
        mcq("Parvondan keyin qo'shin nega bo'lindi?", ["O'lja talashgani uchun", "Kasallik tufayli", "Qish kelgani uchun", "Taxt sotilgani uchun"], "Ba'zi sarkardalar ketib qoldi."),
        mcq("Sind jangi qachon bo'ldi?", ["1221-yil 25-noyabr", "1220-yil 16-fevral", "1231-yil avgust", "1218-yil bahor"], "Hind daryosi bo'yida."),
        mcq("Jaloliddin qo'shinni qayerda yig'di?", ["G'aznada", "Bag'dodda", "O'trorda", "Suyobda"], "Hozirgi Afg'onistonda."),
        mcq("Mo'g'ullar hunarmandlarni nima qildi?", ["Mo'g'ulistonga olib ketdi", "Ozod qildi", "Hokim qildi", "Soliqdan ozod qildi"], "Yurtimizda hunar so'nib qoldi."),
    ], terms=[
        ("No'yon", "mo'g'ul sarkardasi, bek"),
        ("Voris", "taxtni meros oluvchi"),
        ("O'lja", "urushda qo'lga kiritilgan mol"),
    ], dates=[
        ("1220-yil dekabr", "Muhammad Xorazmshoh vafoti"),
        ("1221-yil", "Parvon jangi"),
        ("1221-yil 25-noyabr", "Sind jangi"),
    ], people=[
        ("Jaloliddin Manguberdi", "so'nggi xorazmshoh, sarkarda"),
        ("Shiki Xutuxu", "Parvonda yengilgan mo'g'ul sarkardasi"),
    ]),

    topic(21, "Jaloliddin Manguberdi mohir sarkarda", TEXT[21], [
        tf("Jaloliddin Tabrizni poytaxt qildi.", "T", "1225-yilda."),
        tf("Bag'dod xalifasi unga yordam bergan.", "F", "Xalifa unga qarshi qo'shin yuborgan."),
        tf("U Hindistonda uch yilcha hukmronlik qildi.", "T", "1224-yilda Eronga qaytdi."),
        tf("Jaloliddin 70 yoshda vafot etgan.", "F", "U 33 yoshda halok bo'lgan."),
        mcq("1230-yilda Jaloliddinni kim yengdi?", ["Ko'niya va ittifoqchilari", "Gurjilar", "Hind sultoni", "Qoraxitoylar"], "Arzinjon yonida."),
        mcq("Uning xoin vaziri kim edi?", ["Sharofulmulk", "Mahmud Yalavoch", "Nasaviy", "Taynol"], "Dushmanlarga xat yozgan."),
        mcq("Garni jangida u kimni yengdi?", ["Gurjilarni", "Xitoyliklarni", "Arablarni", "Ruslarni"], "1225-yilda."),
        mcq("Jaloliddinning asosiy maqsadi nima edi?", ["Musulmon davlatlarini mo'g'ullarga qarshi birlashtirish", "Hindistonda qolish", "Xalifa bo'lish", "Savdo qilish"], "Lekin ular birlashmadi."),
    ], terms=[
        ("Ittifoqchi", "birga kurashuvchi davlat yoki kishi"),
        ("Qarorgoh", "hukmdor yoki qo'mondon turgan joy"),
    ], dates=[
        ("1224-yil", "Hindistondan Eronga qaytish"),
        ("1225-yil", "Tabriz poytaxt bo'ldi"),
        ("1230-yil", "Arzinjon jangi"),
        ("1231-yil", "Jaloliddinning halok bo'lishi"),
    ], people=[
        ("G'iyosiddin Pirshoh", "Jaloliddinning ukasi"),
        ("Alouddin Qayqubod", "Ko'niya sultoni"),
    ]),
]
