"""8-sinf «O'zbekiston tarixi» (2023) — 21–23-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: suyak pullar haqidagi hikoya rivoyat sifatida berildi; 1941-yilgi qabr ochilishida "jasadlar
mumiyolangan" degan da'vo tasdiqlanmagan — kiritilmadi; Toj Mahal ustalari haqidagi ma'lumot ham manbalarda
aniq emas — kiritilmadi; Oqsaroyning asl balandligi taxminiy ekani ko'rsatildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    21: [
        "## Soliq siyosati",
        "Amir Temur soliq siyosatini davlat boshqaruvining asosiy yo'nalishi deb bilgan. Yer solig'ining asosiy turi xiroj bo'lib, u mahsulot yoki pul bilan olingan. Doimiy suv bilan sug'oriladigan yerlardan hosilning uchdan biri xazinaga olinib, ikki hissasi egasiga qolgan; lalmi yerlarda uchdan bir yoki to'rtdan bir ulush belgilangan. Hosil pishmasdan soliq yig'ish man etilgan, soliq yilda uch muddatda — saraton (iyun–iyul), sumbula-mezon (avgust–sentyabr) va qavs (noyabr) oylarida to'plangan. \"Tuzuklar\"da Temur raiyatni xonavayron qilish xazinani kambag'allashtiradi, bu esa qo'shinni tarqatib, saltanatni zaiflashtiradi, deb yozgan. Amaldorlar oddiy aholiga zarar yetkazsa, zarar ulardan undirilib, jabrlanganga qaytarilgan. Savdodan tamg'a boji, urush paytida favqulodda soliq — avorizot olingan. Temurning shiori \"Rosti rusti\" — \"Kuch adolatdadir\" bo'lgan.",
        "## Pul muomalasi",
        "Temur davrida 6 grammli kumush \"tanga\" va uning to'rtdan biri — 1,5 grammli \"miri\" zarb etilgan; \"miri\" nomi \"amir\" unvonidan kelib chiqqan deb hisoblanadi. Mayda savdo uchun mis chaqalar — fulus ishlatilgan. Temur tangalarida uch halqadan iborat belgi tasvirlangan. 1428-yilda Ulug'bek pul islohoti o'tkazdi: yengil vaznli eski chaqalar muomaladan chiqarilib, Buxoro, Samarqand, Qarshi, Termiz, Toshkent, Shohruxiya va Andijon zarbxonalarida bir xil vazndagi yangi fuluslar zarb etildi. Xalq ularni \"fulusi adliya\" — \"adolatli chaqa\" deb atagan. Rivoyatga ko'ra, Isfahon qamali cho'zilib, pul tugaganda Saroymulkxonim maslahati bilan Temur muhr bosilgan suyak bo'laklarini vaqtinchalik pul sifatida muomalaga kiritgan, keyin ularni tangaga almashtirib bergan.",
        "## Yer egaligi",
        "Yer mulkchiligi to'rt shaklda bo'lgan: mulki devoniy (davlat yerlari), mulk (xususiy yerlar), vaqf (masjid va madrasalarga tegishli yerlar) va jamoa yerlari. Eng katta qismi davlatniki edi. Temuriylar davlat yerlarini xizmat evaziga meros qilib suyurg'ol tarzida in'om qilgan; suyurg'ol egasi amaldor tayinlash, soliq yig'ish va sud qilish huquqiga ega bo'lgan. Masalan, Shohrux davrida Xorazm, Farg'ona, Xuroson, Kobul viloyatlari turli shahzoda va amirlarning suyurg'oli edi. Bunday hukmdorlar markazga nomigagina qaram bo'lib, ko'pincha deyarli mustaqil ish yuritgan; bo'ysunmaganlarning suyurg'oli tortib olingan. Tarxonlik yorlig'ini olgan mulkdorlar barcha soliq va majburiyatlardan ozod qilingan.",
        "## Dehqonchilik va sug'orish",
        "Shohrux va Ulug'bek davrida sug'orish ishlari kengaydi: bo'z yerlar o'zlashtirildi, yangi yer ochganlar bir-ikki yil soliqdan ozod etildi. Murg'ob daryosidan 20 dan ortiq kanal qazilib, Marv vohasi qayta obod qilindi; mo'g'ullar buzgan Sultonband to'g'oni tiklandi. 1401-yilda Kavkazda Araks daryosidan uzunligi 60–70 km bo'lgan, kemalar qatnay oladigan Barlos kanali qazildi. Angor kanali tiklanib, Zarafshon suvining bir qismi Qashqadaryo vohasiga burildi. Navoiy tashabbusi bilan Tus viloyatida Turuqband suv ombori qurilib, Mashhadga suv keltirildi. G'allachilik, bog'dorchilik, polizchilik, chorvachilikda esa yilqichilik va qorako'lchilik rivojlandi.",
    ],
    22: [
        "## Temuriylar renessansi",
        "\"Renessans\" fransuzcha so'z bo'lib, \"qayta tug'ilish, uyg'onish\" ma'nosini bildiradi. Temuriylar renessansi XIV–XV asrlarni qamrab oladi. Mo'g'ullar istilosidan keyin to'xtab qolgan ilmiy izlanishlar Chig'atoy ulusi davrida qayta uyg'ona boshlagan bo'lsa, temuriylar davrida yuksak cho'qqiga chiqdi. Samarqand qayta qurilib, ilm markaziga aylandi, Hirot Sharqning eng yirik madaniyat markazlaridan biri bo'ldi. Shohrux va Gavharshod begim, Ulug'bek, Sulton Husayn madrasalar qurib, ularga mablag' ajratdi. Amir Temur Oqsaroy peshtoqiga adolat davlatning asosi ekanligi haqidagi so'zlarni yozdirgan.",
        "## Ilm-fanning rivojlanishi",
        "Madrasalarda tafsir, hadis, fiqh kabi diniy fanlar bilan birga handasa, algebra, matematika, mantiq, astronomiya, tarix, adabiyot va xattotlik o'qitildi. Har bir madrasaga vaqf yerlar ajratilib, daromadi mudarrislar maoshi, kutubxona va ta'mirga yetgan. Ulug'bek davrida ta'lim uch bosqichli bo'lgan: quyi (2 yil), o'rta (3 yil) va yuqori (3 yil) — jami taxminan 8 yil. Ma'ruzalar 70 kishilik guruhlarga, amaliy mashg'ulotlar 10–15 kishiga o'tilgan. Ulug'bek mudarrislarni o'zi suhbatdan o'tkazgan. G'iyosiddin Jamshid Koshiy juda aniq sinuslar jadvalini tuzdi, rasadxona olimlari osmon koordinata tizimlari orasida o'tish jadvallarini ishlab chiqdi. Ali Qushchi astronomiyani falsafadan mustaqil fan sifatida o'rganib, Yerning aylanishi masalasini kuzatuvlarga tayanib muhokama qilgan.",
        "## Tibbiyotning ravnaqi",
        "Temur davrida har bir shaharda shifoxona bo'lgan; Samarqanddagi \"Dor ush-shifo\"ga taniqli tabib Mir Sayyid Sharif Sheroziy rahbarlik qilgan. Temur jamiyatni o'n ikki toifaga bo'lib, hakim, tabib, munajjim va muhandislarni \"saltanat ishlariga rivoj beruvchilar\" deb atagan. Kasalliklar tarqalishining oldini olish uchun shaharlar ozoda saqlangan, usti yopiq suv quvurlari va yo'l bo'yida sardobalar qurilgan — bunday inshootlar Samarqand va Shohruxiyada arxeologlar tomonidan topilgan. Ulug'bek Kirmondan mashhur tabib Burhoniddin Nafis Kirmoniyni taklif qildi; u dori tayyorlash haqida kitob yozgan. Jarroh Tojiddin Hakim ko'z kataraktasini operatsiya qilgan. Alisher Navoiy \"Mahbub ul-qulub\"da tabiblarga maxsus bob bag'ishlagan va Ibn Sinoni \"aql-idrok ramzi\" deb ulug'lagan.",
    ],
    23: [
        "## Temuriylar me'morchiligining xususiyatlari",
        "Turli yurtlardan keltirilgan ustalar Samarqandni o'z davrining eng go'zal shahriga aylantirdi. 1371-yilda shahar devor va xandaq bilan o'ralib, \"hisor\" deb ataldi; uning maydoni taxminan 500 gektar bo'lib, oltita darvozasi bo'lgan. Hofizi Abru yozishicha, mahalla va ko'chalarda oqar suv, deyarli har bir hovlida hovuz va daraxt bo'lgani uchun Samarqand \"Jannat ad-dunyo\" deb atalgan. Bu davrning eng katta yutug'i — me'moriy majmualarning shakllanishi bo'ldi. Ikki qavatli gumbazlar ko'tarildi, binolar ulkanlashdi, fasadlar feruza va ko'k rangli koshinlar, murakkab geometrik naqshlar bilan bezatildi. Temur davrida ko'k va zarhal ranglar ustun bo'lsa, Ulug'bek davriga oq fonda ko'k naqshlar xos edi.",
        "## Oqsaroy",
        "Abdurazzoq Samarqandiyning yozishicha, 1379-yilda Xorazmdan keltirilgan ustalar Keshda yangi saroy qurishga jalb qilingan. Oqsaroy qurilishi 1380-yil bahorida boshlandi va 1404-yilda Klavixo kelganda ham davom etayotgan edi. Manbalarga ko'ra, saroyning dastlabki balandligi 70 metrdan oshgan, hozir saqlangan peshtoq qismi 38 metr. Peshtoq ravog'ining eni 22,5 metr bo'lgan. Kirish ravog'ida sher va quyosh tasviri hamda Temur davlatining ramzi — uch halqa tasvirlangan. Nizomiddin Shomiy uning ravoqlari yulduzlarga yetadi, deb ta'riflagan. Oqsaroyda 1973–1975-yillarda arxeologik tadqiqotlar o'tkazilgan, 2002-yilda Shahrisabzning 2700 yilligi munosabati bilan ta'mirlangan.",
        "## Binokorlik va bezak",
        "Temur qurilish sifatiga qattiq talab qo'ygan: Klavixoning guvohligicha, u Go'ri Amir gumbazidan qoniqmay, uni qayta qurdirgan, jome masjid peshtog'ini ham qayta ko'tartirgan. Bibixonim jome masjidining balandligi 33 metrga yetgan. Asosiy material ganch-ohak bilan mahkamlangan pishiq g'isht bo'lgan; gumbazlar sirli parchin, devorlar mozaika va marmar bilan qoplangan. G'isht teruvchi usta \"banno\", parchin va girih bilan pardozlovchi esa \"ustod\" deb atalgan. Bezakda kufiy yozuvlar, girih, islimiy naqshlar qo'llangan. Shams Abdulvahob Sheroziy, Tojuddin Isfahoniy kabi usta me'morlar mashhur bo'lgan. Temuriylar me'morchiligi keyinchalik Markaziy Osiyo, Eron va Hindistondagi me'morchilik maktablari uchun asos bo'ldi.",
    ],
}

TOPICS = [
    topic(21, "Amir Temur va temuriylar davrida iqtisodiy munosabatlar", TEXT[21], [
        tf("Hosil pishmasdan soliq yig'ish man etilgan.", "T", "Soliq yilda uch muddatda yig'ilgan."),
        tf("\"Fulusi adliya\" Ulug'bekning pul islohoti bilan bog'liq.", "T", "1428-yilgi islohot."),
        tf("Tarxonlik yorlig'i egasi ikki baravar ko'p soliq to'lagan.", "F", "U soliq va majburiyatlardan ozod qilingan."),
        tf("Temuriylar davrida barcha yerlar xususiy mulk bo'lgan.", "F", "Yerning eng katta qismi davlat mulki edi."),
        mcq("Temur davridagi 1,5 grammli kumush tanga qanday atalgan?", ["Miri", "Fulus", "Dinor", "Tilla"], "\"Miri\" — \"amir\" unvonidan."),
        mcq("Urush paytida olinadigan favqulodda soliq qanday atalgan?", ["Avorizot", "Xiroj", "Tamg'a", "Zakot"], "Avorizot."),
        mcq("Xizmat evaziga meros qilib beriladigan yer qanday atalgan?", ["Suyurg'ol", "Vaqf", "Mulki devoniy", "Jamoa yeri"], "Suyurg'ol."),
        mcq("Araks daryosidan qazilgan kanal qaysi?", ["Barlos kanali", "Angor kanali", "Eski Anhor", "Dargom"], "1401-yilda qazilgan."),
    ], terms=[
        ("Xiroj", "yer solig'i"),
        ("Tamg'a", "savdo boji"),
        ("Fulus", "mis chaqa pul"),
        ("Avorizot", "favqulodda soliq"),
        ("Suyurg'ol", "meros qilib beriladigan in'om yer"),
        ("Tarxon", "soliqlardan ozod mulkdor"),
        ("Vaqf", "diniy muassasalarga tegishli mulk"),
    ], dates=[
        ("1401-yil", "Barlos kanali qazildi"),
        ("1428-yil", "Ulug'bekning pul islohoti"),
    ], people=[
        ("Saroymulkxonim", "Temurning rafiqasi"),
        ("Abdurazzoq Samarqandiy", "tarixchi"),
    ]),

    topic(22, "Ikkinchi Renessans asoschilari", TEXT[22], [
        tf("\"Renessans\" so'zi \"uyg'onish\" ma'nosini beradi.", "T", "Fransuzcha so'z."),
        tf("Temuriylar davrida madrasalarda faqat diniy fanlar o'qitilgan.", "F", "Matematika, astronomiya, tarix kabi dunyoviy fanlar ham o'qitilgan."),
        tf("Ulug'bek davrida madrasa ta'limi uch bosqichdan iborat bo'lgan.", "T", "Jami taxminan 8 yil."),
        tf("Samarqanddagi \"Dor ush-shifo\"ga Ibn Sino rahbarlik qilgan.", "F", "Unga Mir Sayyid Sharif Sheroziy rahbarlik qilgan."),
        mcq("Ulug'bek Kirmondan qaysi tabibni taklif qilgan?", ["Burhoniddin Nafis Kirmoniy", "Tojiddin Hakim", "Abu Bakr Roziy", "Mir Sayyid Sharif"], "U dori tayyorlash haqida kitob yozgan."),
        mcq("Ko'z kataraktasini operatsiya qilgan jarroh kim?", ["Tojiddin Hakim", "Ali Qushchi", "Qozizoda Rumiy", "Jamshid Koshiy"], "Tojiddin Hakim."),
        mcq("Navoiy tabiblar haqidagi fikrlarini qaysi asarida bayon qilgan?", ["\"Mahbub ul-qulub\"", "\"Xamsa\"", "\"Majolis un-nafois\"", "\"Hiloliya\""], "Unda maxsus bob bor."),
        mcq("Ulug'bek davrida madrasada ma'ruza guruhida taxminan necha talaba bo'lgan?", ["70", "10", "500", "1000"], "Amaliy darslar 10–15 kishilik bo'lgan."),
    ], terms=[
        ("Renessans", "uyg'onish, madaniy yuksalish davri"),
        ("Mudarris", "madrasa o'qituvchisi"),
        ("Sardoba", "yo'l bo'yidagi gumbazli suv ombori"),
        ("Munajjim", "astronom"),
    ], dates=[
        ("XIV–XV asrlar", "Temuriylar renessansi"),
    ], people=[
        ("G'iyosiddin Jamshid Koshiy", "matematik va astronom"),
        ("Ali Qushchi", "astronom"),
        ("Mir Sayyid Sharif Sheroziy", "tabib"),
        ("Gavharshod begim", "Shohruxning rafiqasi, ilm homiysi"),
    ]),

    topic(23, "Temuriylar davri me'morchiligi", TEXT[23], [
        tf("Oqsaroy qurilishi 1380-yilda boshlangan.", "T", "Keshda, 1380-yil bahorida."),
        tf("Temur davrida Samarqand \"Jannat ad-dunyo\" deb atalgan.", "T", "Hofizi Abru shunday yozgan."),
        tf("Klavixo kelganda Oqsaroy allaqachon to'liq qurib bitkazilgan edi.", "F", "1404-yilda ishlar hali davom etayotgan edi."),
        tf("G'isht teruvchi usta \"ustod\" deb atalgan.", "F", "U \"banno\" deb atalgan, pardozlovchi esa \"ustod\"."),
        mcq("Oqsaroy qaysi shaharda joylashgan?", ["Shahrisabz", "Samarqand", "Buxoro", "Hirot"], "Kesh — hozirgi Shahrisabz."),
        mcq("Temur davlatining ramzi qanday belgi edi?", ["Uch halqa", "Yarim oy", "Ikki boshli burgut", "Besh yulduz"], "Uch halqa."),
        mcq("Ulug'bek davri bezaklariga qaysi uslub xos?", ["Oq fonda ko'k naqsh", "Qizil-yashil naqsh", "Faqat oq ganch", "Qora-oltin naqsh"], "Xitoy chinnisiga o'xshash uslub."),
        mcq("Temur qaysi binoning gumbazidan qoniqmay, uni qayta qurdirgan?", ["Go'ri Amir", "Oqsaroy", "Ko'ksaroy", "Shohizinda"], "Klavixo shunday yozgan."),
    ], terms=[
        ("Peshtoq", "binoning baland old qismi"),
        ("Girih", "geometrik naqsh"),
        ("Islimiy", "o'simliksimon naqsh"),
        ("Koshin", "sirlangan bezak plitkasi"),
        ("Banno", "g'isht teruvchi usta"),
        ("Hisor", "devor bilan o'ralgan shahar qismi"),
    ], dates=[
        ("1371-yil", "Samarqand devor bilan o'raldi"),
        ("1380-yil", "Oqsaroy qurilishi boshlandi"),
        ("1404-yil", "Klavixo Oqsaroyni ko'rdi"),
    ], people=[
        ("Hofizi Abru", "tarixchi"),
        ("Muhammad Yusuf Tabriziy", "Oqsaroy ustasi"),
        ("Shams Abdulvahob Sheroziy", "me'mor"),
    ]),
]
