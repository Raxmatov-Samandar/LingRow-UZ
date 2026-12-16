"""8-sinf «Jahon tarixi» (2024) — 8–10-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Granada XI asrda emas, VIII asrdan musulmonlar qo'lida bo'lgan; Nasriylar amirligi 1238-yilda tuzilgan.
- "Birinchi kortes 1137-yilda Kastiliyada, unda dehqonlar ham qatnashgan" — tasdiqlanmagan. 1188-yilda Leonda
  shaharliklar vakillari ham qatnashgan kortes chaqirilgani (YUNESKO e'tirofi) berildi; Salamanka rasadxonasi
  haqidagi da'vo tushirildi. Lissabon poytaxt bo'lgan sana — XIII asr o'rtasi.
- Moskva 1147-yilda "asos solingan" emas, yilnomada ilk bor tilga olingan. Ivan Kalitaning yorlig'i 1320-yillar
  oxiri. Moskvaning Vladimir bilan "1383-yilda birlashgani" sanasi tushirildi.
- Bolgarlar qo'zg'oloni 1185-yilda boshlangan. Yan Gus 1409-yilda rektor bo'lgan. Chexiya 1419-yilda imperiyadan
  "butunlay mustaqil bo'lgani" haqidagi da'vo tushirildi. Piastlar 1370-yilgacha hukm surgan. Mo'g'ullar Vengriyaga
  1241-yilda bostirib kirgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. XIII–XV asrlarda Yevropa davlatlari"

TEXT = {
    8: [
        "## Pireney yarimoroli va rekonkista",
        "711–714-yillarda arablar Pireney yarimorolidagi Vestgot qirolligini bo'ysundirdi; 756-yilda bu yerda xalifalikdan mustaqil Qurdoba amirligi tuzildi. Shimoldagi xristian davlatlari — Kastiliya, Navarra, Aragon va Portugaliya — asrlar davomida yerlarni qaytarib olish uchun kurashdi. Bu jarayon rekonkista deb ataladi (VIII–XV asrlar). Janubdagi Granada amirligi (1238–1492) yarimoroldagi so'nggi musulmon davlati bo'lib, Al-Hamro saroyi bilan mashhur madaniyat markazi edi. 1492-yilda u qulab, Kastiliyaga qo'shildi va rekonkista yakunlandi. Poytaxti Pamplona bo'lgan kichik va qoloqroq Navarra qirolligi 1512-yilda Ferdinand tomonidan bosib olindi.",
        "## Kastiliya va Aragon",
        "Kastiliya yarimoroldagi eng katta qirollik bo'lib, rekonkistada faol qatnashdi; arablarga qarshi kurashgan dehqonlar bu yerda nisbatan erta qaramlikdan qutuldi. Toifa vakillari yig'ini — kortes Pireneyda juda erta paydo bo'ldi: 1188-yilda Leonda shaharliklar vakillari ham qatnashgan kortes chaqirilgan. Qirol Alfonso X (1252–1284) Rim huquqiga tayangan \"Yetti bo'lim\" qonunlar to'plamini yaratdi, ispan tilida tarix yozdirdi va Toledo tarjima maktabini Yevropa ilmining markaziga aylantirdi — bu yerda Markaziy Osiyo olimlarining asarlari ham arab tilidan lotinchaga tarjima qilingan. Sitsiliya, Sardiniya, Neapol va Balear orollarini o'z ichiga olgan Aragon esa zaif markaziy hokimiyatli davlat edi.",
        "## Ispaniyaning birlashuvi",
        "1469-yilda aragonlik Ferdinand va kastiliyalik Izabella turmush qurdi. Ikki qirollik alohida kengash va kortesini saqlagan bo'lsa ham, yagona siyosiy ittifoqqa aylandi — yagona Ispaniya shu tariqa vujudga keldi. 1492-yilda Granada, 1512-yilda Navarra qo'shilib, Portugaliyadan tashqari butun yarimorol Ispaniya tarkibiga kirdi.",
        "## Portugaliya",
        "868-yilda rekonkista jarayonida Portugaliya grafligi tuzildi, 1139-yilda Afonso Enrikesh o'zini qirol deb e'lon qildi. XIII asrda Portugaliya bugungi chegaralariga ega bo'ldi, poytaxt Lissabonga ko'chdi, kortes ishlay boshladi. Qirol Dinish flotni kuchaytirdi va universitetga asos soldi (keyin Koimbraga ko'chirilgan). XV asrda Avislar sulolasidan Joan I davrida dengiz ekspeditsiyalari va mustamlakachilik boshlandi. 1498-yilda Vasko da Gama Hindistonga dengiz yo'lini ochdi, 1500-yilda Pedru Kabral Braziliyaga yetib bordi.",
        "## Kastiliya va Amir Temur",
        "Kastiliya qiroli Enrike III 1402-yilda Payo de Sotomayor va Ernan Sanches boshchiligidagi elchilarni Amir Temur huzuriga yubordi. Temur ularni yaxshi kutib olib, o'z elchisi Muhammad Qozi orqali maktub va sovg'alar jo'natdi. Javoban 1403-yilda Rui Gonsales de Klavixo boshchiligidagi elchilik yo'lga chiqdi va Konstantinopol, Trapezund orqali 1404-yilda Samarqandga yetdi. Klavixo 1406-yilda vataniga qaytib, safar kundaligini yozdi. Unda Samarqand binolari, Temur saroyi tartiblari, savdo aloqalari tasvirlangan; asar ilk bor 1582-yilda Sevilyada nashr etilgan.",
    ],
    9: [
        "## Kiyev Rusining parchalanishi",
        "XII asrning birinchi yarmida Mstislav I vafotidan keyin Kiyev Rusi o'ndan ortiq mustaqil knyazlikka bo'linib ketdi: Kiyev, Galich-Volin, Vladimir-Suzdal, Smolensk, Ryazan, Tver, Novgorod va boshqalar. Hamma joyda knyaz, uning qo'shini va shahar yig'ini bor edi, ammo kuchlar nisbati turlicha bo'lgan: janubda zodagonlar kuchli monarxiya, shimoli-sharqda kuchli knyaz hokimiyati, shimoli-g'arbda zodagonlar respublikasi qaror topdi. 1136-yilda Novgorodda knyaz haydalib, respublika o'rnatildi: oliy hokimiyat xalq yig'ini — vechega tegishli bo'lib, u shahar hokimini, yepiskopni saylar va knyazni shartnoma asosida taklif qilardi. Amalda hokimiyat boy zodagonlar qo'lida edi. Vladimir-Suzdal knyazi Yuriy Dolgorukiy davrida, 1147-yilda Moskva ilk bor yilnomada tilga olingan.",
        "## Mo'g'ullar bosqini",
        "Tarqoqlik mudofaa qobiliyatini pasaytirdi. 1237-yilda Chingizxonning nabirasi Botuxon rus yerlariga yurish boshladi: Ryazan, Vladimir va boshqa shaharlar egallandi, 1240-yilda Kiyev bosib olindi. Rus yerlari Oltin O'rdaga bo'ysundirildi: knyazliklar har yili soliq to'lab, knyazlar xondan hukmronlik yorlig'ini olishi kerak edi.",
        "## Shved va nemis ritsarlari",
        "1240-yilda Novgorod yerlariga shvedlar hujum qildi. Yosh knyaz Aleksandr Yaroslavich ularni Neva daryosi bo'yida yengib, Aleksandr Nevskiy nomini oldi. O'sha yili Livoniya ritsarlari Izborsk va Pskovni egalladi. Nevskiyning nufuzidan cho'chigan zodagonlar uni shahardan chiqarib yuborgan edi, ammo xalq talabi bilan u qaytarildi. U Pskovni ozod qildi va 1242-yil 5-aprelda Chud ko'li muzi ustidagi jangda ritsarlarni tor-mor etdi.",
        "## Moskvaning yuksalishi",
        "XIII asr oxirida Aleksandr Nevskiyning o'g'li Daniil Moskva knyazligiga asos soldi. Mitropolit Pyotrning Moskvaga ko'chishi uning mavqeini oshirdi. Ivan Kalita (1325–1340) Oltin O'rdadan rus yerlarida soliq yig'ish huquqini olib, boyidi va qo'shni yerlarni qo'shib oldi. Dmitriy Ivanovich davrida Moskva kuchaygach, Oltin O'rda beklarbegi Mamay unga qarshi yurish qildi, ammo 1380-yilda Don bo'yidagi Kulikovo maydonida yengildi; knyaz Dmitriy Donskoy nomini oldi. 1382-yilda To'xtamishxon Moskvani yoqib, soliqni qayta tikladi.",
        "## Ozodlik va birlashuv",
        "Amir Temur To'xtamishxonni 1391 va 1395-yillarda tor-mor etdi; 1395-yilgi Terek bo'yidagi jangdan keyin Oltin O'rda qattiq zaiflashdi. Bu rus yerlarining ozod bo'lishini tezlashtirgan omillardan biri bo'ldi. Ivan III davrida Novgorod (1478), Tver va boshqa yerlar qo'shildi; 1480-yilda Moskva O'rdaga soliq to'lashni butunlay to'xtatdi va ikki asrlik qaramlik tugadi. 1547-yilda Ivan IV podsho unvonini oldi.",
    ],
    10: [
        "## Bolgariya va Serbiya",
        "Bolgariya 1018-yildan Vizantiyaga qaram edi. 1185-yilda aka-uka Asen va Pyotr qo'zg'olon ko'tarib, Ikkinchi Bolgariya podshohligini tikladi. Ivan Asen II davrida u Bolqondagi eng katta davlatga aylandi: Frakiya, Makedoniya va Epirning bir qismi qo'shildi, oltin tanga zarb qilindi. Bolgar charmidan tikilgan poyabzallar G'arbda xaridorgir, bolgar savdogarlari Shampan yarmarkalarida ham qatnashgan. Zodagonlar nizosi va tashqi hujumlar mamlakatni zaiflashtirib, XIII asr oxirida dehqonlar qo'zg'oloni bo'ldi; XIV asrda Bolgariya uch qismga bo'linib, 1396-yilda Usmoniylar qo'liga o'tdi. Serbiya XIII asr boshida Nemanya sulolasi davrida qirollikka aylandi. Stefan Dushan (1331–1355) davrida u Bolqonning eng qudratli davlati bo'lib, qonunlar to'plami qabul qilindi. Undan keyin davlat parchalandi. 1389-yilgi Kosovo jangida sulton Murod I serb jangchisi Milosh Obilich qo'lida halok bo'ldi, ammo serblar yengildi; 1459-yilda Serbiya butunlay Usmoniylarga o'tdi.",
        "## Chexiya va guschilar",
        "Bogemiya deb ham atalgan Chexiyaning o'z qiroli bo'lsa ham, u Germaniya imperiyasi tarkibida edi. Pshemisl Otakar II davrida uning hududi Adriatikagacha kengaydi, u imperator taxtiga ham da'vo qildi. Lyuksemburglar davrida seym muntazam chaqirildi, Praga Yevropaning yirik savdo markaziga aylandi. Cherkovga katta soliqlar va indulgensiya savdosi noroziliklarga sabab bo'ldi. Praga universiteti rektori Yan Gus bu illatlarni tanqid qilib, ibodatni chex tilida o'tkazishni taklif etdi. Uni Konstans soboriga chaqirishdi va daxlsizlik va'da qilinganiga qaramay, 1415-yilda gulxanda yoqishdi. 1419-yilda Pragada qo'zg'olon boshlandi; o'zlarini guschilar deb atagan qo'zg'olonchilar imperator Sigizmundning salib yurishlarini qaytardi, ammo ikki oqimga bo'linib, 1434-yilda yengildi. Guschilar harakati keyingi cherkov islohotlariga yo'l ochdi.",
        "## Polsha",
        "960–1370-yillarda Polshani Piastlar sulolasi boshqargan. Boleslav III dan keyin mamlakat ko'plab viloyatlarga bo'linib, qirol unvoni ham deyarli yo'qoldi. Tevton ordeni Prussiya va Pomoryeni egallab, Polshaning Boltiq dengiziga chiqishini to'sdi. XIV asr boshida Vladislav I mamlakatni birlashtirib, qirollikni tikladi; uning o'g'li Kazimir III markaziy boshqaruvni kuchaytirdi, yangi shahar va qo'rg'onlar qurdi, pul tizimini tartibga soldi. XV asrda ikki palatali umumdavlat seymi shakllandi. Polyak dehqonlarining ko'pchiligi shaxsan erkin bo'lsa ham, panlar ularni sud qilish huquqiga ega edi.",
        "## Vengriya",
        "Ugro-fin tillari guruhiga mansub vengerlar (mojorlar) IX asr oxirida Dunay havzasiga kelib, davlat tuzdi. Arpadlar sulolasidan Ishtvan (Stefan) 1000-yilda qirol toji kiyib, xristianlikni qabul qildi va mamlakatni birlashtirdi. 1222-yilda Andrash II \"Oltin bulla\"ni chiqardi: u Angliyaning Buyuk xartiyasiga qiyoslanadi, ishpanlar vakolatini cheklab, ritsarlarga soliqdan ozodlik va yig'inlarda qatnashish huquqini berdi. 1241-yilda Botuxon qo'shinlari Vengriyani vayron qildi. 1301-yilda Arpadlar sulolasi tugadi, 1308-yildan Anjuylar hukm surdi; Layosh I davrida Vengriya qudratli davlatga aylandi. Keyinchalik u Usmoniylar va Gabsburglar o'rtasida bo'lib olindi.",
    ],
}

TOPICS = [
    topic(8, "Pireney yarimoroli mamlakatlari: Ispaniya va Portugaliya", TEXT[8], [
        tf("Granada amirligi 1492-yilda qulagan.", "T", "Shu bilan rekonkista yakunlangan."),
        tf("Ferdinand va Izabellaning nikohi 1469-yilda bo'lgan.", "T", "Bu Ispaniya birlashuviga asos bo'ldi."),
        tf("Portugaliya 1492-yilda Ispaniyaga qo'shib olingan.", "F", "U mustaqil qolgan."),
        tf("Klavixo Amir Temur huzuriga Fransiya qiroli tomonidan yuborilgan.", "F", "Uni Kastiliya qiroli Enrike III yuborgan."),
        mcq("Pireney yarimorolini arablardan qaytarib olish jarayoni qanday ataladi?", ["Rekonkista", "Reformatsiya", "Renessans", "Inkvizitsiya"], "VIII–XV asrlarda davom etgan."),
        mcq("Ispaniyadagi vakillik yig'ini qanday atalgan?", ["Kortes", "Seym", "Veche", "Parlament"], "Ispancha \"o'rin, joy\"."),
        mcq("\"Yetti bo'lim\" qonunlar to'plamini yaratgan qirol kim?", ["Alfonso X", "Ferdinand", "Enrike III", "Pedro I"], "1252–1284-yillarda hukm surgan."),
        mcq("Hindistonga dengiz yo'lini ochgan dengizchi kim?", ["Vasko da Gama", "Pedru Kabral", "Kolumb", "Magellan"], "1498-yilda."),
    ], terms=[
        ("Rekonkista", "Pireneyni arablardan qaytarib olish"),
        ("Kortes", "Ispaniya va Portugaliyadagi vakillik yig'ini"),
    ], dates=[
        ("1139-yil", "Portugaliya qirolligi"),
        ("1469-yil", "Ferdinand va Izabella nikohi"),
        ("1492-yil", "Granada qulashi"),
        ("1403–1406-yillar", "Klavixo elchiligi"),
    ], people=[
        ("Alfonso X", "Kastiliya qiroli"),
        ("Rui Gonsales de Klavixo", "Kastiliya elchisi"),
        ("Vasko da Gama", "portugal dengizchisi"),
    ]),

    topic(9, "Rus knyazliklarida ijtimoiy-siyosiy hayot", TEXT[9], [
        tf("\"Muz ustidagi jang\" 1242-yilda Chud ko'lida bo'lgan.", "T", "Aleksandr Nevskiy g'olib chiqqan."),
        tf("Kulikovo jangi 1380-yilda bo'lgan.", "T", "Dmitriy Donskoy g'alaba qozongan."),
        tf("Novgorodda oliy hokimiyat merosxo'r knyazga tegishli bo'lgan.", "F", "Oliy hokimiyat vechega tegishli edi."),
        tf("Kulikovo g'alabasidan keyin ruslar O'rdaga soliq to'lashni darhol to'xtatgan.", "F", "1382-yilda To'xtamish soliqni qayta tiklagan; to'liq ozodlik 1480-yilda."),
        mcq("Kiyevni 1240-yilda egallagan kim?", ["Botuxon", "Mamay", "To'xtamishxon", "Chingizxon"], "Chingizxonning nabirasi."),
        mcq("Oltin O'rdadan soliq yig'ish huquqini olgan Moskva knyazi kim?", ["Ivan Kalita", "Ivan III", "Dmitriy Donskoy", "Yuriy Dolgorukiy"], "1325–1340-yillarda hukm surgan."),
        mcq("Shvedlarni Neva bo'yida yengan knyaz kim?", ["Aleksandr Nevskiy", "Dmitriy Donskoy", "Ivan III", "Mstislav I"], "1240-yilda."),
        mcq("Rus yerlarining O'rdaga qaramligi qaysi yili tugagan?", ["1480", "1380", "1240", "1547"], "Ivan III davrida."),
    ], terms=[
        ("Veche", "slavyanlarda xalq yig'ini"),
        ("Yorliq", "xon bergan hukmronlik hujjati"),
        ("Knyaz", "rus yerlari hukmdori"),
    ], dates=[
        ("1136-yil", "Novgorod respublikasi"),
        ("1237–1240-yillar", "Botuxon yurishi"),
        ("1380-yil", "Kulikovo jangi"),
        ("1395-yil", "Amir Temur To'xtamishni yengdi"),
    ], people=[
        ("Aleksandr Nevskiy", "Novgorod knyazi"),
        ("Dmitriy Donskoy", "Moskva knyazi"),
        ("Ivan III", "Moskva buyuk knyazi"),
    ]),

    topic(10, "Bolqon mamlakatlari, Markaziy va Sharqiy Yevropa", TEXT[10], [
        tf("Kosovo jangi 1389-yilda bo'lgan.", "T", "Sulton Murod I halok bo'lgan."),
        tf("Yan Gus 1415-yilda Konstansda gulxanda yoqilgan.", "T", "Daxlsizlik va'dasiga qaramay."),
        tf("Vengriya \"Oltin bulla\"si 1222-yilda Angliyada qabul qilingan.", "F", "Uni Vengriya qiroli Andrash II chiqargan."),
        tf("Polshaning Boltiq dengiziga chiqishini Ganza ittifoqi to'sgan.", "F", "Tevton ordeni to'sgan."),
        mcq("Serbiyani eng qudratli davlatga aylantirgan qirol kim?", ["Stefan Dushan", "Ivan Asen II", "Kazimir III", "Ishtvan"], "1331–1355-yillarda hukm surgan."),
        mcq("Vengriyaning birinchi qiroli kim?", ["Ishtvan", "Layosh I", "Andrash II", "Arpad"], "1000-yilda toj kiygan."),
        mcq("Polsha va Chexiyadagi vakillik yig'ini qanday atalgan?", ["Seym", "Kortes", "Veche", "Sinyoriya"], "Seym."),
        mcq("Ikkinchi Bolgariya podshohligi qachon tugatilgan?", ["1396", "1185", "1459", "1018"], "Usmoniylar qo'liga o'tgan."),
    ], terms=[
        ("Pan", "Polsha va Chexiyada yirik yer egasi"),
        ("Seym", "Polsha va Chexiyadagi vakillik yig'ini"),
        ("Indulgensiya", "gunohlar kechirilishi haqidagi pullik yorliq"),
        ("Ishpan", "Vengriyadagi viloyat boshlig'i"),
    ], dates=[
        ("1185-yil", "Bolgarlar qo'zg'oloni"),
        ("1222-yil", "Vengriya Oltin bullasi"),
        ("1389-yil", "Kosovo jangi"),
        ("1415-yil", "Yan Gus qatl etildi"),
    ], people=[
        ("Yan Gus", "chex islohotchisi"),
        ("Stefan Dushan", "Serbiya qiroli"),
        ("Kazimir III", "Polsha qiroli"),
    ]),
]
