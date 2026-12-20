"""7-sinf «O'zbekiston tarixi» (2017) — V bob, 35–38-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xalil Sulton yengilgan joy — Samarqand yaqinidagi Sheroz qishlog'i (Erondagi Sheroz shahri emas).
- Abdullatif taxtda olti oydan ko'proq turgan, 1450-yil may oyida o'ldirilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. Amir Temur va temuriylar davri tarixi"

TEXT = {
    35: [
        "## Nega saltanat parchalandi?",
        "Temur 1405-yilda vafot etdi. U tuzgan davlat juda katta edi. Unda turli xalqlar yashagan, shaharlar bir-biridan uzoq bo'lgan. Uni bitta markazdan boshqarish qiyin edi. Buning ustiga shahzodalar taxt talasha boshladi.",
        "## Xalil Sulton",
        "Temur vorisi qilib nabirasi Pirmuhammadni tanlagan edi. Ammo u uzoqda, Afg'oniston tomonda edi. Boshqa nabirasi Xalil Sulton 1405-yil 18-martda Samarqandni egallab oldi. U xazinani amirlarga tarqatib, ularni o'z tomoniga og'dirdi. Shunga qaramay, ko'p hokimlar uni tan olmadi.",
        "## Ichki urush",
        "Turkiston va Farg'ona amirlari isyon ko'tardi. Pirmuhammad ham taxt uchun kurashdi. 1407-yilda uni o'z vaziri Pir Ali Toz o'ldirdi. 1408-yilda Temurning o'g'li Mironshoh turkman boshlig'i Qora Yusuf bilan jangda halok bo'ldi. Ozarbayjon va Iroq qo'ldan ketdi. 1409-yilda amir Xudoydot Samarqand yaqinida Xalil Sultonni yengib, asir oldi.",
        "## Shohrux",
        "Temurning kenja o'g'li Shohrux Xurosonda edi. U 1409-yil aprelda Amudaryodan o'tib, Samarqandga keldi. Urushdan charchagan xalq uni qo'lladi. Shohrux isyonchilarni quvib, tinchlik o'rnatdi.",
        "## Ikki poytaxt",
        "Shohrux Hirotga qaytdi va uni poytaxt qildi. Movarounnahrni o'g'li Ulug'bekka topshirdi. Shunday qilib, davlat ikki qismdan iborat bo'ldi. Amudaryoning janubi Hirotdan, shimoli Samarqanddan boshqarildi. Oliy hukmdor Shohrux edi. Uning uzoq hukmronligi yurtga nisbatan tinch va osoyishta hayot olib keldi. Hirot ham yirik madaniyat markaziga aylandi.",
    ],
    36: [
        "## Yosh hukmdor",
        "Mirzo Ulug'bek 1394-yilda tug'ilgan. 1409-yilda otasi uni Movarounnahr hokimi qildi. U hali o'n besh yoshda edi. 1410-yilda isyonchi Shayx Nuriddin uni yengdi. Shohrux yetib kelib, isyonni bostirdi. 1412-yildan Ulug'bek mamlakatni o'zi boshqara boshladi.",
        "## Yurishlari",
        "U Farg'ona va Koshg'arni oldi. 1425-yilda Mo'g'ulistonga yurish qilib, Issiqko'l yaqinida yengdi. Bu g'alaba haqida Jizzax yaqinidagi Ilono'tti darasida qoyaga yozuv o'yilgan. U yerdan olib kelingan nefrit tosh Temur qabriga qo'yildi. Dashti Qipchoqqa yurishi esa muvaffaqiyatsiz chiqdi.",
        "## Taxt kurashi",
        "1447-yilda Shohrux vafot etdi. Shahzodalar yana taxt talashdi. 1448-yilda Ulug'bek o'g'li Abdullatif bilan birga Tarnob jangida g'alaba qozondi va Hirotni oldi. Ammo Abdullatif otasidan xafa edi. G'alaba xatida uning nomi ukasidan keyin yozilgan, Hirotdagi xazinasi ham olingan edi.",
        "## Fojia",
        "Abdullatif Balxda qo'shin to'pladi va otasiga qarshi yurdi. Shu paytda Dashti Qipchoqdan Abulxayrxon ham hujum qilgan edi. 1449-yil kuzida Samarqand yaqinida Ulug'bek yengildi. Uni shaharga kiritishmadi. U taslim bo'lishga majbur bo'ldi. Abdullatif yashirin fatvo chiqartirib, otasini o'ldirtirdi. Ulug'bek 55 yoshda edi.",
        "## Merosi",
        "Ulug'bek qirq yil hukmronlik qildi. U yurt birligini saqlashga harakat qildi. Madrasalar qurdirdi, olimlarni yig'di va o'zi ham buyuk olim bo'ldi. Xalq uni asosan ma'rifatli hukmdor sifatida eslaydi.",
    ],
    37: [
        "## Padarkush",
        "Abdullatif ukasi Abdulazizni ham o'ldirtirdi. Xalq uni \"padarkush\" — otasining qotili deb la'natladi. U yarim yildan ko'proq taxtda turdi va fitna bilan o'ldirildi. Keyin Samarqandda Mirzo Abdullo, Buxoroda Abu Said hokim bo'ldi.",
        "## Abu Said",
        "1451-yilda Abu Said Dashti Qipchoq xoni Abulxayrxon yordamida Samarqandni egalladi. 1457-yilda Hirotni ham oldi. U ikkala qismni birlashtira oldi, lekin tarqoqlikni to'xtata olmadi. 1469-yilda turkmanlar bilan jangda halok bo'ldi.",
        "## Yana bo'linish",
        "1469-yil martda Husayn Boyqaro Hirotga kirdi va Xuroson hukmdori bo'ldi. Movarounnahrda Abu Saidning o'g'illari Sulton Ahmad, keyin Sulton Mahmud hukmronlik qildi. Shahzodalar doim o'zaro urushgan. Mashhur din arbobi Xoja Ahror bir necha marta ularni yarashtirgan.",
        "## Husayn Boyqaro va Navoiy",
        "Husayn Boyqaro qariyb qirq yil hukmronlik qildi. Uning davrida Hirotda ilm va san'at gulladi. Bolalikdagi do'sti Alisher Navoiy (1441–1501) avval muhrdor, keyin vazir bo'ldi. Navoiy shaharni obod qilish, xalqni zulmdan himoya qilish uchun ko'p ish qildi.",
        "## Inqiroz",
        "Saroyda fitnalar ko'paydi. Og'ir soliqlardan xalq qo'zg'oldi. Sultonning o'g'illari Badiuzzamon va Muzaffar Mirzo otasiga qarshi chiqdi. Navoiy saroydan uzoqlashtirildi. Ichki urushlar davlatni zaiflashtirdi. Dashti Qipchoqdagi ko'chmanchi o'zbeklar esa kuchayib borardi. Tez orada temuriylar hokimiyatini Shayboniyxon tugatdi.",
    ],
    38: [
        "## Hunarmandchilik",
        "Temuriylar davrida shaharlar o'sdi. Har bir hunarning o'z mahallasi bo'lgan: zargarlar, misgarlar, ko'nchilar, kulollar. Samarqand qog'ozi juda sifatli edi va chet ellarga sotilgan. Ustalar tosh va yog'ochga nafis naqsh o'ygan. Go'ri Amirdagi nefrit qabrtosh va o'yma eshiklar shundan dalolat beradi.",
        "## Savdo va pul",
        "Temuriylar Xitoy, Hindiston, Eron va Rus yerlari bilan savdo qilgan. 1428-yilda Ulug'bek pul islohoti o'tkazdi. U yengil mis chaqalarni bekor qildi va yangi og'irroq fuluslar chiqardi. Xalq ularni \"fulusi adliya\" — \"adolatli chaqa\" deb atagan. Mayda savdo osonlashdi. Chetdan kelgan moldan \"tamg'a\" boji olingan.",
        "## Dehqonchilik",
        "Dashtlarda yangi kanallar qazildi. Tashlandiq yerni obod qilgan kishi bir-ikki yil soliqdan ozod qilingan. Bu odamlarni yangi yer ochishga qiziqtirgan. Chorvachilik ham muhim edi.",
        "## Yer egaligi",
        "Yer to'rt turga bo'lingan: davlat yeri, xususiy mulk, vaqf va jamoa yerlari. Xizmat qilganlarga suyurg'ol yerlari berilgan. Ba'zi amaldorlar tarxonlik yorlig'ini olgan. Tarxonlar hamma soliqdan ozod bo'lgan. Vaqf daromadi madrasa, shifoxona va musofirxonalarga sarflangan.",
        "## Soliqlar",
        "Asosiy soliq xiroj edi. Sug'oriladigan yerdan hosilning uchdan biri olingan. Yomg'irga qaragan lalmi yerdan esa kamroq — oltidan yoki sakkizdan bir qismi yig'ilgan. Chorvadan qirqdan bir zakot olingan. Odamlar begorga ham chiqqan. Begor — saroy, yo'l yoki kanal qurilishida tekin ishlash. Ishchi asbob va ovqatini o'zi olib kelgan.",
    ],
}

TOPICS = [
    topic(35, "Temuriylar davridagi siyosiy jarayonlar", TEXT[35], [
        tf("Temur vorisi qilib Pirmuhammadni tanlagan.", "T", "U Temurning nabirasi edi."),
        tf("Xalil Sulton taxtni qonuniy olgan.", "F", "U Samarqandni o'zboshimcha egallagan."),
        tf("Shohrux Hirotni poytaxt qildi.", "T", "Samarqandni Ulug'bek boshqardi."),
        tf("Mironshoh Anqara jangida halok bo'ldi.", "F", "U 1408-yilda Qora Yusuf bilan jangda o'ldi."),
        mcq("Xalil Sultonni 1409-yilda kim asir oldi?", ["Amir Xudoydot", "Klavixo", "Abulxayrxon", "Boyazid"], "Samarqand yaqinidagi jangda."),
        mcq("Xalq nega Shohruxni qo'lladi?", ["Urushlardan charchagani uchun", "U pul tarqatgani uchun", "U xalifa bo'lgani uchun", "Boshqa shahzoda yo'qligi uchun"], "Besh yil ichki urush bo'lgan."),
        mcq("Movarounnahr kimga topshirildi?", ["Ulug'bekka", "Boysung'urga", "Navoiyga", "Abu Saidga"], "U Shohruxning o'g'li."),
        mcq("Pirmuhammadni kim o'ldirdi?", ["Vaziri Pir Ali Toz", "Shohrux", "Mironshoh", "Ulug'bek"], "1407-yilda."),
    ], terms=[
        ("Valiahd", "taxt vorisi"),
        ("Muxolafat", "hokimiyatga qarshi kuchlar"),
    ], dates=[
        ("1405-yil 18-mart", "Xalil Sulton Samarqandni oldi"),
        ("1407-yil", "Pirmuhammad o'ldirildi"),
        ("1409-yil", "Shohrux Samarqandni egalladi"),
    ], people=[
        ("Xalil Sulton", "Mironshohning o'g'li"),
        ("Shohrux", "Temurning o'g'li, Hirot hukmdori"),
        ("Pirmuhammad", "Temur tanlagan voris"),
    ]),

    topic(36, "Mirzo Ulug'bek hukmronligi davrida Movarounnahr", TEXT[36], [
        tf("Ulug'bek 15 yoshida hokim bo'lgan.", "T", "1409-yilda."),
        tf("Ulug'bekni Abulxayrxon o'ldirgan.", "F", "Uni o'g'li Abdullatif o'ldirtirgan."),
        tf("1425-yilgi g'alaba haqida qoyaga yozuv o'yilgan.", "T", "Ilono'tti darasida."),
        tf("Ulug'bek fanga qiziqmagan.", "F", "U buyuk olim bo'lgan."),
        mcq("Tarnob jangi qachon bo'ldi?", ["1448-yil", "1409-yil", "1425-yil", "1469-yil"], "Ulug'bek Hirotni oldi."),
        mcq("Mo'g'ulistondan qanday tosh olib kelindi?", ["Nefrit", "Marmar", "Olmos", "Granit"], "Temur qabriga qo'yilgan."),
        mcq("Abdullatifning norozilik sababi qaysi?", ["Xazinasi olindi va nomi keyin yozildi", "Uni o'qishga yubordi", "Uni Xitoyga yubordi", "Unga qo'shin bermadi"], "U shuhrat va boylikka o'ch edi."),
        mcq("Ulug'bek necha yil hukmronlik qildi?", ["40", "10", "25", "60"], "1409–1449-yillar."),
    ], terms=[
        ("Fatvo", "din olimlarining rasmiy hukmi"),
        ("Zafarnoma", "g'alaba haqidagi yozuv"),
    ], dates=[
        ("1409-yil", "Ulug'bek Movarounnahr hokimi"),
        ("1425-yil", "Mo'g'ulistonga yurish"),
        ("1448-yil", "Tarnob jangi"),
        ("1449-yil", "Ulug'bekning o'ldirilishi"),
    ], people=[
        ("Mirzo Ulug'bek", "hukmdor va astronom (1394–1449)"),
        ("Abdullatif", "Ulug'bekning o'g'li, padarkush"),
    ]),

    topic(37, "Temuriylar saltanatining inqirozga yuz tutishi", TEXT[37], [
        tf("\"Padarkush\" — otasini o'ldirgan odam.", "T", "Abdullatifni shunday atashgan."),
        tf("Navoiy Husayn Boyqaroning dushmani edi.", "F", "Ular bolalikdan do'st bo'lgan."),
        tf("Abu Said 1457-yilda Hirotni oldi.", "T", "Ikki qism vaqtincha birlashdi."),
        tf("Xoja Ahror shahzodalarni urushga undagan.", "F", "U ularni yarashtirgan."),
        mcq("Abu Saidga Samarqandni olishda kim yordam berdi?", ["Abulxayrxon", "Husayn Boyqaro", "Navoiy", "Qora Yusuf"], "1451-yilda."),
        mcq("Husayn Boyqaro poytaxti qaysi shahar?", ["Hirot", "Samarqand", "Balx", "Buxoro"], "1469-yildan."),
        mcq("Navoiy avval qaysi lavozimda ishlagan?", ["Muhrdor", "Sarkarda", "Elchi", "Qozi"], "Keyin vazir bo'lgan."),
        mcq("Temuriylar inqiroziga asosiy sabab nima?", ["Ichki urush va tarqoqlik", "Zilzila", "Savdo ko'payishi", "Kitob kamligi"], "Shahzodalar doim taxt talashgan."),
    ], terms=[
        ("Padarkush", "ota qotili"),
        ("Muhrdor", "hukmdor muhrini saqlovchi amaldor"),
        ("Fitna", "yashirin til biriktirish"),
    ], dates=[
        ("1451-yil", "Abu Said Samarqandni oldi"),
        ("1457-yil", "Abu Said Hirotni oldi"),
        ("1469-yil", "Husayn Boyqaro Hirot taxtida"),
    ], people=[
        ("Abu Said", "temuriylar sultoni"),
        ("Husayn Boyqaro", "Xuroson hukmdori"),
        ("Alisher Navoiy", "shoir va davlat arbobi"),
        ("Xoja Ahror", "Naqshbandiya peshvosi"),
    ]),

    topic(38, "Ijtimoiy-iqtisodiy taraqqiyot va bunyodkorlik", TEXT[38], [
        tf("Ulug'bek pul islohotini 1428-yilda o'tkazgan.", "T", "Yangi mis fuluslar chiqarilgan."),
        tf("Tarxonlar eng ko'p soliq to'lagan.", "F", "Ular soliqdan ozod bo'lgan."),
        tf("Lalmi yerdan kamroq soliq olingan.", "T", "U yerda hosil yomg'irga bog'liq."),
        tf("Begor uchun katta maosh berilgan.", "F", "Begor tekin ish edi."),
        mcq("\"Fulusi adliya\" nima?", ["\"Adolatli chaqa\"", "Yer solig'i", "Madrasa", "Harbiy unvon"], "Ulug'bek chiqargan mis pul."),
        mcq("Tamg'a nima?", ["Savdo boji", "Yer turi", "Jon solig'i", "Qog'oz turi"], "Savdogarlardan olingan."),
        mcq("Yangi yer ochgan odamga qanday yengillik berilgan?", ["1–2 yil soliqdan ozod", "Tekin ot", "Hokimlik", "Oltin"], "Yer ochishni rag'batlantirgan."),
        mcq("Sug'oriladigan yerdan qancha xiroj olingan?", ["Uchdan bir", "O'ndan bir", "Qirqdan bir", "Yarmi"], "Suv ta'minoti yaxshi edi."),
    ], terms=[
        ("Fulus", "mis chaqa"),
        ("Tamg'a", "savdo boji"),
        ("Tarxon", "soliqdan ozod qilingan mulkdor"),
        ("Begor", "majburiy tekin ish"),
        ("Lalmi yer", "yomg'ir suvi bilan ekiladigan yer"),
    ], dates=[("1428-yil", "Ulug'bek pul islohoti")]),
]
