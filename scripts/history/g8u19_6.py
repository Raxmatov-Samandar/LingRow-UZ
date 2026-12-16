"""8-sinf «O'zbekiston tarixi» (2019) — 19–22-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ernazar elchi madrasasini Yekaterina II mablag'iga qurilgan degan ma'lumot manbalarda bahsli — "rivoyatga ko'ra".
- A. Byornsning "arman savdogari" qiyofasida kelgani tasdiqlanmagan — kiritilmadi; Murkford — Uilyam Murkroft.
- Amir Haydarning "umumiy majburiy ta'lim" islohoti darslik ma'lumoti sifatida ehtiyotkor berildi.
- Shashmaqom 2003-yilda YUNESKO tomonidan nomoddiy meros durdonasi deb e'lon qilingan (O'zbekiston va Tojikiston).
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Buxoro xonligi va Buxoro amirligi"
CHAPTER3 = "III bob. Xiva xonligi"

TEXT = {
    19: [
        "## Buxoro",
        "Shaharlar hokimiyat tayanchi, savdo-hunarmandchilik va ilm markazi edi. 2500 yillik Buxoro 1533-yilda poytaxt bo'lib, ashtarxoniylar va mang'itlar davrida ham (1601–1920) shunday qoldi. U butun O'rta Osiyoning ma'rifat markazi bo'lib, Xiva, Qo'qon, Hisor va Rossiyaning musulmon viloyatlaridan talabalar kelgan. Shahar 12 darvozali devor bilan o'ralgan, 60 mingga yaqin aholi yashagan; unda 100 dan ortiq madrasa, 300 dan ortiq masjid, 38 karvonsaroy bo'lib, har yili 12–15 ming tuya yuk kelgan. Savdo va savdogarlar xavfsizligiga karvonboshi javob bergan.",
        "## Samarqandning tiklanishi",
        "Ashtarxoniylar davridagi urushlar va ko'chmanchilar hujumi tufayli Samarqand xarobaga aylangan edi. Muhammad Rahim shaharni tiklashni suv chiqarishdan boshladi, ammo aholi juda kam edi. Amir Shohmurod boshqa shaharlardan aholini majburan ko'chirib keltirdi; manbalarga ko'ra, obodonchilik 1780-yilda boshlanib, 1809-yilga kelib Samarqand yana shahar qiyofasiga kirdi. XIX asr boshida u 6 darvozali devor bilan o'ralib, ko'chalar darvozalarni Registon bilan bog'lagan, aholisi 25–30 ming kishiga yetgan.",
        "## Hunarmandchilik va ichki savdo",
        "To'qimachilik asosiy hunar edi: Buxoro olachasi, bo'zi, chiti va shoyisi, Samarqandning to'q qizil baxmali mashhur bo'lgan. Temirchilar o'roq, pichoq, qurol yasagan; zargarlik, kulolchilik, yog'och o'ymakorligi, gilam va namat to'qish, charmdan egar-jabduq tayyorlash rivojlangan. Har bir hunar mahsuloti bozorda alohida rastada sotilgan. Buyuk ipak yo'lining ahamiyati XVI asrdan pasayishi Buxoroning jahon bozoridagi o'rnini zaiflashtirdi va hunarmandchilik sanoat darajasiga ko'tarilmadi. Xaridorni aldagan kishi bozorda sazoyi qilingan. Bozorlar jamoat markazi ham bo'lib, unda farmonlar o'qilgan, bayram tomoshalari o'tkazilgan.",
        "## Tashqi savdo",
        "Buxoro Hindiston, Afg'oniston, Eron, Xitoy bilan savdo qilib, ip gazlama, baxmal, qog'oz, egar-jabduq, meva chiqargan; asosiy transport tuya edi. Buxoroda hind savdogarlari yashaydigan alohida mahallalar bo'lgan. Rossiya bilan savdo ayniqsa o'sdi: 1804-yilda Orenburgda Buxoro savdogarlarining qarorgohi qurildi. Amirlik paxtasini Rossiyaga sotib, undan sanoat mollari olgan; darslik ma'lumotiga ko'ra, Rossiyaning O'rta Osiyo bilan savdosida amirlik ulushi 1844-yilda 25, 1864-yilda 42 foizga yetgan.",
    ],
    20: [
        "## Tashqi siyosat tamoyillari",
        "Amirlik O'rta Osiyodagi uch o'zbek davlati orasida yetakchi bo'lish va imkon bo'lsa qo'shnilarni bo'ysundirish, Xurosonda o'rnashish, Rossiya va boshqa davlatlar bilan savdoni rivojlantirish, musulmonlarning Astraxan orqali hajga borishini ta'minlashga intilgan.",
        "## Rossiya bilan munosabatlar",
        "XVIII asrning so'nggi choragida elchi Ernazarbiy (Ernazar Maqsudov) Rossiyaga ikki bor borib, o'zaro ishonchli munosabatlar o'rnatishga xizmat qildi; rivoyatga ko'ra, Buxorodagi Ernazar elchi madrasasi Yekaterina II ajratgan mablag'ga qurilgan. U Astraxanda jome masjidi qurilishiga va buxoroliklarning u orqali erkin hajga borishiga erishdi. 1797-yilda Shohmurod Polvonquli qurchini yuborib, Eron bilan urush bo'lsa birga harakat qilishni taklif qildi, ammo Rossiya rozi bo'lmadi. Amir Haydar yaylov, po'lat sotish va karvonlarni qaroqchilardan himoya qilish masalalarini, Nasrullo esa bojlarni kamaytirish, tog'-kon mutaxassislari va zambarak sotishni so'radi. 1858-yilda polkovnik Ignatyev elchiligi keldi — bu mustaqil Buxoroga yuborilgan so'nggi rus elchiligi bo'ldi: Buxoro savdogarlariga imtiyozlar berildi, amir esa ingliz elchilarini qabul qilmaslikka va'da berdi.",
        "## Angliya-Rossiya raqobati",
        "XIX asrning birinchi yarmida Buyuk Britaniya va Rossiya o'rtasida O'rta Osiyo uchun raqobat kuchaydi — har ikki mustamlakachi davlat bu yerning bozorlari va xomashyosiga ega bo'lishni istardi. Hindistonda o'rnashgan Britaniya 1825-yilda Uilyam Murkroft, 1832-yilda Aleksandr Byorns ekspeditsiyalarini yubordi; ular xonlikni o'rganib, razvedka ma'lumotlari to'pladi va mahalliy tarafdorlar izladi. Hindistondan kirgan ingliz mollari bu yerda ancha arzon sotila boshladi. 1839-yilda Britaniya Afg'onistonga urush ochgach, raqobat keskinlashdi.",
        "## Bosqinchilik sabablari",
        "Qrim urushidagi mag'lubiyat Rossiya uchun O'rta Osiyoning strategik ahamiyatini ko'rsatdi: bu yerni egallash Hindistonga tahdid solib, Britaniyani Qora dengizdagi bosimdan qaytarish imkonini berardi. Ikkinchidan, O'rta Osiyo o'sib borayotgan rus sanoatini arzon xomashyo, ayniqsa paxta bilan ta'minlashi mumkin edi. Shu sababli Rossiya do'stona ko'rinsa-da, mintaqani bosib olishga yashirincha tayyorlandi va Ignatyevdan keyin elchi yubormadi.",
    ],
    21: [
        "## Ilm-fan va tarix",
        "Diniy mutaassiblik mang'itlar davrida ham tabiiy va texnika fanlari rivojiga to'sqinlik qildi, shu sababli asosiy asarlar tarix, adabiyot va san'at sohasida yaratildi. Muhammad Ya'qub ibn Doniyolbiyning \"Gulshan ul-muluk\" asari Buxoroning qadimgi tarixi va XVIII–XIX asr boshidagi voqealarni yoritadi. Mirzo Shams Buxoriyning Buxoro, Qo'qon va Qashqar voqealari haqidagi asari, Mir Olim Buxoriyning \"Fathnomayi sultoniy\", \"Tarixi Amir Haydar\" ham muhim manbalardir.",
        "## Adabiyot",
        "Muhammadniyoz Nishotiy 1778-yilda majoziy \"Husn-u Dil\" dostonini yaratdi: unda Aql, Husn, Vafo, Ishq kabi ijobiy va Raqib, Fasod, Nafs kabi salbiy obrazlar kurashida ezgulik g'olib chiqadi. Uning \"Qushlar munozarasi\"da 14 qush bahsi orqali jaholat va mansabparastlik tanqid qilinadi. Mujrim Obid ijtimoiy adolatsizlikni qoralagan. Tug'ma ko'zi ojiz shoir Vola (1770–1842) ikki devon tuzib, xalq kulfatlarini kuylagan.",
        "## Tasviriy san'at va musiqa",
        "Buxoroda xattotlik, miniatura va kitob bezash san'ati rivojlandi: Mir Ma'sum Olamiyon \"Axloqi Muhsiniy\" va Sa'diy asarlarini rasmlar bilan bezadi, Mirzo Sodiq Jondoriy Sa'diy va Hofiz asarlariga rasm ishladi. Olim va shoir Ahmad Donish (1827–1897) 20 yil saroy kutubxonasida xattot va rassom bo'lib ishladi. Buxoro Shashmaqom vatani hisoblanadi: u Buzruk, Rost, Navo, Dugoh, Segoh va Iroq maqomlaridan, 250 dan ortiq kuy va ashuladan iborat; she'riy matnlari Rudakiy, Jomiy, Navoiy, Fuzuliy, Bedil, Nodira, Mashrab lirikasidan olingan. Shashmaqom ustoz-shogird an'anasida og'zaki o'tib kelgan va YUNESKO tomonidan insoniyatning nomoddiy merosi durdonasi deb e'tirof etilgan.",
        "## Ta'lim",
        "Ta'lim tizimi maktabxona va madrasadan iborat bo'lib qoldi; maktablar asosan masjidlar qoshida, imomlar rahbarligida ishlagan. Darslikda keltirilishicha, Amir Haydar 1803–1804-yillarda barcha fuqarolar uchun zaruriy umumiy ta'lim joriy etishga harakat qilgan. Buxoroda 60 madrasa va 300 masjid bo'lib, madrasalarda 9–10 ming talaba o'qigan; tarix \"Tarixi Iskandariy\" va Juvayniyning \"Tarixi Jahonkushoy\" asarlari asosida o'tilgan. Ta'lim xarajatlari vaqf daromadidan qoplangan, Amir Haydarning o'zi ham talabalarga ma'ruza o'qigan.",
    ],
    22: [
        "## Xorazmning mustaqilligi tiklanishi",
        "Shayboniyxon hujumi arafasida Xorazm Husayn Boyqaroning Xuroson davlatiga qarashli bo'lib, uni qo'ng'irot qabilasidan Chin So'fi boshqargan. 1505-yilda Shayboniyxon, 1510-yilda Shoh Ismoil Xorazmni egalladi. Safaviylarga qarshi kurashni Vazir shahrining qozisi Umar qori boshladi, Sayid Hisomiddin ham xalqni ko'tarishda katta rol o'ynadi. Hokimiyat qonuniy bo'lishi uchun taxtga Shaybon avlodidan bo'lgan Berka Sultonning o'g'li Elbarsxon taklif etildi; bu xonadon Shayboniyxon xonadoni bilan dushman edi, chunki 1480-yilda Shayboniyxon Berka Sultonni o'ldirgan edi.",
        "## Arabshohiylar sulolasi",
        "1512-yilda Elbarsxon taxtga o'tqazildi va Xorazm mustaqilligi tiklandi; bu davlat keyinchalik Xiva xonligi deb ataldi. Poytaxt Vazirdan Urganchga ko'chirildi. Sulola Shaybon naslidan Arabshoh ibn Po'lod avlodi bo'lgani uchun arabshohiylar deb ham ataladi va 1770-yilgacha hukmronlik qildi.",
        "## Ijtimoiy-iqtisodiy ahvol",
        "Xonlik ham ko'plab mulklarga bo'lindi; yirik o'zbek qabilalari boshliqlari amalda mustaqil bo'lib, markazga bo'ysunmaslikka intildi. XVI asrning 70-yillarida Amudaryo o'zanini o'zgartirib, Orol tomon oqa boshladi: eski o'zan atrofidagi yerlar cho'lga aylanib, aholi ko'chishga majbur bo'ldi. Buxoroning ikki marta bosib olishi, qabila nizolari va og'ir soliqlar savdo va xo'jalikka katta zarar yetkazdi.",
        "## Xiva va Buxoro",
        "Ikki xonlik o'rtasida sovuq munosabatlar hukm surdi: har biri hududini boshqasi hisobiga kengaytirishga urinardi, hukmron sulolalar ham bir-biriga g'anim edi. 1537–1538-yillarda Ubaydullaxon Xorazmni bo'ysundirib, o'g'li Abdulazizni noib qilib qo'ydi, ammo xorazmliklar kurashi natijasida mustaqillik tez orada tiklandi.",
    ],
}

TOPICS = [
    topic(19, "Amirlik shaharlari. Ichki va tashqi savdo", TEXT[19], [
        tf("Buxoro shahriga 12 ta darvoza orqali kirilgan.", "T", "Shahar devor bilan o'ralgan edi."),
        tf("1804-yilda Orenburgda Buxoro savdogarlari qarorgohi qurilgan.", "T", "Rossiya bilan savdo o'sib borgan."),
        tf("Mang'itlar davrida Samarqand eng gullagan shahar bo'lib, tiklashga hojat bo'lmagan.", "F", "U xarobaga aylangan, Shohmurod davrida qayta tiklangan."),
        tf("Amirlikda hunarmandchilik yirik mashinalashgan sanoatga aylangan.", "F", "Hunarmandchilik sanoat darajasiga ko'tarilmagan."),
        mcq("Samarqandni qayta tiklashda katta rol o'ynagan amir kim?", ["Shohmurod", "Nasrullo", "Haydar", "Muzaffar"], "U aholini boshqa shaharlardan ko'chirib keltirgan."),
        mcq("Samarqandning qaysi gazlamasi mashhur bo'lgan?", ["To'q qizil baxmal", "Olacha", "Chit", "Atlas"], "Buxoro olachasi va chiti mashhur edi."),
        mcq("Asosiy savdo transporti nima bo'lgan?", ["Tuya", "Ot", "Arava", "Kema"], "Karvonlarda yuzlab tuyalar bo'lgan."),
        mcq("Savdogarlar xavfsizligiga kim mas'ul bo'lgan?", ["Karvonboshi", "Muhtasib", "Mirob", "Qorovulbegi"], "Karvonboshi."),
    ], terms=[
        ("Karvonsaroy", "savdogarlar to'xtaydigan joy"),
        ("Rasta", "bozordagi bir xil mollar qatori"),
        ("Sazoyi", "jamoat oldida sharmanda qilish jazosi"),
    ], dates=[
        ("1780–1809-yillar", "Samarqandning tiklanishi"),
        ("1804-yil", "Orenburgdagi qarorgoh"),
    ], people=[
        ("Amir Shohmurod", "Samarqandni tiklagan"),
    ]),

    topic(20, "Buxoro amirligining tashqi siyosati", TEXT[20], [
        tf("1858-yilgi Ignatyev elchiligi mustaqil Buxoroga yuborilgan so'nggi rus elchiligi bo'lgan.", "T", "Keyin Rossiya elchi yubormagan."),
        tf("Qrim urushidagi mag'lubiyat Rossiyaning O'rta Osiyoga qiziqishini kuchaytirgan.", "T", "Hindistonga tahdid solish imkoni muhim edi."),
        tf("Rossiya 1797-yilda Shohmurodning Eronga qarshi ittifoq taklifini qabul qilgan.", "F", "Yevropadagi muammolar bilan band bo'lgani uchun rad etgan."),
        tf("Buyuk Britaniya O'rta Osiyoga hech qanday ekspeditsiya yubormagan.", "F", "1825 va 1832-yillarda ekspeditsiyalar yuborgan."),
        mcq("XVIII asr oxirida Rossiyaga ikki bor borgan Buxoro elchisi kim?", ["Ernazarbiy", "Polvonquli qurchi", "Niyozbek", "Hakimbiy"], "Ernazar Maqsudov."),
        mcq("1832-yilda Buxoroga kelgan ingliz kim?", ["Aleksandr Byorns", "Uilyam Murkroft", "Ignatyev", "Jenkinson"], "Murkroft 1825-yilda kelgan."),
        mcq("Britaniya qaysi yili Afg'onistonga urush boshlagan?", ["1839", "1825", "1858", "1853"], "Birinchi ingliz-afg'on urushi."),
        mcq("Rossiyaning O'rta Osiyoni egallashdan iqtisodiy maqsadi nima edi?", ["Arzon xomashyo olish", "Neft qazish", "Dengizga chiqish", "Oltin sotish"], "Ayniqsa paxta."),
    ], terms=[
        ("Elchilik", "rasmiy diplomatik vakillik"),
        ("Mustamlaka", "boshqa davlatga qaram hudud"),
        ("Raqobat", "ustunlik uchun kurash"),
    ], dates=[
        ("1797-yil", "Polvonquli qurchi elchiligi"),
        ("1825-yil", "Murkroft ekspeditsiyasi"),
        ("1832-yil", "Byorns missiyasi"),
        ("1858-yil", "Ignatyev elchiligi"),
    ], people=[
        ("Ernazarbiy", "Buxoro elchisi"),
        ("Aleksandr Byorns", "ingliz razvedkachisi"),
        ("N. Ignatyev", "rus elchisi"),
    ]),

    topic(21, "Buxoro amirligida madaniy hayot", TEXT[21], [
        tf("\"Husn-u Dil\" dostonini Nishotiy yozgan.", "T", "1778-yilda."),
        tf("Shashmaqom oltita maqomdan iborat.", "T", "Buzruk, Rost, Navo, Dugoh, Segoh, Iroq."),
        tf("Mang'itlar davrida tabiiy va texnika fanlari jadal rivojlangan.", "F", "Diniy mutaassiblik bunga imkon bermagan."),
        tf("Shoir Vola ko'zi ojiz bo'lgani uchun ijod qilmagan.", "F", "U ikki devon tuzgan."),
        mcq("\"Gulshan ul-muluk\" asari muallifi kim?", ["Muhammad Ya'qub ibn Doniyolbiy", "Mirzo Shams Buxoriy", "Ahmad Donish", "Mir Olim Buxoriy"], "Ikki qismli tarixiy asar."),
        mcq("Ahmad Donish saroy kutubxonasida necha yil ishlagan?", ["20 yil", "5 yil", "40 yil", "2 yil"], "Xattot va rassom sifatida."),
        mcq("Madrasalarda tarix qaysi asar asosida o'qitilgan?", ["Tarixi Jahonkushoy", "Boburnoma", "Zafarnoma", "Shajarai turk"], "Juvayniy asari va \"Tarixi Iskandariy\"."),
        mcq("Nishotiyning qushlar bahsi tasvirlangan asari qaysi?", ["Qushlar munozarasi", "Hayvonotnoma", "Husn-u Dil", "Mantiq ut-tayr"], "Unda 14 qush bahslashadi."),
    ], terms=[
        ("Maqom", "musiqiy uslub, kuy va ashula turkumi"),
        ("Miniatura", "kitobdagi mayda rasm"),
        ("Xattotlik", "chiroyli yozuv san'ati"),
    ], dates=[
        ("1778-yil", "\"Husn-u Dil\" yaratildi"),
        ("1803–1804-yillar", "Amir Haydarning ta'lim islohoti"),
    ], people=[
        ("Muhammadniyoz Nishotiy", "shoir"),
        ("Vola", "shoir"),
        ("Ahmad Donish", "olim, rassom"),
    ]),

    topic(22, "Xiva xonligining tashkil topishi", TEXT[22], [
        tf("Elbarsxon 1512-yilda Xorazm taxtiga o'tqazilgan.", "T", "Xiva xonligi shu yildan boshlanadi."),
        tf("Xiva shayboniylari arabshohiylar deb ham ataladi.", "T", "Arabshoh ibn Po'lod avlodi."),
        tf("Elbarsxon Shayboniyxon xonadoni bilan juda do'st bo'lgan.", "F", "Ikki xonadon bir-biriga dushman edi."),
        tf("Ubaydullaxon Xorazmni 1537–1538-yillarda butunlay o'z davlatiga qo'shib olgan.", "F", "Xorazm mustaqilligi tez orada tiklangan."),
        mcq("Safaviylarga qarshi kurashni boshlagan Vazir qozisi kim?", ["Umar qori", "Sayid Hisomiddin", "Chin So'fi", "Berka Sulton"], "Umar qori."),
        mcq("Elbarsxon poytaxtni qayerga ko'chirgan?", ["Urganchga", "Xivaga", "Vazirga", "Hazoraspga"], "Vazirdan Urganchga."),
        mcq("Arabshohiylar Xivada qaysi yilgacha hukmronlik qilgan?", ["1770", "1512", "1804", "1640"], "1770-yilgacha."),
        mcq("XVI asrning 70-yillarida Xiva iqtisodiy inqiroziga sabab bo'lgan tabiiy hodisa qaysi?", ["Amudaryoning o'zan o'zgartirishi", "Zilzila", "Qurg'oqchilik", "Toshqin"], "Daryo Orol tomon oqa boshlagan."),
    ], terms=[
        ("Noib", "hukmdor o'rinbosari"),
        ("Arabshohiylar", "Xivadagi shayboniy sulola"),
    ], dates=[
        ("1505-yil", "Shayboniyxon Xorazmni egalladi"),
        ("1510-yil", "Shoh Ismoil Xorazmni egalladi"),
        ("1512-yil", "Xiva xonligi tashkil topdi"),
        ("1537–1538-yillar", "Ubaydullaxon yurishi"),
    ], people=[
        ("Elbarsxon", "Xiva xonligi asoschisi"),
        ("Umar qori", "Vazir qozisi"),
        ("Sayid Hisomiddin", "ozodlik kurashi rahbarlaridan"),
    ]),
]

CHAPTERS = [(CHAPTER, TOPICS[:3]), (CHAPTER3, TOPICS[3:])]
