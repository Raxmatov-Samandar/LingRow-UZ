"""8-sinf «O'zbekiston tarixi» (2023) — 24–26-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: Sultonali Mashhadiyning tug'ilgan yili manbalarda turlicha (1432/1442) — sanalar berilmadi;
Behzodning "Zafarnoma" miniatyuralari saqlanadigan joy darslikda noaniq — kiritilmadi; Navoiy haykallari
ro'yxati faqat ishonchli ma'lum shaharlar bilan cheklandi; Behzod Navoiyning shogirdi emas, homiyligidagi
rassom sifatida berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    24: [
        "## Xattotlik san'ati",
        "Xattotlik (kalligrafiya) — chiroyli yozish, kitob ko'chirish va bino hamda buyumlar sirtiga yozuv bitish san'ati. O'rta asrlarda nasx, kufiy, suls, nasta'liq, muhaqqaq kabi o'nga yaqin asosiy xat uslubi bo'lgan. XIV–XV asrlarda temuriylar homiyligida xattotlik yuksak cho'qqiga chiqdi. Temur davrida Mavlono Shamsuddin Munshiy va sangtarosh-xattot Oltun mashhur edi. Boysung'ur Mirzo saroyida 40 xattot ishlagan, Navoiyning shaxsiy kutubxonasida ham 11 ta yirik xattot ijod qilgan. Ibrohim Sulton, Boysung'ur Mirzo, Badiuzzamon kabi temuriy shahzodalarning o'zlari ham xattotlik bilan shug'ullangan.",
        "## Sultonali Mashhadiy",
        "\"Qiblat ul-kuttob\" (kotiblar qiblasi) va \"Sulton ul-xattotin\" (xattotlar sultoni) deb ulug'langan Sultonali Mashhadiy yoshligidan kechayu kunduz yozuv mashq qilganini she'rida aytgan. U Nizomiy, Hofiz va Navoiy asarlarini ko'chirgan, Navoiy taklifi bilan Hirotga kelib, Sulton Husayn kutubxonasidagi xattotlarga boshchilik qilgan; u ko'chirgan 50 ga yaqin kitob bizgacha yetib kelgan. Uning \"Xat tozaligi ruh tozaligidir\" degan so'zi mashhur. U ko'z charchamasligi uchun oq emas, nimrang qog'ozga yozishni maslahat bergan. Qog'ozni sariq rangga bo'yash uchun za'faron, kerakli tus berish uchun xina ishlatilgan; Sharqda ko'k rang motamni, qizil bayramni anglatgan.",
        "## Miniatyura maktabi",
        "Miniatyura — kichik hajmli, juda nafis tasviriy san'at asari (nomi lotincha qizil bo'yoq so'zidan olingan). Temuriylar davrida Samarqand, Hirot, Sheroz, Tabriz kabi shaharlarda miniatyura maktablari vujudga keldi. Musavvirlar Firdavsiy, Nizomiy, Dehlaviy, Jomiy va Navoiy asarlariga rasm ishlagan: ularda Layli va Majnun, Xusrav va Shirin, Rustam, jang lavhalari tasvirlangan. 1420-yildan keyin Boysung'ur Mirzo Hirotda xattotlik va naqqoshlik ustaxonasi tashkil etdi. Amir Temurning tiriklik chog'ida chizilgan surati topilmagan; unga yaqin tasvirlar \"Zafarnoma\"ning dastlabki nusxalarida uchraydi.",
        "## Kamoliddin Behzod",
        "\"Sharq Rafaeli\" deb atalgan Kamoliddin Behzod taxminan 1455-yilda Hirotda tug'ilib, 1535-yilda Tabrizda vafot etgan. U Sulton Husayn saroyida kitobdor va Hirot musavvirlar ustaxonasining bosh rassomi bo'lgan; dunyoqarashi shakllanishida Navoiyning homiyligi katta rol o'ynagan. Behzod qahramonlarni kompozitsiyada o'rinli joylashtirib, kenglik hissini yaratgan, binolar, ayvon va ko'priklarni puxta tasvirlagan, har bir shaxsning o'ziga xos qiyofasini bera olgan. Sa'diyning \"Bo'ston\" asari uchun 1488-yilda ishlagan \"Yusuf va Zulayxo\" miniatyurasi uning eng mashhur asarlaridan biridir.",
    ],
    25: [
        "## Badiiy hunarmandchilik",
        "Temuriylar davrida madaniyatning yuksalishi badiiy hunarmandchilikda ham namoyon bo'ldi. U me'morchilik bilan birga koshinkorlik, yog'och va tosh o'ymakorligi bilan bog'liq edi. Qabrtoshlar bo'z marmar va ba'zan noyob toshlardan ishlanib, geometrik va o'simliksimon naqshlar hamda xattotlik namunalari bilan bezatilgan.",
        "## Yog'och o'ymakorligi va kulolchilik",
        "Go'ri Amir, Shohizinda va Ahmad Yassaviy maqbaralarining eshiklari, XV asr uy ustunlari yog'och o'ymakorligining yuksak namunalaridir. Buxorodagi Sayfiddin Boxarziy maqbarasidagi o'ymakorlik juda murakkab va nafis. Kulolchilikda yangiliklar paydo bo'ldi: oppoq idishlarga kobalt bilan ko'k naqsh berish, yashil-zangori sir ustiga qora bo'yoqda o'simliksimon naqsh chizish. Kulol-rassomlar och havorangdan to'q lojuvardgacha ranglarni qo'llagan, Xitoy uslubidagi keramika ham ishlab chiqarilgan. To'qimachilik, gilamdo'zlik va kashtachilik ham san'at darajasiga ko'tarildi.",
        "## Metallga ishlov berish",
        "Temur va Ulug'bek davrida metall o'ymakorligi rivojlandi: buyum va idishlar bronza, latun va qizil misdan yasalgan. Turkistondagi Ahmad Yassaviy maqbarasi uchun quyilgan ikki tonnaga yaqin bronza qozon bu san'atning eng mashhur namunasidir. Po'lat, temir, jez va bronzadan sifatli buyumlar ishlangan, kumush aralashtirib quyilgan po'lat ayniqsa qadrlangan.",
        "## Hunarmandlarga g'amxo'rlik",
        "Amir Temur o'gitlarida hunar va ilm ahliga davlat korxonalaridan ish berish, sarmoyasini yo'qotgan savdogarga xazinadan oltin berib, ishini tiklashga yordamlashish, qurbi yetmagan dehqonga urug' va asbob berish, uyi buzilgan fuqaroga ta'mirlashda yordam berishni buyurgan. Sharq va G'arbni bog'lovchi savdo yo'llarining Movarounnahr orqali o'tishi va siyosiy barqarorlik ishlab chiqarish va savdoning tez o'sishiga, aholi farovonligining oshishiga olib keldi.",
    ],
    26: [
        "## Hayot yo'li",
        "Alisher Navoiy 1441-yil 9-fevralda Shohrux hukmronligi davrida Hirotda tug'ildi. Zamondoshlari uni \"Nizomiddin Mir Alisher\" deb atagan. Otasi G'iyosiddin Kichkina temuriylar saroyining ishonchli amaldori, bobosi esa Umarshayx Mirzoning emikdoshi bo'lgan. Yosh Alisher iste'dodini Mavlono Lutfiy yuqori baholagan, u Abdurahmon Jomiy bilan ijodiy do'stlikda bo'lgan. 1469-yilda Sulton Husayn Hirot taxtiga o'tirgach, uni Samarqanddan chaqirib, muhrdor qildi. Navoiy 1469–1472-yillarda muhrdor, 1472–1476-yillarda vazir bo'ldi, \"amiri kabir\" (ulug' amir) unvonini oldi, 1487–1488-yillarda Astrobod hokimi bo'ldi. U mansabni og'ir yuk deb bilgan, donishmandligi bilan ko'p nizolarning oldini olgan; 1470-yilgi Yodgor Mirzo isyonida Hirotda tartibni tiklagan.",
        "## Ilm-fan homiysi",
        "Navoiy vazirlik yillarida yangi kanallar qazdirdi, eski binolarni ta'mirlatdi. Darslik ma'lumotiga ko'ra, 1480–1500-yillarda u o'z mablag'i hisobidan bir necha madrasa, 40 rabot, 17 masjid, 10 xonaqoh, 9 ko'prik, 20 hovuz va 9 hammom qurdirgan. Hirotdagi \"Ixlosiya\" va \"Nizomiya\" madrasalari, \"Xalosiya\" xonaqohi, \"Shifoiya\" shifoxonasi, Marvdagi \"Xusraviya\" madrasasi shular jumlasidan. Iqtidorli talabalarga oylik va oziq-ovqat ajratgan, yaxshi mudarrislarni taklif qilib, ularga munosib maosh tayinlagan. Uning homiyligida Kamoliddin Behzod, tarixchilar Mirxond va Xondamir kabi siymolar yetishib chiqdi. Navoiy vazir bo'lib ham she'r yozishni to'xtatmadi, birinchi devoni \"Badoye ul-bidoya\"ni 1472–1476-yillarda tuzdi, keyin \"Xamsa\"ni yaratdi.",
        "## \"Jilovdor podshoh\"",
        "Zayniddin Vosifiy keltirgan rivoyatga ko'ra, Sulton Husayn Navoiyni o'ziga pir deb bilar, Navoiy esa buni rad etib kelardi. Shunda podshoh o'zining asov otini keltirtirib, Navoiyni unga mindirdi va o'zi jilovini ushlab yetakladi. Vosifiy buni hech bir zamonda shoh shoirga jilovdorlik qilmagan, deb ta'kidlaydi. Bugun Navoiyga Toshkent, Samarqand, Moskva, Boku, Tokio va boshqa shaharlarda haykallar o'rnatilgan.",
        "## Navoiy asarlari — tarixiy manba",
        "Navoiyning tarixiy asarlari ham muhim manba hisoblanadi. \"Tarixi muluki Ajam\" (1488) Eron shohlari tarixini afsonaviy Qayumarsdan sosoniylarning so'nggi shohigacha qisqa bayon qiladi. \"Tarixi anbiyo va hukamo\"da payg'ambarlar qissalari va Suqrot, Aflotun, Arastu, Batlimus kabi donishmandlar haqida hikoyalar bor. \"Vaqfiya\" (1481) asarida Navoiy o'z mablag'iga qurilgan xayriya muassasalari va vaqf mulklarini sanab o'tadi; bu asar uning Sulton Husayn bilan munosabatlarini o'rganishda ham qimmatlidir.",
    ],
}

TOPICS = [
    topic(24, "Xattotlik va miniatyura", TEXT[24], [
        tf("Sultonali Mashhadiy \"Sulton ul-xattotin\" deb atalgan.", "T", "Xattotlar sultoni degani."),
        tf("Boysung'ur Mirzo saroyida 40 xattot ishlagan.", "T", "U xattotlik ustaxonasi ham tashkil qilgan."),
        tf("Amir Temurning tiriklik paytida chizilgan ko'plab surati saqlangan.", "F", "Bunday surat hali topilmagan."),
        tf("Kamoliddin Behzod Samarqandda tug'ilgan.", "F", "U Hirotda tug'ilgan."),
        mcq("Kim \"Sharq Rafaeli\" deb atalgan?", ["Kamoliddin Behzod", "Sultonali Mashhadiy", "Mirak Naqqosh", "Mahmud Muzahhib"], "Kamoliddin Behzod."),
        mcq("\"Xat tozaligi ruh tozaligidir\" degan so'z kimga tegishli?", ["Sultonali Mashhadiy", "Alisher Navoiy", "Ulug'bek", "Jomiy"], "Sultonali Mashhadiy."),
        mcq("Sharq an'anasida ko'k rangli qog'oz nimani anglatgan?", ["Motamni", "Bayramni", "G'alabani", "To'yni"], "Qizil rang bayramni anglatgan."),
        mcq("Behzodning \"Yusuf va Zulayxo\" miniatyurasi qaysi asar uchun ishlangan?", ["\"Bo'ston\"", "\"Xamsa\"", "\"Shohnoma\"", "\"Zafarnoma\""], "Sa'diyning \"Bo'ston\"i, 1488-yil."),
    ], terms=[
        ("Xattotlik", "chiroyli yozuv san'ati, kalligrafiya"),
        ("Miniatyura", "kichik hajmli nafis rasm"),
        ("Musavvir", "rassom"),
        ("Kitobdor", "saroy kutubxonasi boshlig'i"),
        ("Nasta'liq", "xat uslublaridan biri"),
    ], dates=[
        ("1420-yildan keyin", "Boysung'urning Hirotdagi ustaxonasi"),
        ("1488-yil", "\"Yusuf va Zulayxo\" miniatyurasi"),
    ], people=[
        ("Sultonali Mashhadiy", "xattot"),
        ("Boysung'ur Mirzo", "temuriy shahzoda, san'at homiysi"),
        ("Kamoliddin Behzod", "miniatyura ustasi"),
    ]),

    topic(25, "Temuriylar davrida hunarmandchilik", TEXT[25], [
        tf("Ahmad Yassaviy maqbarasi uchun ulkan bronza qozon quyilgan.", "T", "Og'irligi ikki tonnaga yaqin."),
        tf("Temuriylar davrida oppoq idishlarga kobalt bilan naqsh berish yangilik bo'lgan.", "T", "Ko'k naqshli sopol idishlar."),
        tf("Temur sarmoyasini yo'qotgan savdogarlarga yordam berishni man etgan.", "F", "U ularga xazinadan oltin berishni buyurgan."),
        tf("Temuriylar davrida qabrtoshlar faqat yog'ochdan yasalgan.", "F", "Ular asosan marmardan ishlangan."),
        mcq("Buxorodagi qaysi maqbara yog'och o'ymakorligi bilan mashhur?", ["Sayfiddin Boxarziy maqbarasi", "Somoniylar maqbarasi", "Chashmai Ayub", "Go'ri Amir"], "XIV asr yog'och o'ymakorligi namunalari."),
        mcq("Kumush aralashtirib quyilgan qaysi metall ayniqsa qadrlangan?", ["Po'lat", "Qo'rg'oshin", "Qalay", "Rux"], "Kumush bilan quyilgan po'lat."),
        mcq("Kulolchilikda qaysi element yordamida ko'k naqsh berilgan?", ["Kobalt", "Oltingugurt", "Qo'rg'oshin", "Simob"], "Kobalt."),
        mcq("Quyidagilardan qaysi biri badiiy hunarmandchilik turi?", ["Yog'och o'ymakorligi", "Qorako'lchilik", "Yilqichilik", "G'allachilik"], "Qolganlari qishloq xo'jaligi sohalari."),
    ], terms=[
        ("Koshinkorlik", "sirlangan bezak plitkalari ishlash"),
        ("Lojuvard", "to'q ko'k rang"),
        ("Latun", "mis va rux qotishmasi"),
        ("O'ymakorlik", "yog'och yoki toshga naqsh o'yish"),
    ], dates=[
        ("XIV–XV asrlar", "badiiy hunarmandchilik yuksaldi"),
    ], people=[
        ("Amir Temur", "hunarmandlar homiysi"),
        ("Mirzo Ulug'bek", "temuriy hukmdor"),
    ]),

    topic(26, "Alisher Navoiy", TEXT[26], [
        tf("Alisher Navoiy 1441-yilda Hirotda tug'ilgan.", "T", "9-fevralda."),
        tf("Navoiy 1472–1476-yillarda vazir bo'lgan.", "T", "\"Amiri kabir\" unvonini olgan."),
        tf("Navoiy Samarqand hokimi bo'lgan.", "F", "U 1487–1488-yillarda Astrobod hokimi bo'lgan."),
        tf("\"Tarixi muluki Ajam\" Turkiya sultonlari tarixiga bag'ishlangan.", "F", "U Eron shohlari tarixiga bag'ishlangan."),
        mcq("Navoiyning birinchi devoni qanday nomlangan?", ["\"Badoye ul-bidoya\"", "\"Xazoyin ul-maoniy\"", "\"Mahbub ul-qulub\"", "\"Vaqfiya\""], "1472–1476-yillarda tuzilgan."),
        mcq("\"Jilovdor podshoh\" rivoyatini kim yozib qoldirgan?", ["Zayniddin Vosifiy", "Xondamir", "Bobur", "Davlatshoh Samarqandiy"], "\"Badoye ul-vaqoye\" asarida."),
        mcq("Navoiy Hirotda qurdirgan shifoxona qanday nomlangan?", ["\"Shifoiya\"", "\"Dor ush-shifo\"", "\"Ixlosiya\"", "\"Xalosiya\""], "\"Ixlosiya\" — madrasa, \"Xalosiya\" — xonaqoh."),
        mcq("Navoiy xayriya muassasalarini sanab o'tgan asari qaysi?", ["\"Vaqfiya\"", "\"Xamsa\"", "\"Tarixi muluki Ajam\"", "\"Hiloliya\""], "1481-yilda yozilgan."),
    ], terms=[
        ("Muhrdor", "davlat muhrini saqlovchi"),
        ("Amiri kabir", "ulug' amir"),
        ("Devon", "shoir she'rlari to'plami"),
        ("Vaqf", "xayriya uchun ajratilgan mulk"),
    ], dates=[
        ("1441-yil 9-fevral", "Navoiy tug'ildi"),
        ("1469–1472-yillar", "muhrdor"),
        ("1472–1476-yillar", "vazir"),
        ("1481-yil", "\"Vaqfiya\""),
        ("1487–1488-yillar", "Astrobod hokimi"),
    ], people=[
        ("Sulton Husayn Mirzo", "Xuroson hukmdori"),
        ("Abdurahmon Jomiy", "shoir, Navoiyning ustozi va do'sti"),
        ("Mirxond va Xondamir", "tarixchilar"),
        ("Zayniddin Vosifiy", "\"Badoye ul-vaqoye\" muallifi"),
    ]),
]
