"""10-sinf «O'zbekiston tarixi» (2022) — 6–13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 19–43 yosh darslikda 1914-yilgi yevropaliklar safarbarligiga nisbatan aytilgan; aslida bu 1916-yil 25-iyundagi mahalliy
  erkaklarni front orti ishlariga olish haqidagi farmondagi yosh chegarasi.
- Italiya 1914-yilda urushga kirmagan, 1915-yilda Antanta tomoniga o'tgan.
- Ulug'bek rasadxonasini 1908-yilda V. Vyatkin topgan (darslikda ismi yo'q).
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. XIX asr oxiri – XX asr boshlarida Turkiston, Buxoro va Xiva"

TEXT = {
    6: [
        "## Urush boshlanishi",
        "1914-yilda Birinchi jahon urushi boshlandi. Rossiya Angliya va Fransiya bilan birga Antantada, Germaniya va Avstriya-Vengriyaga qarshi jang qildi. Urush jami 38 davlatni qamrab oldi. Turkiston jang maydonidan uzoq bo'lsa ham, imperiyaning xomashyo bazasi sifatida urushga tortildi.",
        "## Safarbarlik",
        "Turkistondan frontga dastlab faqat yevropalik aholi chaqirildi. Hukumat mahalliy aholiga ishonmagani uchun ularni qo'shinga olmadi, lekin urush og'irligi ularning ham yelkasiga tushdi. 1914-yilda o'lkada favqulodda muhofaza holati e'lon qilindi: tartibni buzganlar jarima to'lar yoki uch oygacha qamalardi.",
        "## Iqtisodiy qiyinchilik",
        "Harbiy xarajatlar uchun soliqlar oshirildi. Hukumat paxtaga qat'iy past narx belgiladi, boshqa mollar narxi esa tez ko'tarildi. Bu pul dehqonning xarajatini ham qoplamasdi. Non va boshqa oziq-ovqat qimmatlashdi, ko'p oila qarzga botdi. Aholidan ot, arava, kiyim-kechak va pul ham yig'ildi. Shunday sharoitda qashshoqlik va norozilik kundan kunga ortdi.",
        "## Mardikorlik farmoni",
        "Frontda talafot ko'paygach, istehkom qurish, yo'l tuzatish va yuk tashishga ishchi yetishmay qoldi. 1916-yil 25-iyunda podsho Turkiston, Sibir va Kavkazning mahalliy aholisidan 19 yoshdan 43 yoshgacha bo'lgan erkaklarni front ortidagi ishlarga olish haqida farmon chiqardi. Xalq ularni mardikor deb atadi. Dala ishlari qizigan paytda oilalar boquvchisiz qolishi katta g'azabga sabab bo'ldi.",
    ],
    7: [
        "## Adolatsiz ro'yxatlar",
        "Mardikorga olinadiganlar soni viloyatlarga taqsimlandi. Farg'onada har besh xonadondan bir kishi olinardi. Ro'yxatni mahalliy amaldorlar tuzdi: boylar pora berib o'g'lini olib qolar, kambag'alning esa yolg'iz boquvchisi ham yozilardi.",
        "## Norozilikning yoyilishi",
        "1916-yil iyulda Samarqand yaqinidagi Urgut va Dahbedda, Toshkentda va Farg'ona vodiysida odamlar mahkamalarga bostirib kirib, ro'yxatlarni yirtdi, amaldorlarni kaltakladi. Noroziliklarda ayollar ham faol qatnashdi: ular o'g'li va erini bermaslikka qasam ichishdi.",
        "## Jizzax qo'zg'oloni",
        "Eng katta qo'zg'olon Jizzaxda bo'ldi. Hunarmandlar oqsoqoldan ro'yxatni talab qildi, u esa odamlarni haqorat qildi. G'azablangan xalq ketmon va tayoq bilan Yangi shahar tomon yurdi, atrof qishloqlarga ham qo'zg'olon yoyildi, ma'muriy binolarga hujum qilindi. Jizzaxdagi harakatga Nazirxo'ja eshon yetakchilik qildi. Qo'zg'olonchilar temiryo'l va telegraf simlarini ham buzib, qo'shin kelishini to'xtatmoqchi bo'ldi.",
        "## Bostirilishi",
        "Turkistonda harbiy holat e'lon qilindi. Jazo otryadi to'p va pulemyot bilan Jizzaxga kirdi, qishloqlarga o't qo'ydi, aholini cho'lga haydadi. Rahbarlar qatl etildi yoki surgun qilindi, ekinzorlar nobud bo'ldi.",
        "## Ahamiyati",
        "Qo'zg'olonchilarning zamonaviy quroli, harbiy tajribasi va yagona markazi yo'q edi. Shunga qaramay, bu mustamlaka davridagi eng yirik chiqish bo'lib, hukumatni sarosimaga soldi va mardikorlikka olish shartlarini bir oz yumshatishga majbur qildi.",
    ],
    8: [
        "## Amirlik iqtisodiyoti",
        "Rossiyaga qaram bo'lgan Buxoro ichki ishlarda o'z amirini saqlab qoldi. Aholining ko'pchiligi dehqonchilik bilan shug'ullanardi. Buxoro, Qarshi, Chorjo'y, Kitob va Shahrisabz savdo-hunarmandchilik markazlari edi. Buxoro gilami, zardo'zligi, kandakorligi va matolari chet elda ham xaridorgir edi. Amir Abdulahad va undan keyin Olimxon rus banklarida katta mablag' saqlar, qorako'l savdosidan foyda ko'rardi.",
        "## Soliq zulmi va qo'zg'olonlar",
        "Ko'plab soliqlar dehqon va hunarmandni qashshoqlashtirdi. 1885-yilda Baljuvonda mo'l hosil yig'ilgach, soliqchilar o'tgan kamhosil yillar uchun ham xiroj talab qildi. Dehqonlar qo'zg'oldi, lekin amir lashkari ularni yengib, rahbarlarini qatl etdi. 1888-yilda Ko'lobdagi chiqish ham bostirildi.",
        "## Temiryo'l va Yangi Buxoro",
        "1888-yilda amirlik hududidan temiryo'l o'tdi. Buxorodan 15 kilometrcha narida Yangi Buxoro — hozirgi Kogon shahri qurildi. U yerda Rossiya siyosiy agenti qarorgohi, davlat banki bo'limi, paxta tozalash zavodi va telefon aloqasi paydo bo'ldi. Amirlik Rossiya bozoriga bog'lanib qoldi. Shu tufayli paxta va qorako'l teri Rossiyaga tez tashiladigan, u yerdan fabrika mollari keladigan bo'ldi.",
        "## Ta'lim",
        "Boshlang'ich ta'limni maktablar, yuqori ta'limni madrasalar berardi. Buxoroda 350 ga yaqin an'anaviy maktab bor edi, ular masjidlar qoshida, vaqf va ota-onalar mablag'i hisobiga ishlardi. Qizlarni otinoyilar alohida o'qitardi. 1890-yillardan rus-tuzem maktablari ham ochildi.",
    ],
    9: [
        "## 1873-yildan keyingi ahvol",
        "Xiva xonligi unumdor yerlarining bir qismidan ayrildi va Rossiyaga tovon to'lashi kerak edi. Xon xazinasi bo'shagani uchun eski soliqlar oshirildi, yangilari joriy etildi. Amudaryoning o'ng sohilida Rossiya ma'muriyati Amudaryo bo'limini tuzdi va Petroaleksandrovsk istehkomini qurdi.",
        "## Dehqonchilik va hunarmandchilik",
        "Asosiy ekin g'alla edi, Rossiya bilan savdo kuchaygach, paxta maydonlari kengaydi. Deyarli har qishloqda ko'nchi, etikchi, bo'zchi va juvozchi bor edi. Uylarda ip yigirilar, gilam va kigiz to'qilardi.",
        "## Shaharlar",
        "Savdo rivoji natijasida Xiva, Yangi Urganch, Qo'ng'irot, Toshhovuz va Gurlan o'sdi. Yangi Urganchda rus va mahalliy tadbirkorlarning idoralari, paxta tozalash korxonalari ishladi. Rus sarmoyasi mahalliy boylar bilan hamkorlik qilardi. Yangi Urganch xonlikning asosiy savdo darvozasiga aylandi.",
        "## Qoraqalpoqlar",
        "Xonlik tarkibidagi qoraqalpoq urug'larini xon tasdiqlagan biylar boshqarardi, barcha urug'lar ustidan beklarbegi turardi. Ular chorvachilik, dehqonchilik va baliqchilik bilan shug'ullandi, o'tov jihozlari, gilam va kashtasi bilan nom qozondi. Amudaryoning Rossiyaga o'tgan o'ng sohilida zulm kuchaygach, Bobo Go'klan boshchiligida qo'zg'olon ko'tarildi.",
        "## Madaniy boyliklarning olib ketilishi",
        "1873-yilda Kaufman Xiva saroy kutubxonasidan uch yuzga yaqin qo'lyozma va ko'plab nodir kitoblarni Peterburgga jo'natdi. Muhammad Rahimxon II esa qaramlik sharoitida ham adabiyot, musiqa va kitob bosishga homiylik qildi.",
    ],
    10: [
        "## Ta'lim",
        "XIX asr oxirida qoraqalpoqlar yashaydigan yerlarda yuzlab maktab va bir necha madrasa bor edi. Eng kattalari Qoraqum eshon va Tosh madrasasi hisoblanardi. O'quvchilar avval arab tili grammatikasini, keyin diniy-huquqiy bilimlarni o'rganardi. Ba'zilar o'qishni Xiva va Buxoroda davom ettirardi.",
        "## Mumtoz shoirlar",
        "Kunxo'ja (1799–1880) oddiy ovul ahlining mehnatini kuyladi va adolatsizlikni qoraladi. Ajiniyoz (1824–1878) Xivadagi Sherg'ozixon madrasasida o'qigan, Zevar taxallusi bilan yozgan. \"Bo'zatov\" asarida u xalqining majburan ko'chishi iztirobini tasvirladi. Uning 100 ga yaqin she'ri bizgacha yetib kelgan. Ajiniyoz aytishuvlari ham xalq orasida mashhur bo'lgan.",
        "## Berdaq",
        "Berdaq (1827–1900) yigirma yoshidan she'r yozib, yarim asr ijod qildi. \"Xalq uchun\" she'rida u yaxshi inson el manfaati uchun yashashi kerakligini aytadi, zolim amaldorlarni tanqid qiladi. U qoraqalpoq adabiyotining asoschisi sanaladi. Uning tarixiy dostonlari xalqning kelib chiqishi va erk uchun kurashini yoritadi.",
        "## Xalq og'zaki ijodi",
        "To'y va bayramlar baxshilarsiz o'tmasdi. O'mirbek laqqi latifalari ochko'z va zolimlarni kulgi ostiga olardi. Eng mashhur doston — \"Qirq qiz\"da Guloyim va qirq dugonasi qal'a quradi, Sarkubni bosib olgan dushmanga qarshi jang qilib, asirlarni ozod etadi. Unga xorazmlik Arslon yordam beradi. Dostonning bosh g'oyasi — vatanga muhabbat va ayol jasorati.",
    ],
    11: [
        "## \"Jadid\" so'zi",
        "\"Jadid\" arabcha \"yangi\" degani. XIX asr oxirida mustamlaka zulmi va qoloqlikni ko'rgan ziyolilar xalqni ma'rifat orqali uyg'otishga kirishdi. Ular o'zbek jamiyatidagi zararli odatlarni tanqid qilib, dunyoviy va diniy bilimni birga o'qitishni taklif etdi.",
        "## G'aspirali ta'siri",
        "Harakat g'oyalarini qrimtatar ma'rifatparvari Ismoil G'aspirali (1851–1914) yoydi. Uning \"Tarjimon\" gazetasi butun turkiy dunyoda o'qilardi. 1893-yilda u Toshkent, Samarqand va Buxoroga keldi.",
        "## Yangi usul maktablari",
        "Bu maktablarda bolalar harfni tovushi bilan tez o'rganar, sinflarga bo'linar, hisob, geografiya va tarix o'qirdi. 1898-yilda Qo'qonda Salohiddin domla, 1899-yilda Toshkentda Mannon qori maktab ochdi. Hukumat xavfsirab, 1909-yildan ruxsatnoma olishni majburiy qildi. Jadidlar darslik yozdi, gazeta chiqardi, kutubxona va teatr ochdi.",
        "## Turkiston, Buxoro va Xiva jadidlari",
        "Buxoroda mutaassib ulamolar va amir qarshiligi sabab sharoit eng og'ir edi, 1910-yildan harakat yashirin siyosiy tashkilot tusini oldi. Xivada bosh vazir Islomxo'ja boshchiligidagi o'ng oqim xon hokimiyatini saqlagan holda islohot qilishni, qozikalon Bobooxun Salimov boshchiligidagi so'l oqim esa xalqni siyosiy faollashtirishni istadi.",
        "## Ikki bosqich",
        "Jadidchilik avval ma'rifatparvarlik harakati edi, 1917-yilga kelib muxtoriyat va huquq uchun kurashuvchi siyosiy harakatga aylandi. Jadidlarning asosiy maqsadi milliy davlatchilikni tiklash va jamiyatni yangilash edi.",
    ],
    12: [
        "## Mahmudxo'ja Behbudiy",
        "Samarqandlik Behbudiy (1875–1919) \"jadidlar otasi\" deb tan olinadi. U yangi maktab, \"Behbudiya\" kutubxonasi va nashriyot tashkil etdi, \"Padarkush\" dramasini yozdi. Uning \"Haq olinur, berilmas!\" shiori mashhur. 1913-yilda u \"Samarqand\" gazetasi va \"Oyina\" jurnalini chiqara boshladi.",
        "## Munavvarqori va Avloniy",
        "Munavvarqori Abdurashidxonov (1878–1931) Toshkentda yangi maktablar ochdi va \"Adibi avval\" darsligini yozdi. Abdulla Avloniy 1907-yilda \"Shuhrat\" gazetasini chiqardi, \"Turkiy guliston yoxud axloq\" kitobini yaratdi, \"Turon\" teatr truppasini tuzdi. 1914-yilda Toshkentda \"Sadoi Turkiston\" gazetasi nashr qilindi, Avloniy va Munavvarqori unga maqolalar yozdi.",
        "## Boshqa namoyandalar",
        "Farg'ona vodiysida Hamza, Ibrat va Cho'lpon, Buxoroda Fitrat, Sadriddin Ayniy va Fayzulla Xo'jayev, Xivada Polvonniyoz hoji Yusupov faollik ko'rsatdi. Ubaydullaxo'ja Asadullaxo'jayev birinchi o'zbek advokatlaridan bo'lib, Lev Tolstoy bilan xat yozishgan.",
        "## Chet elda o'qitish",
        "Buxoroda 1908-yilda tuzilgan \"Tarbiyai atfol\" (\"Bolalar tarbiyasi\") jamiyati 1911-yilda 15, 1912-yilda 30 talabani Turkiyaga yubordi. Andijonlik boy Mirkomil Mirmo'minboyev ta'limga katta mablag' ajratdi.",
        "## Siyosatga o'tish",
        "1917-yilgi fevral inqilobidan keyin jadidlar Dumada mahalliy aholiga adolatli o'rin, matbuot erkinligi va boshqaruv islohotini talab qildi. \"Sho'royi islomiya\" kabi tashkilotlar tuzildi. Ularning ko'pchiligi keyinchalik sovet qatag'oni qurboni bo'ldi.",
    ],
    13: [
        "## Ilmiy muassasalar",
        "1870-yilda Toshkentda xalq kutubxonasi, 1876-yilda muzey ochildi. Rus olimlari Semyonov-Tyanshanskiy va Seversev Tyanshan va Pomirni o'rgandi. Imperiya bunda avvalo o'lka boyliklaridan foydalanishni ko'zlagan edi. 1908-yilda Samarqandda Ulug'bek rasadxonasining qoldiqlari topildi. Mulla Olim Mahdum hoji \"Tarixi Turkiston\" asarini o'zbek tilida bosmadan chiqardi.",
        "## Adabiyot",
        "Muqimiy, Furqat, Zavqiy va Avaz O'tar hajviya va lirikasida zulm va nohaqlikni qoraladi. Anbar otin ayollar huquqsizligi haqida yozdi. Abdulla Qodiriy va boshqa jadidlar o'zbek nasriga asos soldi. Furqat gazetalarda maqola chiqarib, o'zbek publitsistikasiga ham hissa qo'shdi.",
        "## Teatr va kino",
        "1914-yilda Toshkentda \"Turon\" truppasi Behbudiyning \"Padarkush\" dramasini sahnalashtirdi. Behbudiy teatrni \"ibratxona\" deb atagan edi. Xivalik Xudoybergan Devonov birinchi o'zbek fotografi va kinooperatori bo'ldi, unga Muhammad Rahimxon II homiylik qildi.",
        "## Musiqa, me'morchilik, tibbiyot",
        "Maqom san'ati ustoz-shogird an'anasida saqlandi, Xorazm maqomlari xon farmoni bilan himoyaga olindi. Buxorodagi Sitorai Mohi Xosa saroyida usta Shirin Murodov ganch naqshlarida Sharq va Yevropa uslublarini uyg'unlashtirdi. Xalqni an'anaviy tabib, siniqchi va doyalar davolardi. 1912-yilda Qo'qonda ilk futbol jamoasi tuzildi. Miniatyura, xattotlik va kitob bezash san'ati Buxoro hamda Xivada davom etdi. Shu davrda ochilgan rus kasalxonalari kam bo'lib, asosan yangi shaharlarda joylashgan edi.",
    ],
}

TOPICS = [
    topic(6, "Birinchi jahon urushining boshlanishi va uning Turkistonga ta'siri", TEXT[6], [
        tf("1914-yilda Turkistonda favqulodda muhofaza holati e'lon qilingan.", "T", "Tartibni buzganlar jazolangan."),
        tf("Paxta narxi urush yillarida dehqonga foydali bo'lgan.", "F", "Past qat'iy narx xarajatni ham qoplamagan."),
        tf("Mahalliy aholi 1914-yildan frontda jang qilgan.", "F", "Ular qo'shinga olinmagan."),
        tf("Mardikorlar front ortidagi ishlarga olingan.", "T", "Istehkom, yo'l, yuk tashish."),
        mcq("Mardikorlik farmoni qachon chiqdi?", ["1916-yil 25-iyun", "1914-yil 1-avgust", "1917-yil 2-mart", "1915-yil 23-may"], "Podsho Nikolay II farmoni."),
        mcq("Farmon qaysi yoshdagi erkaklarga tegishli edi?", ["19–43", "16–30", "21–35", "18–60"], "Mahalliy aholi vakillari."),
        mcq("Rossiya urushda qaysi ittifoqda edi?", ["Antanta", "Uchlar ittifoqi", "Bolqon ittifoqi", "Betaraf edi"], "Angliya va Fransiya bilan."),
        mcq("Urushda nechta davlat qatnashgan?", ["38", "12", "20", "55"], "Birinchi jahon urushi."),
    ], terms=[
        ("Mardikor", "front orti ishlariga majburan olingan ishchi"),
        ("Safarbarlik", "aholini urush ehtiyojiga jalb qilish"),
    ], dates=[
        ("1914-yil", "Birinchi jahon urushi boshlandi"),
        ("1916-yil 25-iyun", "mardikorlik farmoni"),
    ]),

    topic(7, "Turkistonda 1916-yilgi qo'zg'olonning boshlanishi", TEXT[7], [
        tf("Mardikorlik ro'yxatlari adolatli tuzilgan.", "F", "Boylar pora berib qutulgan."),
        tf("Eng yirik qo'zg'olon Jizzaxda bo'lgan.", "T", "U \"Jizzax fojiasi\" deb ham ataladi."),
        tf("Qo'zg'olondan keyin qishloqlarga o't qo'yilgan.", "T", "Jazo otryadi tomonidan."),
        tf("Qo'zg'olonchilar to'p va pulemyot bilan qurollangan edi.", "F", "Ularda ketmon va tayoqlar bor edi."),
        mcq("Qo'zg'olon qaysi yilda bo'lgan?", ["1916", "1898", "1917", "1892"], "Iyul oyida avj olgan."),
        mcq("Odamlar mahkamalarda nimani yo'q qildi?", ["Mardikorlar ro'yxatini", "Soliq pullarini", "Maktab kitoblarini", "Xaritalarni"], "Norozilik belgisi."),
        mcq("Farg'onada har necha xonadondan bir kishi olinardi?", ["Besh", "Ikki", "O'n", "Yigirma"], "Darslik ma'lumoti."),
        mcq("Mag'lubiyat sabablaridan biri qaysi?", ["Yagona markaz va tajriba yo'qligi", "Xalq qatnashmagani", "Chet el aralashuvi", "Qishning sovug'i"], "Qurol ham teng emas edi."),
    ], terms=[
        ("Harbiy holat", "hokimiyat harbiylarga o'tadigan favqulodda tartib"),
        ("Jazo otryadi", "qo'zg'olonni bostirishga yuborilgan qo'shin"),
    ], dates=[("1916-yil iyul", "Jizzax qo'zg'oloni")]),

    topic(8, "XIX asrning ikkinchi yarmi – XX asrning boshlarida Buxoro amirligi", TEXT[8], [
        tf("Baljuvonda 1885-yilda dehqonlar qo'zg'olgan.", "T", "O'tgan yillar xiroji ham talab qilingani uchun."),
        tf("Yangi Buxoro — hozirgi Kogon.", "T", "Temiryo'l stansiyasi atrofida qurilgan."),
        tf("Buxoroda qizlar umuman o'qimagan.", "F", "Ularni otinoyilar o'qitgan."),
        tf("Temiryo'l amirlikni Rossiya bozoridan uzib qo'ygan.", "F", "Aksincha, bog'lagan."),
        mcq("Amirlik hududidan temiryo'l qachon o'tdi?", ["1888-yil", "1868-yil", "1905-yil", "1920-yil"], "Yangi Buxoro stansiyasi qurildi."),
        mcq("Buxoroda taxminan nechta maktab bo'lgan?", ["350", "50", "1000", "18"], "An'anaviy boshlang'ich maktablar."),
        mcq("Yangi Buxoroda kimning qarorgohi bor edi?", ["Rossiya siyosiy agentining", "Xiva xonining", "Ingliz elchisining", "General-gubernatorning"], "U amirni nazorat qilgan."),
        mcq("1888-yilgi qo'zg'olon qayerda bo'lgan?", ["Ko'lobda", "Jizzaxda", "Andijonda", "Xivada"], "Amir lashkari bostirgan."),
    ], terms=[
        ("Otinoyi", "qizlarni o'qitgan ayol muallima"),
        ("Tranzit savdo", "boshqa davlat hududi orqali o'tadigan savdo"),
        ("Kandakorlik", "metallga naqsh o'yish san'ati"),
    ], dates=[
        ("1885-yil", "Baljuvon qo'zg'oloni"),
        ("1888-yil", "temiryo'l va Ko'lob qo'zg'oloni"),
    ]),

    topic(9, "XIX asrning ikkinchi yarmi – XX asrning boshlarida Xiva xonligi", TEXT[9], [
        tf("1873-yildan keyin Xivada soliqlar kamaygan.", "F", "Tovon sabab oshirilgan."),
        tf("Qoraqalpoq urug'larini biylar boshqargan.", "T", "Xon yorlig'i bilan tasdiqlangan."),
        tf("Kaufman Xiva kutubxonasidan qo'lyozmalarni olib ketgan.", "T", "Uch yuzga yaqin."),
        tf("Yangi Urganch savdo markaziga aylangan.", "T", "Unda rus va mahalliy firmalar ishlagan."),
        mcq("Xivada asosiy ekin qaysi edi?", ["G'alla", "Choy", "Tamaki", "Shakarqamish"], "Paxta maydoni keyin kengaydi."),
        mcq("Qoraqalpoqlar qo'zg'oloniga kim boshchilik qildi?", ["Bobo Go'klan", "Junaydxon", "Yetimxon", "Berdaq"], "Amudaryo o'ng sohilida."),
        mcq("Barcha qoraqalpoq urug'lari ustidan turgan lavozim nima?", ["Beklarbegi", "Qo'shbegi", "Mehtar", "Mirob"], "XIX asr ikkinchi yarmida joriy etilgan."),
        mcq("Xonlik nima uchun tovon to'lagan?", ["Gandimiyon shartnomasi sabab", "Buxoro bilan urush sabab", "Eron talabi bilan", "Temiryo'l uchun"], "1873-yilgi mag'lubiyat."),
    ], terms=[
        ("Biy", "urug' boshlig'i va sudyasi"),
        ("Juvozchi", "yog' chiqaruvchi usta"),
        ("Shayqalta", "qoraqalpoqlarning choy solinadigan bezakli xaltasi"),
    ], dates=[("1873-yil", "Xiva Rossiyaga qaram bo'ldi")], people=[
        ("Muhammad Rahimxon II", "Xiva xoni, Feruz taxallusli shoir"),
    ]),

    topic(10, "XIX asr ikkinchi yarmi – XX asr boshlarida qoraqalpoqlar madaniyati", TEXT[10], [
        tf("Ajiniyoz Zevar taxallusi bilan yozgan.", "T", "Sherg'ozixon madrasasida o'qigan."),
        tf("\"Qirq qiz\" dostonining bosh qahramoni Guloyim.", "T", "Qirq dugonasi bilan vatanni himoya qiladi."),
        tf("Berdaq XX asr o'rtalarida yashagan.", "F", "1827–1900-yillarda yashagan."),
        tf("O'mirbek laqqi — tarixiy xon.", "F", "U latifalar qahramoni."),
        mcq("\"Xalq uchun\" she'rini kim yozgan?", ["Berdaq", "Ajiniyoz", "Kunxo'ja", "Furqat"], "Qoraqalpoq adabiyoti asoschisi."),
        mcq("\"Bo'zatov\" asari nima haqida?", ["Xalqning ko'chish iztirobi", "Baliq ovi", "Madrasa hayoti", "Xon saroyi to'yi"], "Ajiniyoz asari."),
        mcq("Guloyimga kim yordam beradi?", ["Arslon", "Sarkub", "O'mirbek", "Qoraqum eshon"], "Xorazmlik bahodir."),
        mcq("Qoraqalpoqlarning yirik madrasasi qaysi?", ["Qoraqum eshon", "Ko'kaldosh", "Sherdor", "Mir Arab"], "Berdaq ham shu yerda o'qigan."),
    ], terms=[
        ("Doston", "qahramonlik haqidagi katta she'riy asar"),
        ("Baxshi", "doston kuylovchi san'atkor"),
        ("Laqqi", "hazilkash, so'zga chechan"),
    ], people=[
        ("Kunxo'ja", "shoir, 1799–1880"),
        ("Ajiniyoz", "shoir, 1824–1878"),
        ("Berdaq", "shoir, 1827–1900"),
    ]),

    topic(11, "Turkistonda jadidchilik harakati", TEXT[11], [
        tf("\"Jadid\" so'zi \"yangi\" degan ma'noni bildiradi.", "T", "Arabcha so'z."),
        tf("G'aspirali \"Tarjimon\" gazetasini chiqargan.", "T", "U butun turkiy dunyoga tarqalgan."),
        tf("Mustamlaka hukumati jadid maktablarini qo'llab-quvvatlagan.", "F", "1909-yildan ruxsatnoma talab qilgan."),
        tf("Jadidchilik boshidan qurolli harakat bo'lgan.", "F", "Ma'rifatparvarlikdan boshlangan."),
        mcq("G'aspirali Turkistonga qachon kelgan?", ["1893-yil", "1884-yil", "1909-yil", "1917-yil"], "Toshkent, Samarqand va Buxoroda bo'lgan."),
        mcq("Xiva jadidlarining o'ng oqimiga kim boshchilik qildi?", ["Islomxo'ja", "Bobooxun Salimov", "Fitrat", "Behbudiy"], "Xonlikning bosh vaziri."),
        mcq("Jadidlar taraqqiyotning asosiy yo'li deb nimani bildi?", ["Ta'limni", "Urushni", "Ko'chishni", "Soliqni"], "Ma'rifat orqali mustaqillik."),
        mcq("Qayerda jadidlar sharoiti eng og'ir edi?", ["Buxoroda", "Toshkentda", "Samarqandda", "Qo'qonda"], "Amir va mutaassiblar qarshiligi."),
    ], terms=[
        ("Jadidchilik", "yangilanish va ma'rifat harakati"),
        ("Usuli jadid", "tovush usulida o'qitadigan yangi maktab tartibi"),
        ("Mutaassib", "eskilikka qattiq yopishgan odam"),
    ], dates=[
        ("1893-yil", "G'aspirali Turkistonda"),
        ("1909-yil", "maktablarga ruxsatnoma joriy etildi"),
    ], people=[
        ("Ismoil G'aspirali", "jadidchilik asoschisi"),
        ("Islomxo'ja", "Xiva bosh vaziri, islohotchi"),
        ("Bobooxun Salimov", "Xiva jadidi, qozikalon"),
    ]),

    topic(12, "Jadidchilik harakati namoyandalari va ularning faoliyati", TEXT[12], [
        tf("\"Padarkush\" muallifi — Behbudiy.", "T", "Birinchi o'zbek dramalaridan."),
        tf("\"Tarbiyai atfol\" talabalarni Turkiyaga yuborgan.", "T", "1911 va 1912-yillarda."),
        tf("Avloniy Buxoro amiri saroyida xizmat qilgan.", "F", "Toshkentda muallim va muharrir bo'lgan."),
        tf("Jadidlar 1917-yildan keyin siyosatdan chetda qolgan.", "F", "Ular siyosiy talablar bilan chiqqan."),
        mcq("\"Turkiy guliston yoxud axloq\" muallifi kim?", ["Abdulla Avloniy", "Munavvarqori", "Fitrat", "Hamza"], "Axloq darsligi."),
        mcq("\"Adibi avval\" darsligini kim yozgan?", ["Munavvarqori Abdurashidxonov", "Behbudiy", "Cho'lpon", "Ayniy"], "Boshlang'ich maktab uchun."),
        mcq("Lev Tolstoy bilan kim yozishgan?", ["Ubaydullaxo'ja Asadullaxo'jayev", "Mirkomilboy", "Polvonniyoz hoji", "Salohiddin domla"], "Birinchi o'zbek advokatlaridan."),
        mcq("\"Shuhrat\" gazetasi qachon chiqqan?", ["1907-yil", "1893-yil", "1917-yil", "1924-yil"], "Avloniy tashkil etgan."),
    ], terms=[
        ("Truppa", "teatr jamoasi"),
        ("Delegat", "vakil qilib yuborilgan shaxs"),
    ], dates=[
        ("1907-yil", "\"Shuhrat\" gazetasi"),
        ("1908-yil", "\"Tarbiyai atfol\" jamiyati"),
    ], people=[
        ("Mahmudxo'ja Behbudiy", "jadidlar yo'lboshchisi, 1875–1919"),
        ("Munavvarqori Abdurashidxonov", "Toshkent jadidlari rahbari"),
        ("Abdulla Avloniy", "muallim, shoir, teatr tashkilotchisi"),
        ("Mirkomil Mirmo'minboyev", "ta'limga homiylik qilgan boy"),
    ]),

    topic(13, "Turkistonda ilm-fan va madaniyat", TEXT[13], [
        tf("Ulug'bek rasadxonasi qoldiqlari 1908-yilda topilgan.", "T", "Samarqandda."),
        tf("Xudoybergan Devonov birinchi o'zbek fotografi.", "T", "Xivada yashagan."),
        tf("Anbar otin me'mor bo'lgan.", "F", "U shoira."),
        tf("Rus olimlarining tadqiqoti faqat xalq manfaati uchun edi.", "F", "Boyliklardan foydalanish ko'zlangan."),
        mcq("\"Tarixi Turkiston\" muallifi kim?", ["Mulla Olim Mahdum hoji", "Muqimiy", "Ahmad Donish", "Behbudiy"], "O'zbek tilida bosilgan tarix kitobi."),
        mcq("Sitorai Mohi Xosada qaysi usta ishlagan?", ["Shirin Murodov", "Xudoybergan Devonov", "Avaz O'tar", "Zavqiy"], "Ganchkor usta."),
        mcq("\"Padarkush\"ni qaysi truppa qo'ydi?", ["Turon", "Shuhrat", "Tarjimon", "Kolizey"], "Toshkentda, 1914-yil."),
        mcq("Qo'qonda 1912-yilda nima tuzildi?", ["Futbol jamoasi", "Universitet", "Rasadxona", "Duma"], "Birinchi o'zbek jamoasi."),
    ], terms=[
        ("Maqom", "Sharq mumtoz musiqa turkumi"),
        ("Ganchkor", "ganchga naqsh o'yuvchi usta"),
        ("Hajviya", "kamchilikni kulgi bilan fosh etuvchi asar"),
    ], dates=[
        ("1876-yil", "Turkiston muzeyi"),
        ("1908-yil", "Ulug'bek rasadxonasi topildi"),
    ], people=[
        ("Muqimiy va Furqat", "demokrat shoirlar"),
        ("Anbar otin", "ayollar huquqini kuylagan shoira"),
        ("Xudoybergan Devonov", "fotograf va kinooperator"),
    ]),
]
