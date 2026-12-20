"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 10–15-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Tojikiston SSR 1929-yilda tuzilgan; Xo'jand okrugi o'sha yili berilgan (darslik bilan bir xil).
- Usmon Nosir 1944-yilda lagerda vafot etgan (darslikda yili yo'q).
- «Shahidlar xotirasi» majmuasi 2000-yil maydan barpo etilgan, muzey 2002-yil 31-avgustda ochilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. Sovet hokimiyatining O'zbekistonda yuritgan siyosati (1925–1939)"

TEXT = {
    10: [
        "## Respublikaning tuzilishi",
        "1925-yil 13-fevralda Buxoroda O'zbekiston sovetlarining birinchi qurultoyi ochildi. 17-fevralda O'zbekiston Sovet Sotsialistik Respublikasi tuzilgani e'lon qilindi. Hukumat — Xalq Komissarlari Sovetiga Fayzulla Xo'jayev, Markaziy Ijroiya Qo'mitasiga Yo'ldosh Oxunboboyev rais bo'ldi. Respublikada to'rt millionga yaqin kishi yashardi. Qurultoyda Buxoro, Xorazm va Turkistondan kelgan vakillar qatnashdi.",
        "## Poytaxtlar",
        "Dastlab poytaxt Buxoro edi, 1925-yil apreldan Samarqand bo'ldi. 1930-yil sentabrda hukumat yirik sanoat va madaniyat markazi bo'lgan Toshkentga ko'chdi. Viloyatlar o'rniga 1926-yilda o'nta okrug va 87 ta tuman tuzildi.",
        "## Partiya hokimiyati",
        "1925-yil fevralda O'zbekiston Kommunistik partiyasi ham tuzildi. Uning kotiblaridan biri Akmal Ikromov edi. Partiya Moskva qarorlarini so'zsiz bajarardi. Kasaba uyushmalari, komsomol va dehqonlarning \"Qo'shchi\" ittifoqi ham partiyaga bo'ysunardi.",
        "## SSSR tarkibida",
        "1925-yil 13-mayda O'zbekiston SSSR tarkibiga qabul qilindi. 1927-yilda birinchi konstitutsiya qabul qilindi. Qog'ozda respublika teng huquqli edi, amalda esa mustaqil siyosat yuritolmasdi.",
        "## Tojikiston va Qoraqalpog'iston",
        "Tojikiston 1929-yilgacha O'zbekiston tarkibida avtonom respublika edi. O'sha yili u alohida ittifoqdosh respublika bo'ldi va Xo'jand okrugi unga berildi. Qoraqalpog'iston avval Qozog'iston, keyin Rossiya tarkibida bo'ldi. 1936-yil 5-dekabrda u O'zbekistonga qo'shildi.",
    ],
    11: [
        "## Yer-suv islohotining ikkinchi bosqichi",
        "1925-yil 2-dekabrda yer va suvni davlat mulkiga aylantirish haqida dekretlar chiqdi. Islohot avval Farg'ona, Toshkent va Samarqandda, 1927-yilda Zarafshonda, 1928–1929-yillarda Surxondaryo, Qashqadaryo va Xorazmda o'tkazildi. Besh mingga yaqin boy xo'jalik tugatildi, ularning yeri va mollari kambag'allarga berildi.",
        "## Jamoalashtirish",
        "1930-yil 17-fevralda partiya kollektivlashtirish va quloq xo'jaliklarini tugatish haqida qaror qabul qildi. Dehqonlar kolxozga majburan kiritildi. Rad etganlarga suv va mol bermaslik, surgun qilish bilan tahdid qilindi. 1932-yilga kelib xo'jaliklarning 75 foizi kolxoz va sovxozlarga birlashdi. 1939-yilda yakka xo'jaliklar butunlay tugadi.",
        "## Qishloq fojiasi",
        "Odamlar mollarini so'yib yubordi yoki uyini tashlab ketdi. Vakillar uyma-uy yurib, oxirgi g'allani ham tortib oldi. Ko'plab dehqon chet elga qochdi.",
        "## Quloqlar surguni",
        "Yaxshi ishlaydigan, o'ziga to'q dehqonlar \"quloq\" deb e'lon qilindi. Mol-mulki olinib, oilasi bilan Ukraina, Shimoliy Kavkaz, Sibir va Qozog'istonga surgun qilindi. Respublikaning o'zida ham ular uchun 17 ta majburiy mehnat posyolkasi tuzildi.",
        "## Qarshilik",
        "Xalq bunga qarshi qo'zg'oldi: 1930-yil martda O'zbekistonda 240 ta chiqish qayd etildi. Ular shafqatsiz bostirildi. Tirik qolgan surgun qilinganlar yurtiga yillar o'tib, 1950-yillar o'rtasigacha qaytdi.",
    ],
    12: [
        "## Industrlashtirish",
        "1925-yil dekabrda partiya SSSRda yirik sanoat qurish yo'lini tanladi. 1928-yildan xo'jalik besh yillik rejalar asosida boshqarildi. Mablag' asosan qishloqdan olindi: paxta va boshqa mahsulotlar arzon narxda sotib olindi.",
        "## Yangi korxonalar",
        "Birinchi besh yillikda O'zbekistonda 289 ta korxona qurildi, ular asosan paxta, teri va ipakni qayta ishlardi. Toshkent qishloq xo'jaligi mashinasozligi zavodi, to'qimachilik kombinati va Chirchiq elektrokimyo kombinati yirik qurilishlar edi. Chirchiq–Bo'zsuv daryo tizimida gidroelektr stansiyalar barpo etildi. Lekin sanoat bir tomonlama bo'lib, respublika xomashyo yetkazib beruvchi bo'lib qoldi.",
        "## Kadrlar masalasi",
        "Malakali ishchi va muhandislar Rossiyadan olib kelindi. Ularga yaxshi maosh va uy berildi. Qishloqdan kelgan o'zbek yoshlariga esa ko'proq og'ir va kam haqli ish tegdi.",
        "## O'zbeklashtirish",
        "Boshqaruvda mahalliy mutaxassislar kam, ish yuritish rus tilida edi. 1925-yilda Fayzulla Xo'jayev tashabbusi bilan davlat apparatini mahalliylashtirish komissiyasi tuzildi. U idoralarga o'zbek xodimlarni jalb qilish va ish yuritishni o'zbek tiliga o'tkazish bilan shug'ullandi.",
        "## Siyosatning to'xtatilishi",
        "1931-yil dekabrda Moskva komissiyani tugatdi. Mahalliylashtirish \"burjua millatchiligi\" deb qoralandi. Shundan keyin rus tilining boshqaruvdagi o'rni kuchaydi, ruslashtirish siyosati yangi bosqichga o'tdi.",
    ],
    13: [
        "## \"Hujum\" harakati",
        "1927-yil 8-martda sovet hokimiyati O'zbekistonda \"Hujum\" deb atalgan kampaniyani boshladi. Uning maqsadi ayollarni paranjidan chiqarish va jamoat ishlariga jalb qilish deb e'lon qilindi. Mitinglarda minglab ayol paranjisini gulxanga tashladi.",
        "## Fojiali oqibatlar",
        "Ayollarning huquqini kengaytirish zarur edi, ammo bu ish shoshilinch va majburlab olib borildi. Jamiyatning bir qismi bunga keskin qarshilik qildi. 1927–1928-yillarda ikki yarim mingdan ortiq faol ayol o'ldirildi. Ko'pini o'z qarindoshlari halok qildi. Davlat ularni himoya qila olmadi.",
        "## Ayollar mehnati",
        "Hokimiyatga yangi ishchi kuchi kerak edi. Ayollar avval do'ppi va kiyim tikadigan artellarga, keyin fabrika va kolxozlarga jalb qilindi. 1930-yilda artellarda besh mingdan ko'p mahalliy ayol ishladi. Ular o'z daromadiga ega bo'ldi, biroq ko'pincha sog'lig'iga zararli og'ir ishlarga qo'yildi.",
        "## Madaniy hayot",
        "Ayollar klublarida shifokorlar maslahat berdi, savod kurslari ochildi. Kutubxona, bolalar bog'chasi va yaslilar ko'paydi. Halima Nosirova, Tamaraxonim, Sora Eshonto'rayeva va Mukarrama Turg'unboyeva mashhur san'atkorga aylandi.",
        "## Rahbar ayollar",
        "1927-yilda tuman ijroiya qo'mitalari a'zolarining beshdan biri ayol edi. Jahon Obidova va Tojixon Shodiyeva yuqori davlat lavozimlarida ishladi. Keyinchalik ularning ikkalasi ham qatag'onga uchradi.",
    ],
    14: [
        "## Maktab va oliy ta'lim",
        "Sovet hokimiyati jadid va diniy maktablarni yopib, davlat maktablarini ochdi. Ta'lim bepul bo'ldi, ammo kommunistik mafkuraga bo'ysundirildi. O'rta Osiyodagi birinchi universitet Toshkentda ishladi, uning bo'limlaridan ko'plab institut paydo bo'ldi. 1940-yilda respublikada 30 ta oliy o'quv yurti bor edi.",
        "## Savodsizlikni tugatish",
        "Kattalar uchun kechki kurslar ochildi. 1937-yilning o'zida 139 ming ayol o'qish va yozishni o'rgandi. Maktablarda dars 18 tilda o'tilardi. 1930-yillarda 8 yoshdan 15 yoshgacha bo'lgan bolalarni majburiy o'qitish vazifasi qo'yildi.",
        "## Alifbo o'zgarishlari",
        "1920-yillar boshida arab yozuvi soddalashtirildi. 1929-yilda lotin, 1940-yilda kirill yozuviga o'tildi. Ikki marta almashgan yozuv kattalarni qayta savodsiz qilib qo'ydi. Yosh avlod esa ajdodlar yozgan kitoblarni o'qiy olmay qoldi. Xalqning Turkiya bilan aloqasi ham uzildi.",
        "## Adabiyot",
        "Fitrat, Cho'lpon, Abdulla Qodiriy va Hamza yangi o'zbek adabiyotini yaratdi. 1930-yillarda G'afur G'ulom, Oybek, Hamid Olimjon, Zulfiya va Abdulla Qahhor yetishib chiqdi.",
        "## San'at va fan",
        "Teatrda Mannon Uyg'ur va Abror Hidoyatov, musiqada Yunus Rajabiy va To'xtasin Jalilov tanildi. 1936-yilda Toshkentda konservatoriya ochildi. 1940-yilda SSSR Fanlar akademiyasining O'zbekiston filiali tuzildi. Lekin senzura kuchli edi, ko'p ijodkor qatag'onga uchradi.",
    ],
    15: [
        "## Ilk siyosiy ishlar",
        "Sovet hokimiyati mustahkamlangach, mustaqil fikrli kishilarni yo'q qilishga kirishdi. 1920-yillar oxiridan \"o'n sakkizlar guruhi\", \"inog'omovchilik\", \"qosimovchilik\", \"badriddinovchilik\" kabi soxta ishlar to'qildi. Oliy sud raisi Sa'dulla Qosimov 1930-yilda otuvga hukm qilindi. Maorif komissari Mannon Ramziy va uning o'rinbosari Botu ham qamaldi.",
        "## Munavvarqori fojiasi",
        "1929-yil noyabrda jadidlar yetakchisi Munavvarqori Abdurashidxonov qamoqqa olindi. 87 kishi \"Milliy istiqlol\" tashkiloti a'zosi deb ayblandi. 1931-yilda Moskvada ulardan 15 nafari otib tashlandi, qolganlari uzoq muddatga qamaldi.",
        "## \"Katta terror\"",
        "1937–1938-yillarda qatag'on eng yuqori cho'qqiga chiqdi. Respublika rahbarlari Fayzulla Xo'jayev va Akmal Ikromov \"xalq dushmani\" deb otildi. 1938-yil 4-oktabrda Fitrat, Cho'lpon va Abdulla Qodiriy qatl etildi. Shoir Usmon Nosir lagerda vafot etdi. Ulamolar, harbiylar va oddiy dehqonlar ham jabr ko'rdi.",
        "## Raqamlar",
        "Bu ikki yilda O'zbekistonda 41 mingdan ortiq kishi hibsga olindi, 6920 nafari otuvga hukm qilindi. Xalq o'zining eng bilimli farzandlaridan ayrildi.",
        "## Xotira",
        "Mustaqillik yillarida qurbonlar oqlandi. Toshkentda Bo'zsuv bo'yida \"Shahidlar xotirasi\" majmuasi barpo etildi, 2002-yilda muzey ochildi. 31-avgust — Qatag'on qurbonlarini yod etish kuni.",
    ],
}

TOPICS = [
    topic(10, "O'zbekiston SSRning tashkil topishi", TEXT[10], [
        tf("O'zbekiston SSRning birinchi poytaxti Buxoro bo'lgan.", "T", "Keyin Samarqand va Toshkent."),
        tf("Poytaxt Toshkentga 1925-yilda ko'chgan.", "F", "1930-yilda."),
        tf("Qoraqalpog'iston 1936-yilda O'zbekistonga qo'shilgan.", "T", "5-dekabrda."),
        tf("O'zbekiston SSSRda mustaqil siyosat yuritgan.", "F", "Moskvaga bo'ysungan."),
        mcq("O'zbekiston SSR hukumatini kim boshqardi?", ["Fayzulla Xo'jayev", "Akmal Ikromov", "Yo'ldosh Oxunboboyev", "Kalinin"], "Xalq Komissarlari Soveti raisi."),
        mcq("O'zbekiston SSSR tarkibiga qachon kirdi?", ["1925-yil 13-may", "1922-yil 30-dekabr", "1924-yil 27-oktabr", "1936-yil 5-dekabr"], "Sovetlar syezdida."),
        mcq("Tojikiston alohida respublika qachon bo'ldi?", ["1929-yil", "1924-yil", "1936-yil", "1940-yil"], "Xo'jand okrugi unga berildi."),
        mcq("\"Qo'shchi\" kimlarning ittifoqi edi?", ["Dehqonlarning", "Harbiylarning", "Olimlarning", "Savdogarlarning"], "1920–1933-yillar."),
    ], terms=[
        ("Okrug", "bir necha tumandan iborat hududiy birlik"),
        ("Kasaba uyushmasi", "ishchilar tashkiloti"),
        ("Komsomol", "kommunistik yoshlar tashkiloti"),
    ], dates=[
        ("1925-yil 17-fevral", "O'zbekiston SSR tuzildi"),
        ("1927-yil", "birinchi konstitutsiya"),
        ("1930-yil sentabr", "poytaxt Toshkentga ko'chdi"),
    ], people=[
        ("Yo'ldosh Oxunboboyev", "Markaziy Ijroiya Qo'mitasi raisi"),
        ("Akmal Ikromov", "O'zbekiston Kompartiyasi rahbari"),
    ]),

    topic(11, "O'zbekistonda qishloq xo'jaligini kollektivlashtirish va quloqlarning surgun qilinishi", TEXT[11], [
        tf("Kolxozga kirish doim ixtiyoriy bo'lgan.", "F", "Majburlangan."),
        tf("1932-yilda xo'jaliklarning 75 foizi jamoalashtirilgan.", "T", "Kolxoz va sovxozlarga birlashgan."),
        tf("Quloqlar Sibir va Ukrainaga surgun qilingan.", "T", "Shimoliy Kavkazga ham."),
        tf("Dehqonlar hech qanday qarshilik ko'rsatmagan.", "F", "1930-yil martda 240 ta chiqish bo'lgan."),
        mcq("Yer-suv islohotining ikkinchi bosqichi qachon?", ["1925–1929", "1921–1922", "1930–1939", "1941–1945"], "Uch navbatda o'tkazilgan."),
        mcq("Kolxoz nima?", ["Jamoa xo'jaligi", "Xususiy bozor", "Harbiy qism", "Maktab"], "Dehqonlar birlashtirilgan xo'jalik."),
        mcq("Kollektivlashtirish qarori qachon qabul qilindi?", ["1930-yil 17-fevral", "1925-yil 2-dekabr", "1928-yil 1-oktabr", "1937-yil 1-iyul"], "Partiya Markaziy Komiteti."),
        mcq("\"Quloq\" deb kimlar atalgan?", ["O'ziga to'q dehqonlar", "Zavod ishchilari", "Talabalar", "Amaldorlar"], "Mulki tortib olingan."),
    ], terms=[
        ("Kollektivlashtirish", "dehqon xo'jaliklarini majburan birlashtirish"),
        ("Sovxoz", "davlat xo'jaligi"),
        ("Musodara", "mol-mulkni davlat foydasiga tortib olish"),
    ], dates=[
        ("1925-yil 2-dekabr", "yer-suv dekretlari"),
        ("1930-yil", "yalpi jamoalashtirish"),
        ("1939-yil", "yakka xo'jaliklar tugadi"),
    ]),

    topic(12, "O'zbekistonda industrlashtirish siyosati va kadrlar masalasi", TEXT[12], [
        tf("Birinchi besh yillik 1928-yilda boshlangan.", "T", "Oktabr oyida."),
        tf("O'zbekiston sanoati hamma tarmoqda teng rivojlangan.", "F", "Bir tomonlama, xomashyoga tayangan."),
        tf("O'zbeklashtirish komissiyasi 1931-yilda tugatilgan.", "T", "Moskva qarori bilan."),
        tf("Malakali ishchilar faqat mahalliy aholidan tayyorlangan.", "F", "Rossiyadan olib kelingan."),
        mcq("Mahalliylashtirish tashabbuskori kim edi?", ["Fayzulla Xo'jayev", "Stalin", "Kalinin", "Frunze"], "1925-yil martda."),
        mcq("Birinchi besh yillikda nechta korxona qurildi?", ["289 ta", "29 ta", "1000 ta", "75 ta"], "O'zbekiston SSRda."),
        mcq("Sanoat uchun mablag' asosan qayerdan olindi?", ["Qishloqdan", "Chet el qarzidan", "Turizmdan", "Neftdan"], "Mahsulot arzon olingan."),
        mcq("O'zbeklashtirish nimani ko'zlagan?", ["Idoralarga o'zbek xodim va tilini kiritish", "Paxtani ko'paytirish", "Alifboni almashtirish", "Yer taqsimlash"], "Davlat apparati."),
    ], terms=[
        ("Industrlashtirish", "yirik mashinali sanoatni yaratish"),
        ("Besh yillik", "besh yilga tuzilgan xo'jalik rejasi"),
        ("Kadrlar", "tayyorgarlikdan o'tgan xodimlar"),
    ], dates=[
        ("1925-yil 3-mart", "mahalliylashtirish komissiyasi"),
        ("1928–1932-yillar", "birinchi besh yillik"),
        ("1931-yil dekabr", "komissiya tugatildi"),
    ], people=[("Fayzulla Xo'jayev", "hukumat raisi, milliy kadrlar himoyachisi")]),

    topic(13, "O'zbek xotin-qizlarini ozodlikka chiqarish jarayoni va muammolar", TEXT[13], [
        tf("\"Hujum\" 1927-yil 8-martda boshlangan.", "T", "Ommaviy mitinglar o'tgan."),
        tf("Kampaniya qurbonlarsiz o'tgan.", "F", "2500 dan ortiq ayol o'ldirilgan."),
        tf("Ayollar artellarda kiyim va do'ppi tikkan.", "T", "Keyin fabrikalarga ham jalb etilgan."),
        tf("Jahon Obidova qatag'ondan omon qolgan.", "F", "Qatag'on qilingan."),
        mcq("\"Hujum\" nimaga qarshi qaratilgan edi?", ["Paranjiga", "Kolxozga", "Maktabga", "Teatrga"], "Ayollarni ochish kampaniyasi."),
        mcq("Artel nima?", ["Hunarmandlar uyushmasi", "Harbiy bo'linma", "Bank", "Soliq"], "Birgalikda ishlash shakli."),
        mcq("Qaysi ayol mashhur raqqosa edi?", ["Mukarrama Turg'unboyeva", "Jahon Obidova", "Tojixon Shodiyeva", "Zebo G'aniyeva"], "Raqs san'ati ustasi."),
        mcq("Kampaniyaning asosiy xatosi nima edi?", ["Shoshilinch va majburlab o'tkazilgani", "Juda sekin o'tgani", "Faqat erkaklarga qaratilgani", "Chet elda boshlangani"], "Bosqichma-bosqich bo'lmagan."),
    ], terms=[
        ("Paranji", "ayollar yopinadigan uzun yopinchiq"),
        ("Chachvon", "yuzni to'sadigan qil parda"),
        ("Artel", "hunarmandlarning ishlab chiqarish uyushmasi"),
    ], dates=[("1927-yil 8-mart", "\"Hujum\" boshlandi")], people=[
        ("Jahon Obidova", "davlat arbobi"),
        ("Tojixon Shodiyeva", "davlat arbobi"),
        ("Tamaraxonim", "raqqosa va xonanda"),
    ]),

    topic(14, "O'zbekistonda sovet hokimiyati yuritgan madaniy siyosat", TEXT[14], [
        tf("1940-yilda kirill yozuviga o'tilgan.", "T", "Undan oldin lotin yozuvi bor edi."),
        tf("Sovet maktablari jadid maktablari bilan birga ishlagan.", "F", "Jadid maktablari yopilgan."),
        tf("Toshkent konservatoriyasi 1936-yilda ochilgan.", "T", "Musiqa o'quv yurti."),
        tf("Alifbo almashishi hech qanday muammo keltirmagan.", "F", "Kattalar qayta savodsiz qolgan."),
        mcq("O'zbek yozuvi lotinga qachon o'tdi?", ["1929-yil", "1940-yil", "1917-yil", "1936-yil"], "Arab yozuvi o'rniga."),
        mcq("Mannon Uyg'ur qaysi sohada tanilgan?", ["Teatr", "Kimyo", "Harbiy ish", "Matematika"], "Rejissyor."),
        mcq("1940-yilda qanday ilmiy markaz tuzildi?", ["SSSR Fanlar akademiyasi O'zbekiston filiali", "Konservatoriya", "Observatoriya", "Harbiy akademiya"], "Fanlar komiteti asosida."),
        mcq("Adabiyotga 1930-yillarda kim kirib keldi?", ["G'afur G'ulom", "Behbudiy", "Navoiy", "Furqat"], "Oybek va Zulfiya ham."),
    ], terms=[
        ("Savodsizlikni tugatish", "kattalarni o'qish-yozishga o'rgatish kampaniyasi"),
        ("Senzura", "asarlarni davlat nazoratidan o'tkazish"),
        ("Konservatoriya", "oliy musiqa o'quv yurti"),
    ], dates=[
        ("1929-yil", "lotin yozuvi"),
        ("1936-yil", "konservatoriya"),
        ("1940-yil 8-may", "kirill yozuvi"),
    ], people=[
        ("Mannon Uyg'ur", "teatr rejissyori"),
        ("Yunus Rajabiy", "bastakor"),
        ("Oybek", "yozuvchi va shoir"),
    ]),

    topic(15, "Sovet hokimiyatining O'zbekistondagi qatag'onlik siyosati: mohiyati va oqibatlari", TEXT[15], [
        tf("Fitrat, Cho'lpon va Qodiriy bir kunda qatl etilgan.", "T", "1938-yil 4-oktabr."),
        tf("\"Qosimovchilik\" haqiqiy jinoiy guruh edi.", "F", "To'qib chiqarilgan ish."),
        tf("Munavvarqori 1931-yilda otib tashlangan.", "T", "Moskvada."),
        tf("Respublika rahbarlari qatag'ondan chetda qolgan.", "F", "Xo'jayev va Ikromov otilgan."),
        mcq("\"Katta terror\" qaysi yillar?", ["1937–1938", "1925–1926", "1941–1942", "1953–1954"], "Eng ko'p qurbon bergan davr."),
        mcq("Qatag'on qurbonlarini yod etish kuni qachon?", ["31-avgust", "9-may", "1-oktabr", "8-dekabr"], "Har yili nishonlanadi."),
        mcq("Sa'dulla Qosimov qanday lavozimda edi?", ["Oliy sud raisi", "Maorif komissari", "Harbiy komandir", "Shoir"], "1930-yilda hukm qilingan."),
        mcq("\"Shahidlar xotirasi\" qaysi suv bo'yida?", ["Bo'zsuv", "Amudaryo", "Zarafshon", "Anhor"], "Toshkentda."),
    ], terms=[
        ("Qatag'on", "davlatning begunoh kishilarni jazolash siyosati"),
        ("Xalq dushmani", "siyosiy ayblov yorlig'i"),
        ("Oqlash", "begunohligini rasman tan olish"),
    ], dates=[
        ("1931-yil 25-aprel", "Munavvarqori ishi bo'yicha hukm"),
        ("1938-yil 4-oktabr", "Fitrat, Cho'lpon, Qodiriy qatli"),
        ("2002-yil", "Qatag'on qurbonlari muzeyi"),
    ], people=[
        ("Munavvarqori Abdurashidxonov", "jadidlar yetakchisi"),
        ("Abdulla Qodiriy", "\"O'tkan kunlar\" muallifi"),
        ("Cho'lpon", "shoir va yozuvchi"),
        ("Usmon Nosir", "shoir"),
    ]),
]
