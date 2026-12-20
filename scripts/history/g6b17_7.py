"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — IV bo'lim, 31–36-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Shiroq haqidagi rivoyatni yozgan Poliyen milodiy II asrda yashagan (darslikda mil. avv. II asr).
- Baqtriyaning Salavkiylardan ajralishi (mil. avv. 250-yil atrofi) va Parfiyaning mustaqilligi taxminiy sanalar.
- Xorazm taqvimi darslikning bir joyida mil. avv. I asr, boshqasida milodiy I asr deyilgan — matnda «eramiz boshida».
- Dalvarzintepadagi suyak donalarning shaxmat ekani bahsli.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bo'lim. Miloddan avvalgi VI – milodiy III asrlarda O'rta Osiyo"

TEXT = {
    31: [
        "## To'maris va Kir II",
        "Fors shohi Kir II Parfiya, Marg'iyona va Baqtriyani bosib oldi. Miloddan avvalgi 530-yilda u massagetlar yeriga bostirib kirdi. Malika To'maris unga tinch qaytib ketishni taklif qildi, lekin shoh rad etdi. Dahshatli jangda massagetlar yengdi. Gerodot yozishicha, Kir II shu jangda halok bo'lgan.",
        "## Frada qo'zg'oloni",
        "Miloddan avvalgi 522-yilda Doro I taxtga chiqqach, Marg'iyonada katta qo'zg'olon boshlandi. Unga Frada boshchilik qildi. Forslar qo'zg'olonni shafqatsiz bostirdi. Bu haqda Behistun yozuvlarida aytilgan.",
        "## Shiroq jasorati",
        "Keyin Doro I saklarga qarshi yurish qildi. Rivoyatga ko'ra, cho'pon Shiroq forslarga yo'l ko'rsatishga va'da berdi. U qo'shinni yetti kun suvsiz sahroga olib kirdi. Askarlar tashnalikdan qiynaldi. Shiroq o'zi halok bo'ldi, lekin xalqini qutqardi.",
        "## Satrapliklar",
        "Bosib olingan yerlar satrapliklarga bo'lindi. Aholi kumush, chorva va buyumlar bilan soliq to'lagan. Odamlar saroy qurilishiga ham yuborilgan. Sak va baqtriyalik otliqlar fors qo'shinida yunonlarga qarshi jang qilgan.",
        "## Madaniyat",
        "Shunga qaramay, Afrosiyob, Yerqo'rg'on va Qiziltepa kabi shaharlar o'sdi. Miloddan avvalgi V–IV asrlarda birinchi tangalar ishlatila boshladi. XIX asrda topilgan Amudaryo xazinasidagi oltin buyumlar ustalarning mahoratini ko'rsatadi. Ular Britaniya muzeyida saqlanadi.",
    ],
    32: [
        "## Jangchilar",
        "O'rta Osiyo jangchilari sovut va dubulg'a kiygan. Qisqa xanjar akinak, jangovar bolta sagaris deyilgan. Ular o'q-yoydan juda yaxshi foydalangan. Shaharlar esa devor, burj va suvli xandaq bilan himoyalangan.",
        "## Aleksandr yurishi",
        "Makedoniyalik Aleksandr 20 yoshida podsho bo'ldi. U miloddan avvalgi 334-yilda Sharqqa yurish boshladi va Fors davlatini yengdi. 329-yilda Amudaryodan o'tib, Maroqandani, ya'ni Samarqandni egalladi.",
        "## Spitaman qo'zg'oloni",
        "So'g'dlik sarkarda Spitaman bosqinchilarga qarshi xalqni ko'tardi. Unga baqtriyaliklar va saklar ham qo'shildi. Zarafshon bo'yida u yunonlarning katta guruhini pistirmaga tushirib, qirib tashladi. Aleksandr qo'zg'olonni bostirish uchun ko'p qishloqni vayron qildi. Miloddan avvalgi 328-yilda Spitaman yengildi va xiyonat bilan o'ldirildi.",
        "## Kurash va sulh",
        "Tog'dagi qal'alar uzoq qarshilik ko'rsatdi. Aleksandr urush bilan birga siyosatni ham ishlatdi. U so'g'd zodagoni Oksiartning qizi Ravshanakka uylandi. Aleksandr uch yilda O'rta Osiyoning faqat bir qismini oldi. Xorazm, Farg'ona va Toshkent vohasi mustaqil qoldi.",
        "## Oqibatlari",
        "Ko'p shahar vayron bo'ldi, minglab odam o'ldi. Keyin yangi qal'a-shaharlar qurildi, masalan, Sirdaryo bo'yida Chekka Aleksandriya. Asta-sekin savdo tiklandi. Yunon va mahalliy madaniyat bir-biriga ta'sir qila boshladi.",
    ],
    33: [
        "## Ulkan davlatning bo'linishi",
        "Aleksandr miloddan avvalgi 323-yilda vafot etdi. Sarkardalari yer talashib, uzoq urushdi. Natijada Makedoniya, Misr va Suriyada alohida davlatlar paydo bo'ldi. 312-yilda Bobilda Salavk hokimiyatni oldi. Uning davlatiga Eron va O'rta Osiyoning janubi ham kirdi.",
        "## Antiox davri",
        "Salavk o'g'li Antioxni sharqiy viloyatlarga noib qildi. Uning davrida vayron bo'lgan shaharlar tiklandi. Marv, Termiz va Maroqanda savdo markazlariga aylandi. Yurtimizda yunon tangalari va yozuvi tarqaldi. Yunonlar ham mahalliy ustalardan qurilish sirlarini o'rgandi. Shaharlarda turli xalqlar yonma-yon yashagan.",
        "## Yunon-Baqtriya davlati",
        "Miloddan avvalgi 250-yillarda Baqtriya hokimi Diodot o'zini podsho deb e'lon qildi. Shunday qilib Yunon-Baqtriya davlati tuzildi. Unga So'g'diyona va Marg'iyona ham kirdi. Yunon tarixchilari Baqtriyani \"ming shahar yurti\" deb atagan.",
        "## Kuchayishi",
        "Diodotdan keyin Yevtidem hukmronlik qildi. Uning o'g'li Demetriy Hindistonning shimolini ham qo'shib oldi. Davlat juda boy edi, chiroyli kumush tangalar zarb qilingan.",
        "## Qulashi",
        "G'arbda Parfiya davlati kuchayib, Baqtriya bilan urushdi. Ichki nizolar ham davlatni zaiflashtirdi. Miloddan avvalgi 140–130-yillarda shimoldan ko'chmanchi yuechjilar keldi. Ular Yunon-Baqtriya davlatini egalladi. Keyin shu xalqdan Kushon hukmdorlari chiqdi.",
    ],
    34: [
        "## Mustaqil Xorazm",
        "Xorazm miloddan avvalgi IV asrda forslardan ajralib chiqdi. Aleksandr ham uni bosib olmagan. Odamlar Amudaryo suvini kanallarga chiqarib, dehqonchilik qilgan. Cho'l chetida ko'p qal'alar qurilgan.",
        "## Xorazm qal'alari",
        "Qo'yqirilganqal'a dumaloq shaklda bo'lib, ibodatxona vazifasini bajargan. Tuproqqal'ada hashamatli saroy topilgan. Uning devorlari rasmlar, zallari esa bo'yalgan loy haykallar bilan bezatilgan. Xorazmliklar o'z yozuviga va tangasiga ega edi. Eramiz boshida mahalliy taqvim ham yaratilgan.",
        "## Qang' davlati",
        "Bu davlat miloddan avvalgi III asrda Sirdaryo bo'ylarida tuzilgan. Xitoy yozuvlarida u Qang'yuy deyilgan. Poytaxti Qang'dez Toshkent yaqinidagi Qanqa xarobalari o'rnida bo'lgan. Yerlaridan Buyuk Ipak yo'lining shimoliy tarmog'i o'tgan. Davlat savdodan boyigan. Milodiy III asrda u bo'linib ketdi.",
        "## Davan davlati",
        "Davan Farg'ona vodiysida joylashgan. Aholisi sholi, bug'doy va uzum yetishtirgan. Ayniqsa, uning chopqir otlari mashhur edi. Xitoyliklar ularni \"samoviy otlar\" deb atagan.",
        "## Otlar uchun urush",
        "Xitoy imperatori bu otlarni olish uchun Davanga katta qo'shin yubordi. Xitoyliklar poytaxt Ershini qamal qildi. Oxirida davanliklar otlarning bir qismini berib, sulh tuzdi va qo'shin qaytib ketdi. Davan ham milodiy III asrgacha yashadi.",
    ],
    35: [
        "## Davlatning tuzilishi",
        "Yuechjilar Baqtriyaga kelib joylashgach, bir necha qismga bo'linib yashadi. Milodiy I asrda Kushon xonadoni boshlig'i Kudzula Kadfiz ularni birlashtirdi. U Afg'oniston va Kashmirni ham oldi. Uning vorisi Vima Kadfiz oltin tangalar chiqardi.",
        "## Kanishka davri",
        "Podsho Kanishka davrida davlat eng kuchli bo'ldi. Unga O'zbekiston janubi, Afg'oniston va Hindistonning shimoli kirgan. Poytaxt Peshovar yaqiniga ko'chirildi. Kushon davlati Rim, Parfiya va Xitoy bilan bir qatorda turgan. Milodiy III asrda u zaiflashib, bo'linib ketdi.",
        "## Xo'jalik",
        "Dehqonlar kanal va chig'ir bilan yer sug'organ. Chig'ir — suvni yuqoriga chiqaradigan g'ildirak. Suv tegirmonlari ham ko'p edi. Savdogarlar Hindiston, Xitoy va Rimga borgan.",
        "## Din va yozuv",
        "Aholining ko'pi zardushtiy edi. Hindiston bilan aloqa kuchaygach, buddaviylik ham tarqaldi. Kushonlar yunon harflari asosidagi yozuvdan foydalangan. Oromiy yozuvi asosida esa so'g'd va xorazm yozuvlari paydo bo'lgan.",
        "## San'at",
        "Surxondaryodagi Dalvarzintepa, Xolchayon va Eski Termizdan ajoyib haykallar topilgan. Qoratepa va Fayoztepada buddaviy ibodatxonalar bo'lgan. Ayritomdagi tosh bezakda musiqachilar tasvirlangan. Bu san'atda mahalliy, yunon va hind uslublari qo'shilib ketgan. U butun mintaqa madaniyatiga ta'sir qildi.",
    ],
    36: [
        "## Yo'l qanday paydo bo'ldi?",
        "Buyuk Ipak yo'li Sharq bilan G'arbni bog'lagan savdo yo'llari tarmog'i edi. U miloddan avvalgi II asrda shakllandi va XVI asrgacha ishladi. Uzunligi 12 ming kilometrga yetgan. \"Ipak yo'li\" nomini 1877-yilda nemis geografi Rixtgofen bergan.",
        "## Chjan Syan safari",
        "Xitoy imperatori U-Di elchisi Chjan Syanni xunnlarga qarshi ittifoqchi izlashga yubordi. Xunnlar uni tutib, o'n yilcha asirda saqladi. U qochib, Farg'onaga yetib keldi. Vataniga qaytgach, ko'rgan yurtlarini aytib berdi. Xitoyga Farg'ona otlari va beda urug'i shundan keyin yetib bordi.",
        "## Yo'nalishi",
        "Yo'l Xitoydan boshlanib, O'rta Osiyo va Eron orqali O'rtayer dengizigacha borgan. Samarqand, Buxoro, Termiz va Marv muhim bekatlar edi. Karvonlar tuyalarda sahro va tog'lardan o'tgan. Yo'lda dam olish uchun karvonsaroylar bo'lgan.",
        "## Nimalar tashilgan?",
        "Xitoydan ipak va guruch kelgan. Hindistondan paxta va ip-gazlama, Badaxshondan la'l toshi olib kelingan. So'g'd savdogarlari gilam va taqinchoqlar sotgan. Farg'onadan otlar, vohalardan uzum va yong'oq yuborilgan.",
        "## Ahamiyati",
        "Bu yo'l orqali faqat mol emas, bilim ham tarqaldi. Olimlar, ustalar va musiqachilar safar qilgan. Turli din va hunarlar bir xalqdan boshqasiga o'tgan. O'rta Osiyo yo'lning markazida bo'lgani uchun shaharlari boyidi.",
    ],
}

TOPICS = [
    topic(31, "O'rta Osiyoda Ahamoniylar hukmronligi", TEXT[31], [
        tf("To'maris massagetlar malikasi edi.", "T", "U Kir II ga qarshi kurashgan."),
        tf("Shiroq forslarni saklar qal'asiga olib kirgan.", "F", "U ularni suvsiz sahroga olib kirgan."),
        tf("Frada Marg'iyonadagi qo'zg'olonga boshchilik qilgan.", "T", "Bu haqda Behistun yozuvida aytilgan."),
        tf("O'rta Osiyo aholisi forslarga soliq to'lamagan.", "F", "Kumush, chorva va buyumlar bilan to'lagan."),
        mcq("Kir II qaysi xalq bilan jangda halok bo'lgan?", ["Massagetlar", "Yunonlar", "Misrliklar", "Xorazmliklar"], "Miloddan avvalgi 530-yilda."),
        mcq("Amudaryo xazinasi hozir qayerda?", ["Britaniya muzeyida", "Afrosiyobda", "Luvrda", "Persepolda"], "Unda oltin va kumush buyumlar bor."),
        mcq("Kir II haqida bizga kim yozib qoldirgan?", ["Gerodot", "Gomer", "Tit Liviy", "Sofokl"], "\"Tarix\" asarida."),
        mcq("Satraplikni kim boshqargan?", ["Satrap", "Konsul", "Strateg", "Nomarx"], "Uni shoh tayinlagan."),
    ], terms=[
        ("Satrap", "fors shohi tayinlagan viloyat hokimi"),
        ("Saklar", "dasht va tog'lardagi ko'chmanchi qabilalar"),
    ], dates=[
        ("mil. avv. 530-yil", "massagetlar Kir II ni yengdi"),
        ("mil. avv. 522-yil", "Frada qo'zg'oloni"),
    ], people=[
        ("To'maris", "massagetlar malikasi"),
        ("Shiroq", "afsonaviy sak cho'poni"),
        ("Frada", "Marg'iyona qo'zg'oloni boshlig'i"),
    ]),

    topic(32, "O'rta Osiyo xalqlarining yunon-makedon istilochilariga qarshi kurashi", TEXT[32], [
        tf("Spitaman so'g'dlik sarkarda edi.", "T", "U qo'zg'olonga boshchilik qilgan."),
        tf("Aleksandr butun O'rta Osiyoni bosib olgan.", "F", "Xorazm, Farg'ona va Toshkent vohasi mustaqil qolgan."),
        tf("Maroqanda — Samarqandning qadimgi nomi.", "T", "Yunonlar shunday atagan."),
        tf("Akinak — uzun nayza.", "F", "U qisqa xanjar."),
        mcq("Aleksandr kimga uylandi?", ["Ravshanakka", "To'marisga", "Kleopatraga", "Yelenaga"], "U so'g'd zodagoni Oksiartning qizi edi."),
        mcq("Yunonlar Maroqandani qachon egalladi?", ["Mil. avv. 329-yil", "Mil. avv. 490-yil", "Mil. avv. 530-yil", "Mil. avv. 250-yil"], "Amudaryodan o'tgandan keyin."),
        mcq("Spitaman qanday halok bo'ldi?", ["Xiyonat bilan o'ldirildi", "Kasallikdan o'ldi", "Daryoda cho'kdi", "Asirlikda qaridi"], "Miloddan avvalgi 328-yilda."),
        mcq("Sagaris nima?", ["Jangovar bolta", "Qalqon", "Tuya", "Qal'a"], "O'rta Osiyo jangchilarining quroli."),
    ], terms=[
        ("Pistirma", "dushmanni yashirinib kutish joyi"),
        ("Xandaq", "qal'a atrofidagi chuqur"),
        ("Politimet", "Zarafshonning yunoncha nomi"),
    ], dates=[
        ("mil. avv. 334-yil", "Aleksandrning Sharqqa yurishi"),
        ("mil. avv. 329-yil", "Maroqanda egallandi"),
        ("mil. avv. 328-yil", "Spitaman o'ldirildi"),
    ], people=[
        ("Spitaman", "So'g'diyona qahramoni"),
        ("Makedoniyalik Aleksandr", "Makedoniya podshosi, sarkarda"),
        ("Ravshanak", "Oksiartning qizi"),
    ]),

    topic(33, "Salavkiylar davlati va Yunon-Baqtriya podsholigi", TEXT[33], [
        tf("Aleksandr vafotidan keyin davlati bo'linib ketdi.", "T", "Sarkardalari o'zaro urushdi."),
        tf("Yunon-Baqtriya davlatini Antiox tuzgan.", "F", "Uni Diodot tuzgan."),
        tf("Demetriy Hindistonning bir qismini olgan.", "T", "Uning davrida davlat eng keng edi."),
        tf("Yunon-Baqtriyani rimliklar egallagan.", "F", "Yuechjilar egallagan."),
        mcq("Salavkiylar davlati asoschisi kim?", ["Salavk", "Diodot", "Yevtidem", "Spitaman"], "Miloddan avvalgi 312-yilda Bobilda hokimiyatni olgan."),
        mcq("Baqtriyaning g'arbdagi raqibi kim edi?", ["Parfiya", "Xitoy", "Karfagen", "Sparta"], "U ham Salavkiylardan ajralgan."),
        mcq("Antiox davrida nima bo'ldi?", ["Shaharlar tiklandi", "Yozuv taqiqlandi", "Savdo to'xtadi", "Daryolar quridi"], "Marv va Termiz o'sdi."),
        mcq("Baqtriya qanday nom bilan mashhur edi?", ["Ming shahar yurti", "Osmon ostidagi yurt", "Xudolar darvozasi", "Boqiy shahar"], "Yunon tarixchilari shunday yozgan."),
    ], terms=[
        ("Salavkiylar", "Salavk asos solgan sulola va davlat"),
        ("Yuechjilar", "shimoldan kelgan ko'chmanchi qabilalar"),
    ], dates=[
        ("mil. avv. 323-yil", "Aleksandr vafot etdi"),
        ("mil. avv. 312-yil", "Salavk davlati"),
        ("mil. avv. 250-yillar", "Yunon-Baqtriya davlati"),
        ("mil. avv. 140–130-yillar", "yuechjilar bosqini"),
    ], people=[
        ("Salavk", "Aleksandrning sarkardasi, podsho"),
        ("Diodot", "Yunon-Baqtriya asoschisi"),
        ("Demetriy", "Yunon-Baqtriya podshosi"),
    ]),

    topic(34, "Qadimgi Xorazm, Qang' va Davan davlatlari", TEXT[34], [
        tf("Davan Farg'ona vodiysida joylashgan.", "T", "U otlari bilan mashhur."),
        tf("Qo'yqirilganqal'a to'rtburchak savdo shahri edi.", "F", "U dumaloq shakldagi ibodatxona-qal'a."),
        tf("Qang' davlatini xitoyliklar Qang'yuy deb atagan.", "T", "U Sirdaryo bo'yida bo'lgan."),
        tf("Xorazmda o'z yozuvi bo'lmagan.", "F", "Xorazm yozuvi namunalari topilgan."),
        mcq("\"Samoviy otlar\" qayerdan edi?", ["Davandan", "Xorazmdan", "Misrdan", "Hindistondan"], "Xitoy imperatori ularni juda istagan."),
        mcq("Davan poytaxti qaysi?", ["Ershi", "Qang'dez", "Tuproqqal'a", "Maroqanda"], "Xitoyliklar uni qamal qilgan."),
        mcq("Tuproqqal'ada nima topilgan?", ["Hashamatli saroy", "Piramida", "Rim hammomi", "Sopol askarlar"], "Devorlarida rasmlar bor edi."),
        mcq("Qang' davlati nimadan boyigan?", ["Savdo yo'lidan", "Dengiz ovidan", "Fil savdosidan", "Papirusdan"], "Yeridan Ipak yo'li tarmog'i o'tgan."),
    ], terms=[
        ("Qang'dez", "Qang' davlatining poytaxti"),
        ("Devoriy surat", "devorga chizilgan rasm"),
        ("Tovon", "urushda yutqazgan tomon to'laydigan mol"),
    ], dates=[
        ("mil. avv. IV asr", "Xorazm mustaqil bo'ldi"),
        ("mil. avv. III asr", "Qang' va Davan davlatlari"),
        ("milodiy III asr", "ikkala davlatning tugashi"),
    ]),

    topic(35, "Kushon davlati", TEXT[35], [
        tf("Kushon davlatini yuechjilar tuzgan.", "T", "Ularni Kudzula Kadfiz birlashtirgan."),
        tf("Kanishka davrida davlat juda kichik edi.", "F", "Aynan uning davrida eng kuchli bo'lgan."),
        tf("Kushon davlatida buddaviylik tarqalgan.", "T", "Zardushtiylik ham saqlangan."),
        tf("Xolchayon Xorazmda joylashgan.", "F", "U Surxondaryoda."),
        mcq("Chig'ir nima uchun kerak?", ["Suvni yuqoriga chiqarish", "Non yopish", "Ot boqish", "Tanga yasash"], "U g'ildirak shaklida."),
        mcq("Musiqachilar tasvirlangan yodgorlik qaysi?", ["Ayritom", "Teshiktosh", "Ko'zaliqir", "Qanqa"], "U Termiz yaqinida."),
        mcq("Kanishka poytaxtni qayerga ko'chirdi?", ["Peshovar yaqiniga", "Samarqandga", "Rimga", "Bobilga"], "Hozirgi Pokiston hududi."),
        mcq("Oltin tanga chiqargan Kushon hukmdori kim?", ["Vima Kadfiz", "Diodot", "Antiox", "Doro III"], "Keyin Kanishka ham davom ettirgan."),
    ], terms=[
        ("Chig'ir", "suvni yuqoriga chiqaradigan g'ildirak"),
        ("Oromiy yozuvi", "G'arbiy Osiyoda paydo bo'lgan alifbo yozuvi"),
    ], dates=[
        ("milodiy I asr", "Kushon davlati tuzildi"),
        ("milodiy III asr", "davlatning zaiflashishi"),
    ], people=[
        ("Kudzula Kadfiz", "Kushon davlati asoschisi"),
        ("Kanishka", "eng kuchli Kushon podshosi"),
    ]),

    topic(36, "Buyuk Ipak yo'li", TEXT[36], [
        tf("\"Ipak yo'li\" nomini Rixtgofen bergan.", "T", "1877-yilda."),
        tf("Chjan Syan Farg'onaga hech qachon kelmagan.", "F", "U xunnlardan qochib, Farg'onaga kelgan."),
        tf("Samarqand va Buxoro Ipak yo'lida joylashgan.", "T", "Ular muhim savdo shaharlari edi."),
        tf("Bu yo'ldan faqat ipak tashilgan.", "F", "Don, gilam, ot, tosh va boshqa mollar ham tashilgan."),
        mcq("Yo'lning uzunligi qancha bo'lgan?", ["12 ming km atrofida", "500 km", "100 ming km", "2 ming km"], "Sariq dengizdan O'rtayer dengizigacha."),
        mcq("Badaxshondan nima olib kelingan?", ["La'l toshi", "Ipak", "Guruch", "Papirus"], "Qizil qimmatbaho tosh."),
        mcq("Chjan Syanni kim yuborgan?", ["U-Di", "Sin Shixuandi", "Kanishka", "Ashoka"], "U xunnlarga qarshi ittifoqchi izlagan."),
        mcq("Yo'l nega bilim uchun ham muhim edi?", ["Olim va ustalar ham safar qilgani uchun", "Maktablar yo'lda qurilgani uchun", "Kitob sotish taqiqlangani uchun", "Hamma bir tilda gapirgani uchun"], "G'oyalar va hunarlar tarqalgan."),
    ], terms=[
        ("Karvon", "birga yuradigan savdogarlar va yuk hayvonlari"),
        ("Karvonsaroy", "karvonlar to'xtab dam oladigan joy"),
        ("La'l", "qizil qimmatbaho tosh"),
    ], dates=[
        ("mil. avv. II asr", "Buyuk Ipak yo'li shakllandi"),
        ("1877-yil", "\"Ipak yo'li\" nomi berildi"),
    ], people=[
        ("Chjan Syan", "Xitoy elchisi va sayohatchi"),
        ("F. Rixtgofen", "nemis geografi"),
    ]),
]
