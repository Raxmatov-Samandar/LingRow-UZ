"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — I bo'lim, 1–5-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Odamzot rivojidagi turlar bir-biriga to'g'ri chiziqda o'tmagan: neandertallar kromanyonlar bilan bir davrda ham yashagan.
- Bronza asosan mis va qalay qotishmasi (darslikda qo'rg'oshin va rux ham teng sanalgan).
"""
from helpers import mcq, tf, topic

CHAPTER = "I bo'lim. Eng qadimgi tuzum"

TEXT = {
    1: [
        "## O'tmishni kim o'rganadi?",
        "Qadimgi tarixni turli olimlar birga tiklaydi. Arxeolog yer ostidan eski manzilgohlarni qazib ochadi. Antropolog suyaklarga qarab odamning qiyofasini aniqlaydi. Etnograf esa xalqlarning qadimdan qolgan urf-odatlarini o'rganadi.",
        "## Moddiy manbalar",
        "Inson qo'li bilan yasalgan har bir buyum moddiy manba bo'la oladi. Bularga mehnat qurollari, sopol idishlar, qurol-yarog' va taqinchoqlar kiradi. O'lkamizning eng eski davrlarini asosan shunday topilmalar orqali bilamiz.",
        "## Yozma manbalar",
        "O'rta Osiyo haqidagi eng qadimgi yozma manba — \"Avesto\". Unda Baqtriya, So'g'd va Xorazm tilga olinadi. Bu yurtlar Erondagi Behistun qoyasi yozuvlarida ham bor. Ularni shoh Doro I o'ydirgan. Yunon olimlari Gerodot va Strabon, rimlik Kvint Kursiy Ruf ham aholimiz haqida yozgan.",
        "## Yurtimizning o'rni",
        "O'zbekiston daryo vodiylari va iliq iqlimi tufayli qadimdan obod bo'lgan. Keyinchalik uning shaharlari orqali Buyuk Ipak yo'li o'tgan. Arxeologlar bu yerdan Hindiston, Eron va Mesopotamiya ustalari yasagan buyumlarni topgan.",
        "## Davrlarga bo'lish",
        "Tarix ibtidoiy jamoa tuzumidan boshlanadi. Avval odamlar to'da bo'lib, keyin urug' bo'lib yashagan. Olimlar tosh davrini paleolit, mezolit va neolitga ajratadi. Undan keyin mis-tosh davri — eneolit keladi. Urug'da oldin ona yetakchi bo'lgan (matriarxat), so'ng yetakchilik otaga o'tgan (patriarxat).",
    ],
    2: [
        "## Ilk odamlar",
        "Eng qadimgi odamlar tik yurgan va oddiy tosh qurol yasay olgan. Shu ikki belgi ularni hayvonlardan ajratadi. Suyaklari Afrika, Osiyo va Yevropadan topilgan. Masalan, pitekantrop Yava orolida, sinantrop Xitoyda yashagan. Hozirgi qiyofadagi odam kromanyon deb ataladi.",
        "## Muzlik davri",
        "Iliq paytda odamlar buloq va daryo yonidagi tepaliklarda yashardi. Keyin Buyuk muzlik davri boshlandi. Sovuq ularni yangi sharoitga moslashishga majbur qildi.",
        "## Mashg'ulotlari",
        "Odamlar ov qilgan, ildiz va mevalar tergan. Ular tabiatdagi tayyor narsani olgani uchun bu o'zlashtiruvchi xo'jalik deyiladi. O'rta Osiyodagi eng eski tosh qurollar Selungur va Ko'lbuloq makonlaridan topilgan. Bir tomoni o'tkirlangan qo'pol tosh chopper deyiladi.",
        "## Teshiktosh g'ori",
        "Boysun tog'laridagi bu g'or dunyoga mashhur. U yerda 8–9 yoshli neandertal bolaning qabri topilgan. Atrofiga tog' echkisi shoxlari qadalgan edi. Demak, odamlar o'limni tasodif deb bilmagan, marosim o'tkazgan.",
        "## Ilk e'tiqod va san'at",
        "Odamlar yashin va zilzila sababini bilmay, tabiat kuchlariga sig'ingan. Totemizm — hayvon yoki o'simlikni qarindosh deb bilish. Animizm — ruhlarga ishonish. Fetishizm — buyumlarning sehrli kuchiga ishonish. Altamira, Lasko va Kapova g'orlarida qadimgi ov rasmlari saqlangan. Odamlar ular ovga omad keltiradi deb o'ylagan.",
    ],
    3: [
        "## So'nggi paleolit",
        "Miloddan avvalgi 40–12-ming yilliklarda kromanyon odami yashagan. U toshdan kesadigan va arralaydigan qurollar yasadi. Munchoq va uzuk taqdi, hayvon terisidan kiyim tikdi. Yog'ochni ishqalab yoki chaqmoqtoshni urib, o'zi olov chiqarishni o'rgandi.",
        "## Urug' va qabila",
        "Qarindoshlar bir joyda yashab, birga ishlagan. Bunday jamoa urug' deyiladi. Yonma-yon yashagan bir necha urug' qabilani tashkil qilgan. Odamlar o'zlariga turar joy ham qura boshladi.",
        "## Mezolit: o'q-yoy va it",
        "Miloddan avvalgi 12–7-ming yilliklarda muzlik davri tugab, havo iliqlashdi. Odam o'q-yoy ixtiro qildi va tez yuguradigan hayvonlarni ovlay oldi. It qo'lga o'rgatildi. Ovda tirik tutilgan qo'zi va uloqlarni boqa boshladilar. Yurtimizda bu davrga oid Obishir, Qo'shilish va Machay makonlari bor. Zarautsoy darasida esa qoyatosh rasmlari topilgan.",
        "## Neolit: yangi xo'jalik",
        "O'rta Osiyoda neolit miloddan avvalgi 6–4-ming yilliklarga to'g'ri keladi. Odamlar dehqonchilik va chorvachilikka o'tdi. Endi ular ovqatni o'zlari yetishtirardi. Shuning uchun bu ishlab chiqaruvchi xo'jalik deyiladi.",
        "## Muhim ixtirolar",
        "Odamlar toshni silliqlash va teshishni o'rgandi. Loydan idish yasab, olovda pishirdi. Jun va toladan mato to'qidi. Mayda tosh qurollar mikrolit deyiladi. Odamlar o'troq yashab, paxsadan uy qurdi.",
    ],
    4: [
        "## Mis-tosh davri",
        "Neolit oxirida odamlar misni eritishni o'rgandi. Mis va tosh qurollar birga ishlatilgan davr eneolit deyiladi. U miloddan avvalgi IV ming yillikdan III ming yillik o'rtalarigacha davom etgan. Shu paytda Sharqda birinchi shaharlar paydo bo'ldi. O'rta Osiyo janubida dalalar kanal orqali sug'orila boshladi.",
        "## Bronza",
        "Mis yumshoq metall. Unga qalay qo'shilsa, ancha qattiq bronza hosil bo'ladi. Bronzadan qurol, o'roq va taqinchoqlar yasaldi. Yerga yaxshiroq ishlov berilib, ortiqcha hosil paydo bo'ldi. Chorvachilik asta-sekin dehqonchilikdan ajraldi.",
        "## Patriarxat",
        "Omoch bilan yer haydash va mol boqish og'ir mehnat edi. Bu ishlarni erkaklar bajardi va oilada ularning mavqeyi oshdi. Qarindoshlik ota tomondan hisoblana boshladi. Bir necha avlod birga yashaydigan oila patriarxal oila deyiladi.",
        "## Zamonbobo va Sopollitepa",
        "Zamonbobo makoni Buxoro yaqinida, Zarafshon havzasida topilgan. Sopollitepa esa Surxondaryoda joylashgan. U yerdan xom g'ishtli uylar, ustaxona qoldiqlari, bug'doy va arpa donlari chiqqan.",
        "## Jarqo'ton",
        "Surxondaryodagi Jarqo'tonda ilk shahar belgilari ko'rinadi. Unda qal'a, hunarmandlar mahallasi va ibodatxona bo'lgan. Bronza davrida kulolchilik charxi va g'ildirak ham ixtiro qilindi. Shu tufayli birinchi aravalar paydo bo'ldi va yuk tashish osonlashdi.",
    ],
    5: [
        "## Temirning siri",
        "Odamlar temirni mis va bronzadan ancha keyin o'zlashtirdi. Buning sababi shundaki, temir juda yuqori haroratda — taxminan 1500 darajada eriydi. Lekin undan yasalgan qurol mustahkamroq bo'ladi.",
        "## Kim birinchi bo'ldi?",
        "Temirdan birinchi bo'lib Kichik Osiyodagi xettlar keng foydalangan. Bu miloddan avvalgi XIV–XIII asrlarda bo'lgan. Dastlab temir juda qimmat edi, undan taqinchoq yasashgan. Fir'avn Tutanxamon maqbarasidan ham temir buyum topilgan.",
        "## O'rta Osiyoda temir",
        "Bizning o'lkada birinchi temir qurollar miloddan avvalgi IX–VIII asrlarga oid. Temir bolta va omoch bilan katta yerlarni ochish mumkin bo'ldi. Mehnat unumi oshdi, dehqonchilik tez rivojlandi.",
        "## Harbiy demokratiya",
        "Qabilalar yer va boylik uchun tez-tez urishardi. Himoyalanish uchun ular ittifoq tuzdi. Ittifoqqa saylangan harbiy sardor boshchilik qildi. Bunday boshqaruv harbiy demokratiya deyiladi. U davlat paydo bo'lishidan oldingi bosqich edi. Aholi kohinlar, jangchilar, dehqonlar va hunarmandlarga bo'lindi.",
        "## \"Avesto\" nima deydi?",
        "\"Avesto\"da o'sha davr jamiyati tasvirlangan. Katta oila \"nmana\" deb atalgan. Bir necha oila \"vis\" — urug' jamoasini tuzgan. Qo'shnilar jamoasi \"varzana\" edi. Qabila \"zantu\", qabilalar ittifoqi esa \"dax'yu\" deyilgan. Shunday qilib, jamiyat oiladan qabilalar ittifoqigacha bosqichma-bosqich birlashgan.",
    ],
}

TOPICS = [
    topic(1, "Qadimgi tarix — taraqqiyotning boshlanishi", TEXT[1], [
        tf("Arxeologlar qadimgi manzilgohlarni qazib o'rganadi.", "T", "Bu ularning asosiy ishi."),
        tf("\"Avesto\"da O'rta Osiyo yurtlari tilga olinmaydi.", "F", "Baqtriya, So'g'd va Xorazm tilga olinadi."),
        tf("Behistun yozuvlari shoh Doro I buyrug'i bilan o'yilgan.", "T", "Ular Erondagi qoyada joylashgan."),
        tf("Etnograflar faqat odam suyaklarini o'rganadi.", "F", "Suyaklarni antropologlar, urf-odatlarni etnograflar o'rganadi."),
        mcq("Qaysi biri moddiy manba?", ["Sopol idish", "\"Avesto\" matni", "Gerodot asari", "Strabon asari"], "Uni inson qo'li yasagan, qolganlari yozma manba."),
        mcq("\"Tarix\" asarini kim yozgan?", ["Gerodot", "Strabon", "Arrian", "Doro I"], "U miloddan avvalgi V asrda yashagan yunon."),
        mcq("Tosh davri bosqichlari qaysi tartibda keladi?", ["Paleolit, mezolit, neolit", "Neolit, mezolit, paleolit", "Mezolit, paleolit, neolit", "Eneolit, paleolit, mezolit"], "Qadimgi, o'rta va yangi tosh davrlari."),
        mcq("Matriarxat nima?", ["Ona urug'i davri", "Ota urug'i davri", "Metall davri", "Muzlik davri"], "Urug' ona atrofida birlashgan."),
    ], terms=[
        ("Arxeolog", "qazishma o'tkazib, qadimgi buyumlarni o'rganuvchi olim"),
        ("Ibtidoiy to'da", "birga yashab, birga ishlagan eng qadimgi odamlar jamoasi"),
        ("Paleolit", "qadimgi tosh davri"),
    ], dates=[
        ("mil. avv. V asr", "Gerodot \"Tarix\" asarini yozdi"),
        ("milodiy II asr", "Arrian Aleksandr yurishlari haqida yozdi"),
    ], people=[
        ("Gerodot", "yunon tarixchisi"),
        ("Strabon", "\"Geografiya\" asari muallifi"),
    ]),

    topic(2, "Eng qadimgi odamlarning rivojlanish bosqichlari", TEXT[2], [
        tf("Teshiktosh g'ori Boysun tog'larida joylashgan.", "T", "U yerda neandertal bola qabri topilgan."),
        tf("Ovchilik va termachilik ishlab chiqaruvchi xo'jalikdir.", "F", "Bu o'zlashtiruvchi xo'jalik."),
        tf("Selungur — O'rta Osiyodagi eng qadimgi makonlardan biri.", "T", "U Farg'ona vodiysida."),
        tf("G'or rasmlarida asosan shaharlar tasvirlangan.", "F", "Ularda hayvonlar va ov manzaralari bor."),
        mcq("Sinantrop suyaklari qayerdan topilgan?", ["Xitoydan", "Fransiyadan", "Misrdan", "Amerikadan"], "Pitekantrop esa Yava orolidan topilgan."),
        mcq("Animizm nima?", ["Ruhlarga ishonish", "Quyoshni o'lchash", "Yer haydash", "Olov yoqish"], "Odamlar atrofdagi narsalarda ruh bor deb o'ylagan."),
        mcq("Chopper nima?", ["Bir tomoni o'tkir tosh qurol", "Sopol idish", "Temir bolta", "Suyak igna"], "Eng sodda mehnat qurollaridan biri."),
        mcq("Lasko g'ori qaysi davlatda?", ["Fransiyada", "Ispaniyada", "O'zbekistonda", "Germaniyada"], "Altamira Ispaniyada joylashgan."),
    ], terms=[
        ("Totemizm", "odamlar guruhini hayvon yoki o'simlik bilan qarindosh deb bilish"),
        ("Fetishizm", "buyumlarning sehrli kuchiga ishonish"),
        ("O'zlashtiruvchi xo'jalik", "tabiatdagi tayyor narsani olishga asoslangan xo'jalik"),
    ], dates=[
        ("mil. avv. 1 mln – 100 ming yil", "ilk paleolit"),
        ("mil. avv. 100–40 ming yil", "o'rta paleolit, Teshiktosh"),
    ]),

    topic(3, "Urug'chilik jamiyati", TEXT[3], [
        tf("O'q-yoy mezolit davrida keng tarqalgan.", "T", "U tez hayvonlarni ovlashga yordam berdi."),
        tf("Kulolchilik neolitda rivojlangan.", "T", "Loy idishlar olovda pishirilgan."),
        tf("Neolitda odamlar faqat ko'chib yurgan.", "F", "Ular doimiy uylar qurib, o'troq yashay boshlagan."),
        tf("Muzlik davri mezolitda boshlangan.", "F", "Mezolit boshida muzlik davri tugagan."),
        mcq("Ovchilar birinchi bo'lib qaysi hayvonni qo'lga o'rgatgan?", ["Itni", "Otni", "Tuyani", "Filni"], "It ovda yordam bergan."),
        mcq("Mikrolit nima?", ["Mayda tosh qurol", "Katta qabila", "G'or rasmi", "Bug'doy turi"], "Mezolit va neolitda ishlatilgan."),
        mcq("Ishlab chiqaruvchi xo'jalikka nima kiradi?", ["Dehqonchilik va chorvachilik", "Termachilik", "Ovchilik", "Baliq tutish"], "Odam oziq-ovqatni o'zi yetishtiradi."),
        mcq("Qoyatosh rasmlari bilan mashhur dara qaysi?", ["Zarautsoy", "Obishir", "Qo'shilish", "Ko'lbuloq"], "U O'zbekiston janubida."),
    ], terms=[
        ("Urug'", "birga yashab, birga ishlagan qarindoshlar jamoasi"),
        ("Qabila", "bir necha urug'ning birlashmasi"),
        ("Mikrolit", "mayda tosh qurol"),
    ], dates=[
        ("mil. avv. 40–12-ming yilliklar", "so'nggi paleolit"),
        ("mil. avv. 12–7-ming yilliklar", "mezolit"),
        ("mil. avv. 6–4-ming yilliklar", "O'rta Osiyoda neolit"),
    ]),

    topic(4, "Eneolit va bronza davri", TEXT[4], [
        tf("Bronza misdan qattiqroq.", "T", "Unga qalay qo'shilgan."),
        tf("Jarqo'tonda ibodatxona qoldiqlari topilgan.", "T", "Unda ilk shahar belgilari bor."),
        tf("Sopollitepa Xorazmda joylashgan.", "F", "U Surxondaryoda."),
        tf("Patriarxatda qarindoshlik ona tomondan hisoblangan.", "F", "Ota tomondan hisoblangan."),
        mcq("Eneolit qanday davr?", ["Mis-tosh davri", "Yangi tosh davri", "Temir davri", "Muzlik davri"], "Mis va tosh qurollar birga ishlatilgan."),
        mcq("Bronza davridagi muhim ixtiro qaysi?", ["G'ildirak", "Qog'oz", "Kompas", "Shisha oyna"], "Shu tufayli arava paydo bo'ldi."),
        mcq("Zamonbobo makoni qaysi daryo havzasida?", ["Zarafshon", "Nil", "Frot", "Hind"], "Buxoro viloyatida."),
        mcq("Nega erkaklarning mavqeyi oshdi?", ["Yer haydash va chorva ularning ishi bo'lgani uchun", "Ular yozuvni bilgani uchun", "Ayollar ko'chib ketgani uchun", "Podsho buyurgani uchun"], "Urug'ni asosan ular boqa boshladi."),
    ], terms=[
        ("Eneolit", "mis-tosh davri"),
        ("Bronza", "mis va qalay qotishmasi"),
        ("Patriarxal oila", "ota boshchiligidagi bir necha avlodli oila"),
    ], dates=[
        ("mil. avv. IV – III ming yillik o'rtalari", "eneolit"),
        ("mil. avv. III ming yillik o'rtalari – II ming yillik", "bronza davri"),
    ]),

    topic(5, "Temir davriga o'tishda O'rta Osiyoning rivojlanishi", TEXT[5], [
        tf("Temir misdan yuqoriroq haroratda eriydi.", "T", "Taxminan 1500 darajada."),
        tf("Temirni birinchi bo'lib yunonlar keng ishlatgan.", "F", "Kichik Osiyodagi xettlar ishlatgan."),
        tf("Harbiy sardorlar qabila ittifoqiga saylangan.", "T", "Bu harbiy demokratiya belgisi."),
        tf("\"Avesto\"da \"nmana\" qabilalar ittifoqini bildiradi.", "F", "U katta oilani bildiradi."),
        mcq("O'rta Osiyoda ilk temir qurollar qachon paydo bo'ldi?", ["Mil. avv. IX–VIII asrlarda", "Mil. avv. XX asrda", "Milodiy I asrda", "Milodiy V asrda"], "Dehqonchilik rivojlandi."),
        mcq("\"Zantu\" nimani bildiradi?", ["Qabilani", "Oilani", "Uyni", "Daryoni"], "\"Avesto\"dagi atama."),
        mcq("Aholi qaysi to'rt guruhga bo'lindi?", ["Kohin, jangchi, dehqon, hunarmand", "Shoh, vazir, qul, askar", "Ovchi, baliqchi, terimchi, cho'pon", "Savdogar, shoir, olim, rassom"], "Temir asri boshlarida."),
        mcq("Temir omoch nimaga yordam berdi?", ["Katta yerlarni haydashga", "Yozuv yozishga", "Dengizda suzishga", "Ov qilishga"], "Ekin maydonlari kengaydi."),
    ], terms=[
        ("Harbiy demokratiya", "saylangan harbiy sardor boshchiligidagi boshqaruv"),
        ("Vis", "\"Avesto\"da urug' jamoasi"),
        ("Dax'yu", "\"Avesto\"da qabilalar ittifoqi yoki viloyat"),
    ], dates=[
        ("mil. avv. XIV–XIII asrlar", "xettlar temirdan foydalandi"),
        ("mil. avv. IX–VIII asrlar", "O'rta Osiyoda ilk temir qurollar"),
    ]),
]
