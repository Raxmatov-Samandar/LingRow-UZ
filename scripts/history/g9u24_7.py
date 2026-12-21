"""9-sinf «O'zbekiston tarixi» (2024, yangi nashr) — V bob, 26–30-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Maxdumi A'zam xo'jagon tariqati vakili, sulolaning yiroq ajdodi; darslikdagi yillar savollarda so'ralmaydi.
- 1709-yil — an'anaviy sana; xon unvonini rasman Olimxon davridan (1805 atrofida) qabul qilingan deb
  hisoblaydigan tarixchilar ham bor, shuning uchun Erdona haqidagi fikr «so'nggi izlanishlar» deb berildi.
- «Ushr 1/10, zakot 1/40» — darslikdagidek; xiroj ulushi 1/5–1/3.
"""
from helpers import mcq, tf, topic

CHAPTER = "Minglar hukmronligi davri"

TEXT = {
    26: [
        "## Xonlikning paydo bo'lishi",
        "Ashtarxoniylar zaiflashgach, ming urug'idan Shohruxbiy 1709-yilda Farg'onada mustaqil hokimiyat o'rnatdi. Shu davlat keyin Qo'qon xonligi deb ataldi. Hokimiyatni oqlash uchun minglarni Bobur avlodiga bog'laydigan \"Oltin beshik\" afsonasi yaratilgan. Shohruxbiyning o'g'li Abdurahim Samarqand va Jizzaxni ham vaqtincha egalladi.",
        "## Erdona va Norbo'ta",
        "Abdukarim jung'orlar hujumini qaytardi. Erdona davrida O'sh, O'zgand, Xo'jand va O'ratepa bo'ysundirildi. So'nggi izlanishlarga ko'ra, 1763-yilgi maktubda u xon deb atalgan. Norbo'ta uzoq va nisbatan tinch hukmronlik qildi, xo'jalik rivojlandi.",
        "## Olimxon va Muhammad Alixon",
        "Olimxon qo'shinda qattiq intizom o'rnatdi, imtiyozli yer hujjatlarini tekshirib, soxtalarini aniqladi. Muhammad Alixon davrida Qorategin, Ko'lob va Darvoz bosib olindi. 1842-yilda Buxoro amiri Nasrulla Qo'qonni egalladi, lekin uning noibi og'ir soliqlar solgani uchun ikki oyda quvildi.",
        "## Qipchoqlar hokimiyati",
        "Taxtga Sheralixon chiqdi. 1845-yilda u o'ldirilgach, qipchoq Musulmonqul yosh Xudoyorni xon qilib, amalda davlatni o'zi boshqardi. 1852-yilda qipchoqlar yengildi, Musulmonqul qatl etildi.",
        "## Rossiya xavfi",
        "1853-yilda general Perovskiy Oqmasjid qal'asini oldi, himoyachilarning ko'pi halok bo'ldi. Shundan keyin Qo'qon bilan Rossiya munosabatlari keskinlashdi. Ichki nizolar esa xonlikning qarshilik ko'rsatish kuchini kamaytirdi.",
    ],
    27: [
        "## Markaziy boshqaruv",
        "Davlatni xon boshqargan, oliy idora dargoh deb atalgan. Dastlab bosh vazir Buxorodagidek qushbegi edi. Umarxon davrida bu vazifa mingboshiga o'tdi. U ayni paytda qo'shinga ham qo'mondonlik qilgan, chunki xonlikka uch tomondan xavf bor edi.",
        "## Mansablar",
        "Devonbegi xazina kirim-chiqimini nazorat qilgan. Mehtar unga yordam bergan, shig'ovul elchilarni kutib olgan. Shayxulislom eng yuqori diniy mansab, qozikalon sud ishlari boshlig'i, qozi askar esa harbiylar qozisi bo'lgan.",
        "## Toshkent beklarbegisi",
        "Toshkent poytaxtdan uzoqda edi. Shu sababli 1831-yilda Muhammad Alixon uning hokimiga beklarbegi unvonini berdi. Beklarbegi Turkiston, Chimkent va Avliyoota ustidan ham nazorat qilgan.",
        "## Mahalliy boshqaruv",
        "Viloyatlarni xon tayinlagan hokimlar boshqargan. Ularga sarkor va boturboshi yordam bergan. Viloyatlar sarkorlik, oqsoqollik va aminliklarga bo'lingan. Eng quyi bo'g'in oqsoqollik edi: unga bitta katta yoki bir necha kichik qishloq kirgan.",
        "## Hudud va aholi",
        "Xonlikning o'zagi Farg'ona vodiysi bo'lgan. Olimxon Toshkentni qo'shib oldi, Umarxon dasht tomonga kengaydi. Marg'ilon, Andijon, Namangan, Xo'jand, O'ratepa, Turkiston yirik viloyatlar edi. Qo'qon shahrini xonning o'zi boshqargan, 1850-yillarda u yerda 30 mingga yaqin kishi yashagan. Aholining asosini o'zbeklar tashkil qilgan, tojik, qirg'iz, qoraqalpoq, hind va boshqa xalqlar ham bo'lgan.",
    ],
    28: [
        "## Dehqonchilik",
        "Farg'ona vodiysida don, sabzavot, poliz ekinlari yetishtirilgan, bog'dorchilik rivojlangan. Jo'xori kambag'allarning asosiy ovqati va chorva ozig'i bo'lgan. XIX asrda paxta maydonlari kengaydi. Isfara, Konibodom va Xo'jand o'rigi bilan mashhur edi. Pillachilik uchun ko'plab tut ekilgan.",
        "## Yer egaligi",
        "Yerlar davlat, xususiy va vaqf yerlariga bo'lingan. Xonga qarashli amlok yerlar dehqonlarga ijaraga berilgan, ular hosilning beshdan bir qismini to'lagan. Vaqf yerlaridan tushgan daromad masjid va madrasalarga sarflangan. Xizmati uchun maxsus yorliq bilan yer olganlar ham bo'lgan.",
        "## Yangi ariqlar",
        "XIX asrda sug'orish ishlari keng yo'lga qo'yildi. Shahrixonsoy, Andijonsoy va Yangiariq qazildi. Yangiariq Norindan suv olgan, Umarxon uni 1819-yilda 120 chaqirimgacha uzaytirgan. 1868–1871-yillarda Xudoyorxon davrida qurilgan Ulug'nahr vodiydagi eng katta ariq bo'ldi. Natijada yangi yerlar o'zlashtirildi va qishloqlar paydo bo'ldi.",
        "## Hunarmandchilik",
        "Har bir hunarning o'z mahallasi bo'lgan, mahalla nomi ham ko'pincha shu kasbdan olingan. Marg'ilon shoyisi, Chust va Shahrixon pichoqlari, Qo'qon qog'ozi va yog'och o'ymakorligi dong taratgan. Shoyi matolar elchilar orqali hukmdorlarga sovg'a qilingan.",
        "## Kitob tayyorlash",
        "Qo'lyozma kitoblarni tayyorlash va muqovalash — sahhoflik yuqori darajada edi. Qo'qonda ishlangan nodir kitoblar bugun dunyoning yirik kutubxona va muzeylarida saqlanadi. Bu xonlikdagi madaniy hayot darajasini ham ko'rsatadi.",
    ],
    29: [
        "## Matolar",
        "Qo'qon xonligida paxta, ipak, jun va charmga talab katta edi. To'quvchilar atlas, adras, beqasam, shoyi, chit va bo'z to'qigan. Bu matolar mahalliy aholini ham, qo'shni o'lkalarni ham ta'minlagan. Boy oilalar ipak, oddiy odamlar esa chit va bo'z kiygan.",
        "## Ayollar kiyimi",
        "Ayollar keng ko'ylak ustidan munisak yoki kamzul kiygan. Munisak astarli bo'lib, qish uchun paxta solib qavilgan. Keyinroq uning o'rnini torroq va kaltaroq kamzul egalladi. Kundalik ishda doka ro'mol, bayramda zar ipli ro'mol o'ralgan. Qizlar kashtali yoki iroqi do'ppi kiygan.",
        "## Erkaklar kiyimi",
        "Erkaklar ko'ylak ustidan to'n kiygan. To'n, chakmon, kamzul va boshqa ustki kiyimlarning oldi ochiq bo'lgan. Ularni asosan sokin rangli, yo'l-yo'l matodan tikishgan.",
        "## Bosh kiyim",
        "Salla barcha hududda o'ralgan, uning rangi va o'ralishi kishining yoshi, kelib chiqishi va mavqeini bildirgan. Baland kigiz kulohni darvishlar, pastrog'ini mulla, qozi va mudarrislar kiygan. XIX asrda kuloh o'rnini do'ppi egallay boshladi. Farg'ona, Chust, Toshkent va Namangan do'ppilari bir-biridan farq qilgan.",
        "## Poyabzal",
        "Kundalik poyabzal mahsi va kavush edi. Qishda hamda loy paytida yog'och poshnali kavush kiyilgan. Bichim, rang va bezaklar avloddan avlodga o'tib, milliy qadriyatga aylangan. Bugungi atlas, adras va do'ppilarda ham shu an'analar saqlanib qolgan.",
    ],
    30: [
        "## Ichki savdo",
        "Xonlar savdoni qo'llab-quvvatlab, bozor va karvonsaroylar qurgan. Dehqon va hunarmandlar o'z mahsulotini, chorvadorlar mol va terini bozorga olib chiqqan. Qo'qon eng katta savdo markazi edi. Vodiydan Toshkentga paxta, ipak va quruq meva, Toshkentdan vodiyga esa yiliga 10 mingdan ortiq tuyada don va metall buyumlar kelgan.",
        "## Xitoy bilan savdo",
        "Qo'qonliklar Xitoy mollarini O'rta Osiyoga yetkazishda asosiy vositachi bo'lgan. Xitoydan choy, chinni, ipak, qog'oz va kumush keltirilgan. 1831-yilgi kelishuvdan keyin Koshg'ardagi tashqi savdo Qo'qon nazoratiga o'tdi, bojni ham qo'qonliklar yig'di.",
        "## Boshqa mamlakatlar",
        "Buxoroga yiliga 1000 tuyada ipak jo'natilgan. Hindistonga ipak, quritilgan meva va echki momig'i ketgan, u yerdan ziravor, dori giyohlar, choy va kashmir ro'mollari kelgan. Rossiya, Eron va Afg'oniston bilan ham savdo qilingan. Qo'qon qog'ozi Buxoroda yaxshi sotilgan.",
        "## Soliqlar",
        "Asosiy soliqlar xiroj, tanobona va zakot edi. Xiroj don va paxta hosilining beshdan bir qismidan uchdan bir qismigacha bo'lgan. Bog' va polizdan pul bilan tanobona, mol-mulkdan qirqdan bir ulushda zakot olingan.",
        "## Soliqchilar",
        "Soliqni sarkor, amlokdor va mirzolar yig'gan, oqsoqol va miroblar yordam bergan. Kirim-chiqim maxsus daftarlarga yozilgan. Asosiy soliqlardan tashqari, turli xizmatlar uchun qo'shimcha yig'imlar ham bo'lgan. Og'ir soliqlar bir necha bor qo'zg'olonga sabab bo'lgan.",
    ],
}

TOPICS = [
    topic(26, "Minglar hukmronligi davrida siyosat", TEXT[26], [
        tf("Qo'qon xonligiga ming urug'idan Shohruxbiy asos solgan.", "T", "Bu voqea 1709-yil bilan belgilanadi."),
        tf("\"Oltin beshik\" afsonasi minglarni Chingizxonga bog'laydi.", "F", "Afsona ularni Boburga bog'laydi."),
        tf("Musulmonqul qipchoqlar yetakchisi bo'lgan.", "T", "U yosh Xudoyorxon nomidan davlatni boshqargan."),
        tf("Shohruxbiy Oqmasjidda qal'a qurdirgan.", "N", "Matnda bu haqda aytilmagan."),
        mcq("Olimxon nimani tekshirtirdi?", ["Imtiyozli yer hujjatlarini", "Kitoblarning qo'lyozmalarini", "Elchilarning maktublarini", "Madrasa darslarini"], "Soxta hujjatlar xazina daromadini kamaytirgan."),
        mcq("Oqmasjidni 1853-yilda kim egalladi?", ["Perovskiy", "Bekovich-Cherkasskiy", "Nasrulla", "Musulmonqul"], "Shundan so'ng Qo'qon–Rossiya munosabatlari keskinlashdi."),
        mcq("Buxoro noibi Qo'qondan nega quvildi?", ["Og'ir soliqlar solgani uchun", "Eronga ketgani uchun", "Madrasalarni yopgani uchun", "Ruslar bilan savdo qilgani uchun"], "U shaharni ikki oy boshqargan."),
        mcq("Qorategin, Ko'lob va Darvoz qaysi xon davrida qo'shib olingan?", ["Muhammad Alixon", "Norbo'ta", "Erdona", "Sheralixon"], "Bu xonlikning eng katta kengaygan davri edi."),
    ], terms=[("Minglar", "Qo'qon xonligini boshqargan o'zbek urug'i va sulolasi"), ("Mingboshi", "Qo'qonda bosh vazir va lashkarboshi")],
       dates=[("1709-yil", "Shohruxbiy hokimiyati"), ("1842-yil", "Nasrulla Qo'qonni egalladi"), ("1853-yil", "Oqmasjidning olinishi")],
       people=[("Shohruxbiy", "minglar sulolasi asoschisi"), ("Olimxon", "harbiy islohot o'tkazgan xon"), ("Musulmonqul", "qipchoqlar yetakchisi, mingboshi")]),
    topic(27, "Qo'qon xonligida davlat boshqaruvi", TEXT[27], [
        tf("Mingboshi ham bosh vazir, ham lashkarboshi bo'lgan.", "T", "Bu tartib Umarxon davrida joriy qilingan."),
        tf("Viloyat hokimlarini xalq saylagan.", "F", "Ularni xon tayinlagan."),
        tf("Beklarbegi unvoni Toshkent hokimiga berilgan.", "T", "Uni 1831-yilda Muhammad Alixon joriy qilgan."),
        tf("Shig'ovul besh tilni bilgan.", "N", "Matnda uning til bilishi haqida so'z yo'q."),
        mcq("Elchilarni kim kutib olgan?", ["Shig'ovul", "Devonbegi", "Mirob", "Qozikalon"], "U elchilarni joylashtirgan ham."),
        mcq("Qo'qon xonligida eng quyi ma'muriy bo'g'in qaysi?", ["Oqsoqollik", "Viloyat", "Beklarbegilik", "Dargoh"], "Unga bir yoki bir necha qishloq kirgan."),
        mcq("Toshkentni xonlikka kim qo'shib oldi?", ["Olimxon", "Shohruxbiy", "Xudoyorxon", "Erdona"], "Shundan keyin xonlik ancha kengaydi."),
        mcq("Devonbegi nimaga javob bergan?", ["Xazina kirim-chiqimiga", "Harbiy sudga", "Masjidlar qurilishiga", "Ovga"], "Kirim-chiqim maxsus daftarlarga yozilgan."),
    ], terms=[("Dargoh", "xonlikning oliy boshqaruv idorasi"), ("Shig'ovul", "elchilarni kutib oluvchi mansabdor"), ("Beklarbegi", "Toshkent hokimining yuqori unvoni")],
       dates=[("1831-yil", "beklarbegi unvoni joriy etildi")],
       people=[("Umarxon", "mingboshi lavozimini kuchaytirgan xon"), ("Muhammad Alixon", "beklarbegi unvonini joriy qilgan xon")]),
    topic(28, "Qo'qon xonligida ijtimoiy-iqtisodiy hayot", TEXT[28], [
        tf("Ulug'nahr Farg'ona vodiysidagi eng katta ariq bo'lgan.", "T", "U 1868–1871-yillarda qurilgan."),
        tf("Amlok yerlari madrasalarga qarashli edi.", "F", "Amlok xonga qarashli yer, madrasalarniki esa vaqf."),
        tf("Ayrim mahallalar hunar nomi bilan atalgan.", "T", "Nom aholining kasbini ko'rsatgan."),
        tf("Chust pichoqlari Londonda sotilgan.", "N", "Matnda bu haqda ma'lumot yo'q."),
        mcq("Ipak matolari bilan ayniqsa mashhur shahar qaysi?", ["Marg'ilon", "Chust", "Isfara", "O'ratepa"], "Chust esa pichoqlari bilan tanilgan."),
        mcq("Amlok yerini ijaraga olgan dehqon qancha soliq to'lagan?", ["Hosilning 1/5 qismini", "Hosilning yarmini", "Hosilning 1/40 qismini", "Hech narsa"], "Soliq xazinaga tushgan."),
        mcq("Yangiariq qaysi daryodan suv olgan?", ["Norindan", "Zarafshondan", "Amudaryodan", "Chirchiqdan"], "U Namangan tomondagi yerlarni sug'organ."),
        mcq("Sahhoflik nima?", ["Qo'lyozma kitob tayyorlash", "Pichoq yasash", "Ipak to'qish", "Ariq qazish"], "Qo'qon kitoblari hozir ham muzeylarda bor."),
    ], terms=[("Amlok", "xon ixtiyoridagi davlat yeri"), ("Sahhof", "kitob tayyorlovchi va muqovalovchi usta"), ("Chaqirim", "taxminan 1 kilometrlik masofa o'lchovi")],
       dates=[("1819-yil", "Yangiariq uzaytirildi"), ("1868–1871", "Ulug'nahr qurilishi")],
       people=[("Xudoyorxon", "Ulug'nahr qurilgan davrdagi xon")]),
    topic(29, "Qo'qon xonligida kiyinish madaniyati", TEXT[29], [
        tf("Sallaning o'ralishi kishining mavqeini bildirishi mumkin edi.", "T", "Yoshi va kelib chiqishi ham bilingan."),
        tf("Baland kulohni qozilar kiygan.", "F", "Baland kulohni darvishlar, pastrog'ini qozi va mullalar kiygan."),
        tf("Qishki munisaklar paxta solib qavilgan.", "T", "Munisak astarli ustki kiyim edi."),
        tf("Atlas birinchi marta Qo'qonda to'qilgan.", "N", "Matnda atlasning qayerda paydo bo'lgani aytilmagan."),
        mcq("Munisak o'rnini keyin nima egalladi?", ["Kamzul", "Chakmon", "Kuloh", "Yaxtak"], "Kamzul torroq va kaltaroq bo'lgan."),
        mcq("Ayollar kundalik ishda nima o'ragan?", ["Doka ro'mol", "Zar ro'mol", "Salla", "Qalpoq"], "Zar ro'mol bayramda o'ralgan."),
        mcq("XIX asrda kuloh o'rnini nima egallay boshladi?", ["Do'ppi", "Telpak", "Dubulg'a", "Shlyapa"], "Salla do'ppi ustidan o'raladigan bo'ldi."),
        mcq("Yog'och poshnali kavush qachon kiyilgan?", ["Qishda va loyda", "Faqat to'yda", "Yozgi issiqda", "Faqat uyda"], "U oyoqni namdan saqlagan."),
    ], terms=[("Munisak", "ayollarning astarli ustki kiyimi"), ("Kuloh", "konus shaklidagi kigiz bosh kiyim"), ("Beqasam", "yo'l-yo'l yarimipak mato")]),
    topic(30, "Ichki va tashqi savdo. Soliq tizimi", TEXT[30], [
        tf("Qo'qon savdogarlari Xitoy mollarini O'rta Osiyoga yetkazgan.", "T", "Ular asosiy vositachi edi."),
        tf("Tanobona g'alla bilan to'langan.", "F", "Tanobona bog' va polizdan pul bilan olingan."),
        tf("Zakot mol-mulkning qirqdan bir qismini tashkil qilgan.", "T", "Bu 2,5 foizga teng."),
        tf("Qo'qonda choy yetishtirilgan.", "N", "Matnda faqat choy keltirilgani aytiladi."),
        mcq("Koshg'ardagi tashqi savdo qaysi kelishuvdan keyin Qo'qon nazoratiga o'tdi?", ["1831-yilgi", "1709-yilgi", "1853-yilgi", "1868-yilgi"], "Kelishuv Pekin bilan tuzilgan."),
        mcq("Don va paxta hosilidan olingan yer solig'i qaysi?", ["Xiroj", "Zakot", "Tanobona", "Yasoq"], "U hosilning 1/5–1/3 qismi bo'lgan."),
        mcq("Hindistondan nima keltirilgan?", ["Ziravor va kashmir ro'mollari", "G'alla va cho'yan", "Qorako'l terilari", "Qovun qoqisi"], "Hindistonga esa ipak va quruq meva yuborilgan."),
        mcq("Toshkentdan vodiyga asosan nima kelgan?", ["Don va metall buyumlar", "Ipak va qog'oz", "O'rik va tut", "Chinni va choy"], "Yiliga 10 mingdan ortiq tuya yuk tashigan."),
    ], terms=[("Xiroj", "hosildan olinadigan yer solig'i"), ("Tanobona", "bog' va polizdan pul bilan olinadigan soliq"), ("Boj", "chegarada tovar uchun to'lanadigan yig'im")],
       dates=[("1831-yil", "Qo'qon–Pekin kelishuvi")],
       people=[("Muhammad Alixon", "choy savdosini nazoratga olgan xon")]),
]
