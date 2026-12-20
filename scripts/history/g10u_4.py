"""10-sinf «O'zbekiston tarixi» (2022) — 20–24-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Tojikiston ASSR 1924-yilgi chegaralanishda tuzilgan; 1926-yil dekabrda uning I qurultoyi deklaratsiya qabul qilgan.
- Darslikdagi «1917–1919-yillar» kabi umumiy sanalar faqat matnda tasdiqlangan joylarda berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. O'zbekiston SSR: 1924–1939-yillar"

TEXT = {
    20: [
        "## Turkiston birligi g'oyasi",
        "1920-yildayoq Turor Risqulov boshchiligidagi milliy kommunistlar turkiy xalqlarning ildizi, dini va madaniyati mushtarak, shuning uchun Turkistonni bo'lib bo'lmaydi, degan fikrni bildirdi. Markaz bu g'oyani \"panturkizm\" va \"burjua millatchiligi\" deb qoraladi. Risqulovning yagona Turk respublikasi loyihasi 1920-yilda Moskvada rad etildi.",
        "## Qarshi fikrlar",
        "1924-yil boshida hududni millatlar bo'yicha bo'lish ishlari boshlandi. Sultonbek Xo'janov va ayrim rahbarlar O'rta Osiyo federatsiyasini tuzishni taklif etdi. Fayzulla Xo'jayev ham dastlab Markaz rejasini tanqid qildi. Xorazm rahbarlari respublikasi olisda joylashgani va alohida xo'jaligi borligini aytib, uni bo'linishga qo'shmaslikni so'radi. Ularning talabi rad etildi, Qalandar Odinayev lavozimidan olindi.",
        "## Qarorlar",
        "1924-yil 12-iyunda Moskvada partiya Siyosiy byurosi chegaralanish haqida qaror qabul qildi. 27-oktabrda SSSR Markaziy Ijroiya Qo'mitasi sessiyasi yangi respublikalar tuzilishini tasdiqladi. Turkiston ASSR, Buxoro va Xorazm respublikalari tugatildi.",
        "## Natija",
        "Ularning o'rnida O'zbekiston SSR, Turkmaniston SSR, O'zbekiston tarkibida Tojikiston ASSR, Rossiya tarkibida Qoraqirg'iz viloyati va Qozog'iston ASSR, uning ichida Qoraqalpoq muxtor viloyati paydo bo'ldi.",
        "## Oqibatlar",
        "Chegara chizishda umumiy suv tizimlari va xo'jalik aloqalari yetarli hisobga olinmadi. Asrlar davomida yonma-yon yashagan xalqlar turli respublikalarga bo'linib qoldi. Markaz uchun esa bo'lingan o'lkani boshqarish osonroq edi.",
    ],
    21: [
        "## Respublikaning tuzilishi",
        "1925-yil 13–17-fevralda Buxoroda o'tgan Sovetlarning I qurultoyi O'zbekiston SSR tuzilgani haqidagi Deklaratsiyani qabul qildi. Uning tarkibiga Toshkent, Samarqand, Farg'ona, Qashqadaryo, Zarafshon, Surxondaryo, Xorazm viloyatlari va Tojikiston ASSR kirdi. O'sha paytda O'rta Osiyodagi 8 milliondan ortiq aholining yarmiga yaqini O'zbekistonda yashardi.",
        "## Rahbarlar",
        "Hukumat — Xalq Komissarlari Sovetini Fayzulla Xo'jayev, Markaziy Ijroiya Qo'mitasini Yo'ldosh Oxunboboyev boshqardi. O'zbekiston Kompartiyasi ham shu oyda tuzilib, unga Vladimir Ivanov va Akmal Ikromov kotib bo'ldi. Haqiqiy hokimiyat partiya qo'lida edi, u esa Moskva qarorlarini bajarardi. Birinchi kotiblarni Moskva tanlagani uchun respublika rahbarlari o'z xalqi manfaatini himoya qilishda cheklangan edi.",
        "## Poytaxtlar",
        "Dastlab poytaxt Buxoro edi. 1925-yil bahoridan bu vazifa respublika markazidagi Samarqandga o'tdi. 1930-yilda poytaxt eng yirik iqtisodiy va madaniy markaz bo'lgan Toshkentga ko'chirildi.",
        "## Ma'muriy bo'linish va Konstitutsiya",
        "1925-yilda 7 viloyat tuzilgan bo'lsa, 1926-yilda ular 10 okrugga almashtirildi. 1927-yil 30-martda respublikaning birinchi Konstitutsiyasi qabul qilindi.",
        "## Chegaradagi o'zgarishlar",
        "1929-yilda Tojikiston alohida ittifoqdosh respublika bo'lib ajraldi. 1936-yilda Qoraqalpog'iston ASSR O'zbekiston tarkibiga kirdi.",
        "## Jamoat tashkilotlari",
        "Kasaba uyushmalari, yoshlar tashkiloti komsomol va dehqonlarning \"Qo'shchi\" ittifoqi ham partiya nazorati ostida ishladi. Ular sovet mafkurasini xalq orasida yoyishga xizmat qildi.",
    ],
    22: [
        "## Yer-suv islohotining ikkinchi bosqichi",
        "1925–1929-yillarda islohot viloyatlarda navbatma-navbat o'tkazildi: avval Farg'ona, Toshkent va Samarqandda, keyin Buxoro tomonda, oxirida Qashqadaryo, Surxondaryo va Xorazmda. 5 mingga yaqin boy xo'jalik tugatildi, 23 mingdan ortiq o'ziga to'q xo'jalikning \"ortiqcha\" yeri tortib olindi.",
        "## Kollektivlashtirish",
        "1930-yildan dehqonlar majburan jamoa xo'jaliklariga — kolxozlarga kiritildi. Rozi bo'lmaganlarga suv bermaslik, og'ir soliq va surgun bilan po'pisa qilindi. Davlat xo'jaliklari sovxoz deb atalardi. Kollektivlashtirish 1932-yilda rasman yakunlandi, 1939-yilga kelib yakka dehqon xo'jaligi deyarli qolmadi.",
        "## Quloqlashtirish",
        "O'ziga to'q dehqonlar \"quloq\", ya'ni mushtumzo'r deb ayblandi. Ularning mulki musodara qilinib, oilalari Ukraina, Shimoliy Kavkaz va Sibirga surgun etildi. Qishloq eng tajribali mehnatkashlaridan ayrildi. Surgundan tirik qaytganlar ham uzoq yillar huquqsiz yashadi.",
        "## Industrlashtirish",
        "Birinchi besh yillikda (1928–1932) O'zbekistonda 289 ta yangi korxona ishga tushdi. Toshkentda qishloq xo'jaligi mashinasozligi zavodi va to'qimachilik kombinati, Chirchiqda elektr-kimyo kombinati qurildi. Biroq sanoatning asosiy qismi paxta va boshqa xomashyoni dastlabki qayta ishlashga mo'ljallangan edi.",
        "## Kadrlar masalasi",
        "Malakali ishchilar asosan Rossiyadan keltirildi. Fayzulla Xo'jayev tashabbusi bilan 1925-yilda davlat idoralarini mahalliylashtirish komissiyasi tuzildi, lekin 1931-yilda uning ishi to'xtatildi. Boshqaruv va ish yuritish yana rus tiliga o'ta boshladi.",
    ],
    23: [
        "## Ta'lim",
        "Jadid, eski usul va vaqf maktablari yopilib, o'rniga sovet maktablari ochildi. Savodsizlikni tugatish kurslari tashkil etildi, yetti yillik ta'lim joriy qilindi. Maktablarda o'qish 18 tilda olib borilardi. 1940-yilda respublikada 30 ta oliy o'quv yurti bor edi. Ammo ta'lim kommunistik mafkuraga bo'ysundirilgan edi. O'qituvchilar yetishmagani uchun qisqa muddatli kurslar ham ochildi.",
        "## Alifboning almashishi",
        "Yozuv qisqa vaqtda uch marta o'zgardi: 1921-yilda arab yozuvi isloh qilindi, 1929-yilda lotin alifbosiga, 1940-yilda kirillga o'tildi. Natijada yangi avlod ajdodlar yozgan kitoblarni o'qiy olmay qoldi.",
        "## Adabiyot va san'at",
        "Fitrat, Cho'lpon, Abdulla Qodiriy milliy qadriyatlarni himoya qildi. Oybek, G'afur G'ulom, Hamid Olimjon, Zulfiya va Abdulla Qahhor adabiyotga kirib keldi. Teatrda Mannon Uyg'ur va Abror Hidoyatov, musiqada Yunus Rajabiy va Muxtor Ashrafiy, raqsda Tamaraxonim va Mukarrama Turg'unboyeva tanildi. 1936-yilda Toshkentda konservatoriya ochildi.",
        "## \"Hujum\" harakati",
        "1927-yil 8-martda xotin-qizlarni paranjidan chiqarish kampaniyasi boshlandi. Ayollar o'qish va ishlash imkoniga ega bo'ldi, lekin shoshqaloqlik va urf-odatlarni mensimaslik fojiaga olib keldi: 1927–1928-yillarda 2500 dan ortiq ayol o'ldirildi. Hukumat ayollardan arzon ishchi kuchi sifatida ham foydalandi. Jahon Obidova va Tojixon Shodiyeva yuqori lavozimlarda ishladi.",
    ],
    24: [
        "## Dastlabki siyosiy ishlar",
        "1920-yillar oxiridan sovet hokimiyati mustaqil fikrli rahbarlarni jazolay boshladi. \"O'n sakkizlar guruhi\", \"inog'omovchilik\", \"qosimovchilik\", \"badriddinovchilik\" kabi ishlar to'qib chiqarildi. Oliy sud raisi Sa'dulla Qosimov 1929-yilda qamalib, safdoshlari bilan 10 yilga hukm qilindi.",
        "## Munavvarqori ishi",
        "1929-yil noyabrda Munavvarqori va tarafdorlari \"Milliy ittihod\" va \"Milliy istiqlol\" tashkilotlari a'zosi degan ayb bilan hibsga olindi. Ishda 87 kishi ayblandi. 1931-yilda Munavvarqori bilan birga 15 kishi otildi, qolganlari lagerlarga yuborildi. Bu ish Turkiston jadidlarining butun bir avlodini yo'q qildi.",
        "## \"Katta qirg'in\"",
        "1937–1938-yillarda qatag'on avjiga chiqdi. Respublikada 41 mingdan ortiq kishi hibsga olindi, ularning 6920 nafari otildi. Respublika rahbarlari Fayzulla Xo'jayev va Akmal Ikromov 1938-yil martda Moskvada qatl etildi. 1938-yil 4-oktabrda Toshkent yaqinida Fitrat, Cho'lpon va Abdulla Qodiriy otib tashlandi. O'zbek diviziyasi komandiri Mirkomil Mirsharopov ham qurbon bo'ldi. Soxta ayblar qiynoq orqali tan oldirilardi.",
        "## Dinga qarshi siyosat",
        "Ko'plab masjid va madrasalar buzildi yoki omborga aylantirildi, qo'lyozmalar yo'q qilindi.",
        "## Xotira",
        "Mustaqillikdan keyin qatag'on qurbonlari oqlandi. 2000-yilda Toshkentda Bo'zsuv bo'yida, aynan ular otilgan joyda, \"Shahidlar xotirasi\" yodgorlik majmuasi ochildi, keyin muzey ham tashkil etildi. Har yili 31-avgustda ularning xotirasi yod etiladi.",
    ],
}

TOPICS = [
    topic(20, "O'rta Osiyoda hududiy chegaralanish", TEXT[20], [
        tf("Turor Risqulov yagona Turkiston g'oyasini ilgari surgan.", "T", "Markaz uni panturkizmda ayblagan."),
        tf("Xorazm rahbarlari bo'linishni birinchi bo'lib taklif qilgan.", "F", "Ular qo'shilmaslikni so'ragan."),
        tf("Chegaralanish natijasida Buxoro respublikasi tugatilgan.", "T", "Turkiston ASSR va Xorazm ham."),
        tf("Chegara chizishda suv tizimlari to'liq hisobga olingan.", "F", "Bu keyin muammolarga sabab bo'lgan."),
        mcq("Milliy-hududiy chegaralanish qaysi yilda o'tkazildi?", ["1924", "1918", "1930", "1936"], "Oktabrda Moskva tasdiqladi."),
        mcq("Tojikiston ASSR dastlab qaysi respublika tarkibida edi?", ["O'zbekiston SSR", "Turkmaniston SSR", "Qozog'iston ASSR", "RSFSR"], "1929-yilgacha."),
        mcq("O'rta Osiyo federatsiyasini kim taklif qilgan?", ["Sultonbek Xo'janov", "Stalin", "Rudzutak", "Frunze"], "Turkistonni yaxlit saqlash uchun."),
        mcq("Qoraqalpoq viloyati 1924-yilda qayerga kirdi?", ["Qozog'iston ASSRga", "O'zbekiston SSRga", "Turkmaniston SSRga", "Tojikiston ASSRga"], "1936-yilda O'zbekistonga o'tdi."),
    ], terms=[
        ("Milliy-hududiy chegaralanish", "hududni millatlar bo'yicha qayta bo'lish"),
        ("Panturkizm", "turkiy xalqlar birligi g'oyasi"),
        ("Federatsiya", "teng huquqli respublikalar ittifoqi"),
    ], dates=[
        ("1924-yil 12-iyun", "Siyosiy byuro qarori"),
        ("1924-yil 27-oktabr", "yangi respublikalar tasdiqlandi"),
    ], people=[
        ("Turor Risqulov", "Turkiston birligi tarafdori"),
        ("Sultonbek Xo'janov", "federatsiya tarafdori, 1938-yilda otilgan"),
    ]),

    topic(21, "O'zbekiston SSRning tashkil topishi", TEXT[21], [
        tf("O'zbekiston SSRning birinchi poytaxti Buxoro bo'lgan.", "T", "Keyin Samarqand, so'ng Toshkent."),
        tf("Toshkent 1930-yilda poytaxt bo'lgan.", "T", "Sentabr oyida ko'chirilgan."),
        tf("O'zbekiston Kompartiyasi Moskvadan mustaqil edi.", "F", "Markaz qarorlarini bajargan."),
        tf("Qoraqalpog'iston 1925-yildan O'zbekiston tarkibida.", "F", "1936-yildan."),
        mcq("O'zbekiston SSR hukumatining birinchi rahbari kim?", ["Fayzulla Xo'jayev", "Yo'ldosh Oxunboboyev", "Akmal Ikromov", "Usmon Yusupov"], "Xalq Komissarlari Soveti raisi."),
        mcq("Respublikaning birinchi Konstitutsiyasi qachon qabul qilindi?", ["1927-yil", "1925-yil", "1937-yil", "1978-yil"], "30-martda."),
        mcq("Tojikiston qachon alohida SSR bo'ldi?", ["1929-yil", "1924-yil", "1936-yil", "1940-yil"], "O'zbekistondan ajralgan."),
        mcq("\"Qo'shchi\" ittifoqi kimlarni birlashtirgan?", ["Dehqonlarni", "Shoirlarni", "Harbiylarni", "Talabalarni"], "1920–1933-yillarda ishlagan."),
    ], terms=[
        ("Deklaratsiya", "muhim qaror haqidagi rasmiy bayonot"),
        ("Komsomol", "sovet yoshlar tashkiloti"),
        ("Okrug", "viloyat o'rniga tuzilgan hudud"),
    ], dates=[
        ("1925-yil fevral", "O'zbekiston SSR tuzildi"),
        ("1930-yil", "poytaxt Toshkentga ko'chdi"),
        ("1936-yil", "Qoraqalpog'iston qo'shildi"),
    ], people=[
        ("Fayzulla Xo'jayev", "hukumat raisi"),
        ("Yo'ldosh Oxunboboyev", "Markaziy Ijroiya Qo'mitasi raisi"),
        ("Akmal Ikromov", "Kompartiya kotibi"),
    ]),

    topic(22, "Sovet hokimiyati amalga oshirgan islohotlarning mohiyati. Industrlashtirish siyosati va uning natijalari", TEXT[22], [
        tf("Dehqonlar kolxozga faqat o'z xohishi bilan kirgan.", "F", "Po'pisa va bosim qo'llangan."),
        tf("Toshkentda qishloq xo'jaligi mashinasozligi zavodi qurilgan.", "T", "Birinchi yirik korxonalardan."),
        tf("\"Quloq\" qilinganlarning mulki musodara etilgan.", "T", "Oilalari surgun qilingan."),
        tf("Mahalliylashtirish komissiyasi 1950-yilgacha ishlagan.", "F", "1931-yilda to'xtatilgan."),
        mcq("Kolxoz nima?", ["Jamoa xo'jaligi", "Davlat banki", "Xususiy zavod", "Maktab turi"], "Davlat xo'jaligi — sovxoz."),
        mcq("Birinchi besh yillik qaysi yillarda bo'ldi?", ["1928–1932", "1917–1921", "1933–1937", "1946–1950"], "Industrlashtirish davri."),
        mcq("O'zbekiston sanoati asosan nimaga ixtisoslashtirildi?", ["Xomashyoni dastlabki qayta ishlashga", "Samolyotsozlikka", "Kemasozlikka", "Soatsozlikka"], "Bir tomonlama rivojlanish."),
        mcq("Mahalliylashtirish tashabbuskori kim?", ["Fayzulla Xo'jayev", "Stalin", "Rudzutak", "Andropov"], "1925-yilda komissiya tuzilgan."),
    ], terms=[
        ("Kollektivlashtirish", "yakka xo'jaliklarni jamoaga birlashtirish"),
        ("Quloqlashtirish", "to'q dehqonlarni mulkidan ayirib, surgun qilish"),
        ("Industrlashtirish", "yirik sanoatni jadal qurish"),
    ], dates=[
        ("1925–1929-yillar", "yer-suv islohotining ikkinchi bosqichi"),
        ("1930-yil", "ommaviy kollektivlashtirish"),
    ], people=[("Bobon Mavlonbekov", "mahalliylashtirish komissiyasi raisi")]),

    topic(23, "O'zbekistonda sovet hokimiyati yuritgan madaniy siyosat", TEXT[23], [
        tf("1929-yilda o'zbek yozuvi lotin alifbosiga o'tkazilgan.", "T", "1940-yilda esa kirillga."),
        tf("Sovet hokimiyati jadid maktablarini ko'paytirgan.", "F", "Ular yopilgan."),
        tf("\"Hujum\" harakati qurbonlarsiz o'tgan.", "F", "2500 dan ortiq ayol halok bo'lgan."),
        tf("Toshkent konservatoriyasi 1936-yilda ochilgan.", "T", "Musiqa rivojida muhim bo'lgan."),
        mcq("\"Hujum\" harakati qachon boshlandi?", ["1927-yil 8-mart", "1917-yil 1-noyabr", "1940-yil 8-may", "1936-yil 5-dekabr"], "Xotin-qizlar bayrami kuni."),
        mcq("O'zbek yozuvi qachon kirillga o'tkazildi?", ["1940-yil", "1921-yil", "1929-yil", "1993-yil"], "Oliy Sovet qarori bilan."),
        mcq("Kim teatr rejissyori bo'lgan?", ["Mannon Uyg'ur", "Yunus Rajabiy", "Zulfiya", "Komil Yormatov"], "Yormatov — kinorejissyor."),
        mcq("Alifbo almashishining asosiy zarari nima?", ["Xalq eski merosini o'qiy olmay qoldi", "Kitoblar arzonlashdi", "Maktablar yopildi", "Savod kurslari ochildi"], "Arab yozuvidagi asarlar chetda qoldi."),
    ], terms=[
        ("Paranji", "ayollar yopinib yuradigan ust kiyim"),
        ("Imlo", "to'g'ri yozish qoidalari"),
    ], dates=[
        ("1927-yil 8-mart", "\"Hujum\" boshlandi"),
        ("1929-yil", "lotin alifbosi"),
        ("1940-yil", "kirill alifbosi"),
    ], people=[
        ("Tamaraxonim", "raqqosa va xonanda"),
        ("Muxtor Ashrafiy", "kompozitor, dirijyor"),
        ("Jahon Obidova", "davlat arbobi"),
    ]),

    topic(24, "Sovet hokimiyatining O'zbekistondagi qatag'onlik siyosati", TEXT[24], [
        tf("Munavvarqori 1931-yilda otilgan.", "T", "Moskva yaqinida."),
        tf("Qatag'on faqat oddiy dehqonlarga qaratilgan.", "F", "Rahbar va ziyolilar ham qurbon bo'lgan."),
        tf("Fitrat, Cho'lpon va Qodiriy bir kunda qatl etilgan.", "T", "1938-yil 4-oktabr."),
        tf("Sa'dulla Qosimov shoir bo'lgan.", "F", "Oliy sud raisi edi."),
        mcq("Qatag'on qaysi yillarda avjiga chiqdi?", ["1937–1938", "1925–1926", "1941–1945", "1953–1956"], "\"Katta qirg'in\"."),
        mcq("\"Shahidlar xotirasi\" majmuasi qayerda?", ["Toshkentda, Bo'zsuv bo'yida", "Samarqand Registonida", "Buxoro Arkida", "Xivada"], "2000-yilda ochilgan."),
        mcq("\"Milliy istiqlol\" ishi bo'yicha kim ayblandi?", ["Munavvarqori", "Oybek", "Sharof Rashidov", "Usmon Yusupov"], "87 kishi ayblangan."),
        mcq("Mirkomil Mirsharopov kim edi?", ["O'zbek diviziyasi komandiri", "Maorif komissari", "Prokuror", "Bastakor"], "1938-yilda otilgan."),
    ], terms=[
        ("Qatag'on", "hokimiyatning begunohlarni ommaviy jazolashi"),
        ("Totalitar tuzum", "hayotning hamma sohasini nazorat qiluvchi tuzum"),
        ("Oqlash", "aybsizligini rasman tan olish"),
    ], dates=[
        ("1931-yil", "Munavvarqori otildi"),
        ("1938-yil 4-oktabr", "Fitrat, Cho'lpon, Qodiriy otildi"),
        ("2000-yil", "\"Shahidlar xotirasi\" ochildi"),
    ], people=[
        ("Abdulla Qodiriy", "\"O'tkan kunlar\" muallifi"),
        ("Cho'lpon", "shoir va adib"),
        ("Akmal Ikromov", "O'zbekiston Kompartiyasi rahbari"),
    ]),
]
