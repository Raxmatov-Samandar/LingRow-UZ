"""7-sinf «O'zbekiston tarixi» (2017) — III bob, 12–16-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ismoil Somoniy akasi Nasrni 888-yilda yenggan, lekin yagona hukmdor bo'lishi Nasr vafotidan keyin — 892-yil.
- 1141-yildagi jang (Qatvon) Qoraxoniylar davlatini tugatmagan: u qoraxitoylarga qaram bo'lgan, 1212-yilda barham topgan.
- Sobuqtegin 996-yilda Buxoroni emas, Amudaryoning janubini olgan; kelishuv mazmuni shunday berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Movarounnahrda mustaqil davlatlarning tashkil topishi"

TEXT = {
    12: [
        "## Xalifalik zaiflashadi",
        "VIII asr oxirida xalifalik katta hududni ushlab tura olmay qoldi. Qo'zg'olonlar va taxt uchun urushlar uni kuchsizlantirdi. Chegara yerlarda yangi davlatlar paydo bo'ldi.",
        "## Qarluqlar",
        "Qarluqlar Oltoy tomondan kelgan turkiy xalq edi. VIII asr o'rtasida ular Yettisuvda davlat tuzdi. Poytaxti Suyob, hukmdori yabg'u deb atalgan. Ular chorvachilik va dehqonchilik qilgan, jun mahsulotlari sotgan. Keyin ko'p qarluqlar Shosh va Farg'onaga ko'chib, o'troq aholi bilan aralashdi. Ular o'zbek xalqining shakllanishida qatnashgan.",
        "## O'g'uzlar",
        "O'g'uzlar Sirdaryo quyi oqimi va Orol bo'yida yashagan. IX asr oxirida ularning davlati tuzildi, poytaxti Yangikent edi. Keyin qipchoqlar hujumi ularni bo'lib yubordi. Bir qismi g'arbga ketdi. Boshqa qismidan esa Saljuqiylar sulolasi chiqdi.",
        "## Tohiriylar",
        "809–813-yillarda xalifaning ikki o'g'li Amin va Ma'mun taxt talashdi. Hirotlik Tohir ibn Husayn Ma'munga yordam berib, Bag'dodni oldi. Buning uchun 821-yilda u Xurosonga noib bo'ldi. 822-yilda Tohir xutbadan xalifa nomini chiqartirdi. Bu mustaqillik belgisi edi. Uning avlodlari Nishopurni poytaxt qildi. Movarounnahrni esa Somonxudotning nabiralari boshqargan.",
        "## Safforiylar",
        "Og'ir soliqlardan norozi xalq qo'zg'oldi. Unga hunarmand aka-uka Ya'qub va Amr ibn Layslar boshchilik qildi. 873-yilda ular Nishopurni egalladi. Tohiriylar hukmronligi tugadi, Xurosonda safforiylar hokimiyatga keldi.",
    ],
    13: [
        "## Somoniylarning kuchayishi",
        "Somoniylar avval tohiriylarga bo'ysunib, Samarqand, Farg'ona va Shoshni boshqargan. Nasr ibn Ahmad Samarqandni markaz qilib, Movarounnahr viloyatlarini birlashtira boshladi. Ukasi Ismoil Buxoroni boshqargan. Ikkalasi orasida urush chiqdi. 888-yilda Ismoil yengdi, lekin akasini hurmat bilan taxtida qoldirdi. Nasr vafotidan keyin u yagona hukmdor bo'ldi.",
        "## Ismoil Somoniy",
        "U aqlli va kuchli davlat arbobi edi. 893-yilda Tarozni olib, dasht hujumlarini to'xtatdi. Xalifa uning kuchayishini istamadi va safforiy Amr ibn Laysni unga qarshi qo'ydi. 900-yilgi urushda Ismoil yengdi. Xuroson ham uning qo'liga o'tdi. Poytaxt Buxoro bo'ldi.",
        "## Boshqaruv",
        "Davlat ikki qismdan boshqarilgan. Dargoh — amir saroyi. Devonlar — o'nta idora. Ularning eng muhimi vazir devoni edi. Xizmatchilar savodli odamlardan tanlangan, ular arab va fors tillarini bilishi kerak edi. Devonlar binosi Registon maydonida qurilgan.",
        "## Din va ta'lim",
        "Buxoro islom olamining katta ilm markaziga aylandi. X asrda bu yerda Farjak madrasasi ishlagan. Bosh din olimi ustod, keyinroq shayx ul-islom deyilgan. Masjid va madrasalarga maxsus mulklar berilgan.",
        "## Qo'shin",
        "Ismoil doimiy qo'shin tuzdi. Unda asosan turk askarlari xizmat qilgan. Yaxshi xizmat qilganlar hojib darajasiga ko'tarilgan. Bosh qo'mondon hojibi buzruk deyilgan. Keyin bu sarkardalar juda kuchayib ketdi.",
    ],
    14: [
        "## Dehqonchilik va hunarmandchilik",
        "Somoniylar davrida vohalarda don, paxta, uzum va sabzavot ko'p yetishtirilgan. Xiroj xazinaning asosiy daromadi edi. Samarqand sifatli qog'ozi bilan, Shosh charm mollari bilan mashhur bo'lgan. Eloqda kumush qazib olingan. Buxoroning Zandana qishlog'ida to'qilgan \"zandanicha\" matosi ko'p yurtlarga sotilgan.",
        "## Savdo",
        "Karvon yo'llarida quduq va karvonsaroylar qurildi. Savdogarlar katta pulni olib yurmagan. Ular pulni sarrofga topshirib, chek olgan. Boshqa shaharda shu chekni pulga almashtirgan. Sibir va Volga bo'yidan mo'yna, Xitoydan choy va ipak kelgan. Bizdan mato, qurol va quruq meva ketgan.",
        "## Pul",
        "Ichki bozorda mis fals, tashqi savdoda kumush dirham ishlatilgan. Dirham Samarqand, Buxoro, Shosh va Marvda zarb qilingan.",
        "## Yer turlari",
        "Yer besh turga bo'lingan. Davlat yeri mulki sultoniy deyilgan. Shaxsiy yerlar mulk, masjid va madrasa yerlari vaqf deb atalgan. Din ulug'larining yerlari mulki xos bo'lib, undan kamroq soliq olingan. Qishloq jamoalarining ham yeri bo'lgan. Yirik amaldorlarga iqto berilgan. Iqtodor yerdan soliq yig'ish huquqini olgan, yer esa davlatniki bo'lib qolgan. Ijarachi dehqonlar barzikor deyilgan.",
        "## Inqiroz",
        "X asr o'rtasidan davlat zaiflashdi. Hokimlar itoat qilmay qo'ydi. Askarlarga maosh yetmadi. 942-yilda aholidan bir yilda ikki marta soliq olindi. 961-yilda qo'zg'olonchilar amir saroyini yoqdi. Sarkardalarning ta'siri amirnikidan oshib ketdi.",
    ],
    15: [
        "## Davlatning tuzilishi",
        "Somoniylar qo'shinida turk sarkardalari katta kuchga ega edi. Ulardan biri Alptegin 962-yilda G'aznani boshqara boshladi. U amalda mustaqil bo'ldi. Keyin Sobuqtegin (977–997) davlatni kuchaytirdi. Poytaxt G'azna shahri, hozirgi Afg'onistonda edi.",
        "## Mahmud G'aznaviy",
        "Uning o'g'li Mahmud 997–1030-yillarda hukmronlik qildi. U Xurosonni oldi, Hindistonga ko'p marta yurish qildi va katta boylik yig'di. 1017-yilda Xorazmni bosib oldi. Beruniy kabi olimlarni G'aznaga olib ketdi. G'aznaviylar davlati Sharqning eng kuchli davlatlaridan biriga aylandi.",
        "## Zaiflashish",
        "Mahmuddan keyin Mas'ud G'aznaviy taxtga chiqdi. 1040-yilda Dandanakon jangida uni Saljuqiylar yengdi. Xuroson qo'ldan ketdi. Davlat keyin yana uzoq yashadi va 1186-yilda butunlay tugadi.",
        "## Boshqaruv",
        "Davlatda vazir, harbiy, elchilik, moliya va pochta devonlari ishlagan. Viloyat hokimi voliy, shahar boshlig'i rais deyilgan. Qal'a va shahar tartibiga kutvol javob bergan. Davlatning asosiy tayanchi doimiy qo'shin bo'lgan.",
        "## Ilm va adabiyot",
        "G'azna saroyiga yuzlab olim va shoirlar to'plangan. Beruniy \"Qonuni Ma'sudiy\" asarini Mas'udga bag'ishlagan. Bayhaqiy shu davr tarixini yozgan. Firdavsiy \"Shohnoma\" dostonini Mahmudga taqdim etgan. Dostonda qadimgi Eron va Turon podshohlari va qahramonlari haqida hikoya qilinadi. G'azna, Balx va Nishopurda masjid, madrasa va kutubxonalar qurilgan. Mahmudning o'zi ham bir necha tilni bilgan.",
    ],
    16: [
        "## Davlatning paydo bo'lishi",
        "X asr o'rtasida Yettisuv va Sharqiy Turkistonda qarluq, chigil, yag'mo va boshqa turkiy qabilalar birlashdi. Hukmdorlari qoraxon, ya'ni \"buyuk xon\" deb atalgan. Shuning uchun davlat Qoraxoniylar nomini olgan. Abdulkarim Sotuq Bug'roxon islomni qabul qilgan.",
        "## Buxoroning olinishi",
        "992-yilda qoraxoniylar Buxoroga kirdi, lekin tez orada qaytdi. Somoniylar Sobuqteginni yordamga chaqirdi. 996-yildagi kelishuvda Amudaryoning janubi g'aznaviylarga, Sirdaryo bo'ylari qoraxoniylarga o'tdi. 999-yilda Nasr Eloqxon Buxoroni oldi. Somoniylar davlati tugadi.",
        "## Ikki davlat",
        "Xuroson uchun g'aznaviylar bilan urushlar natija bermadi. XI asr 40-yillarida davlat ikkiga bo'lindi. Sharqiy qismning markazi Bolasog'un edi. G'arbiy qism Samarqanddan boshqarilgan, uni Ibrohim Tamg'achxon kuchaytirgan.",
        "## Boshqaruv va yer",
        "Viloyatlarni eloqxonlar boshqargan. Katta yerlar amaldorlarga iqto qilib berildi. Eski dehqonlar yeridan ayrildi. Shundan keyin \"dehqon\" so'zi oddiy yer ishlovchini bildira boshladi. Vaqf yerlari ham ko'paydi.",
        "## Shaharlar va tugashi",
        "XI–XII asrlarda Minorai Kalon, Vobkent va Jarqo'rg'on minoralari, Raboti Malik qurildi. Hunarmandchilik va savdo o'sdi. Ammo sharqdan qoraxitoylar bostirib keldi. 1141-yilda ular Samarqand yaqinidagi Qatvon jangida yengdi. Qoraxoniylar ularga qaram bo'ldi va 1212-yilda davlati tugadi.",
    ],
}

TOPICS = [
    topic(12, "Qarluqlar, o'g'uzlar, tohiriylar", TEXT[12], [
        tf("Qarluqlar poytaxti Suyob shahri edi.", "T", "U Yettisuvda joylashgan."),
        tf("Tohir xutbaga xalifa nomini qo'shtirgan.", "F", "U xalifa nomini chiqartirib tashlagan."),
        tf("Saljuqiylar o'g'uzlardan chiqqan.", "T", "Keyin ular katta davlat tuzgan."),
        tf("Safforiylar mashhur shoirlar sulolasi edi.", "F", "Asoschisi miskar hunarmand bo'lgan."),
        mcq("O'g'uzlar poytaxti qaysi?", ["Yangikent", "Suyob", "Nishopur", "G'azna"], "Sirdaryoning quyi oqimida."),
        mcq("Tohir kimga taxtni olishda yordam berdi?", ["Ma'munga", "Aminga", "Marvon II ga", "Ismoilga"], "813-yilda Bag'dod olindi."),
        mcq("Tohiriylarni kim tugatdi?", ["Safforiylar", "Qarluqlar", "Xitoyliklar", "G'aznaviylar"], "873-yilda."),
        mcq("Xutbadan xalifa nomini chiqarish nimani bildirgan?", ["Mustaqillikni", "Urush tugashini", "Yangi soliqni", "Bayramni"], "Xutbada hukmdor nomi aytilgan."),
    ], terms=[
        ("Xutba", "juma namozidagi nutq, unda hukmdor nomi aytiladi"),
        ("Qarluqlar", "Yettisuvda davlat tuzgan turkiy xalq"),
        ("O'g'uzlar", "Sirdaryo va Orol bo'yidagi turkiy xalq"),
    ], dates=[
        ("821-yil", "Tohir Xuroson noibi bo'ldi"),
        ("873-yil", "Tohiriylar hukmronligi tugadi"),
    ], people=[
        ("Tohir ibn Husayn", "Tohiriylar asoschisi"),
        ("Ya'qub ibn Lays", "Safforiylar asoschisi"),
    ]),

    topic(13, "Somoniylar", TEXT[13], [
        tf("Somoniylar poytaxti Buxoro bo'lgan.", "T", "Ismoil davrida."),
        tf("900-yilgi urushda Amr ibn Lays yengdi.", "F", "Ismoil Somoniy yengdi."),
        tf("Dargoh — amir saroyi.", "T", "Devonlar esa davlat idoralari."),
        tf("Farjak madrasasi Samarqandda bo'lgan.", "F", "U Buxoroda edi."),
        mcq("Somoniylarda nechta devon bor edi?", ["10", "3", "25", "50"], "Eng muhimi vazir devoni."),
        mcq("Ismoil 893-yilda qaysi shaharni oldi?", ["Taroz", "Marv", "Balx", "Damashq"], "Dasht hujumlari to'xtadi."),
        mcq("Hojib kim?", ["Harbiy unvonli amaldor", "Savdogar", "Shoir", "Dehqon"], "Qo'shinda katta mavqega ega edi."),
        mcq("Xalifa nega safforiylarni Ismoilga qarshi qo'ydi?", ["Uning mustaqil bo'lib kuchayishini istamadi", "Uning dinini yoqtirmadi", "Buxoroni sotib olmoqchi edi", "Xitoy so'radi"], "Ikkalasini ham zaiflashtirmoqchi edi."),
    ], terms=[
        ("Dargoh", "hukmdor saroyi"),
        ("Madrasa", "musulmon o'quv yurti"),
        ("Xonaqoh", "musofir va darveshlar turadigan bino"),
    ], dates=[
        ("888-yil", "Ismoil akasi Nasrni yengdi"),
        ("893-yil", "Taroz yurishi"),
        ("900-yil", "safforiylar yengildi"),
    ], people=[
        ("Ismoil Somoniy", "Somoniylar davlatini kuchaytirgan amir"),
        ("Nasr ibn Ahmad", "Ismoilning akasi"),
    ]),

    topic(14, "Somoniylar davrida ijtimoiy-iqtisodiy hayot", TEXT[14], [
        tf("Savdogarlar chekdan foydalangan.", "T", "Sarrof chekni pulga almashtirgan."),
        tf("Dirham oltindan yasalgan.", "F", "U kumush tanga."),
        tf("Vaqf — masjid va madrasaga berilgan mulk.", "T", "Undan kelgan daromad shu muassasalarga ketgan."),
        tf("942-yilda soliq bekor qilindi.", "F", "Aksincha, ikki marta olindi."),
        mcq("\"Zandanicha\" nima?", ["Mato", "Tanga", "Qog'oz", "Soliq"], "Buxoroning Zandana qishlog'ida to'qilgan."),
        mcq("Samarqand nimasi bilan mashhur edi?", ["Qog'ozi bilan", "Mo'ynasi bilan", "Kumush koni bilan", "Dengiz kemasi bilan"], "Sifatli qog'oz ishlab chiqarilgan."),
        mcq("Iqtodor nima huquqqa ega edi?", ["Yerdan soliq yig'ish", "Tanga bekor qilish", "Amirni almashtirish", "Yerni sotish"], "Yer davlatniki bo'lib qolgan."),
        mcq("Davlat yerlari qanday atalgan?", ["Mulki sultoniy", "Vaqf", "Mulki xos", "Jamoa yeri"], "Yer besh turga bo'lingan."),
    ], terms=[
        ("Sarrof", "pul almashtiruvchi"),
        ("Vaqf", "diniy va o'quv muassasasiga berilgan mulk"),
        ("Barzikor", "yerni ijaraga olgan dehqon"),
        ("Fals", "mis chaqa"),
    ], dates=[
        ("942-yil", "soliq ikki marta olindi"),
        ("961-yil", "amir saroyi yoqildi"),
    ]),

    topic(15, "G'aznaviylar", TEXT[15], [
        tf("G'aznaviylar davlatiga Alptegin asos solgan.", "T", "G'azna shahrida."),
        tf("Mahmud G'aznaviy Xorazmni hech qachon olmagan.", "F", "U 1017-yilda olgan."),
        tf("\"Qonuni Ma'sudiy\"ni Beruniy yozgan.", "T", "Mas'ud G'aznaviyga bag'ishlangan."),
        tf("G'azna hozirgi Misrda joylashgan.", "F", "U Afg'onistonda."),
        mcq("\"Shohnoma\" muallifi kim?", ["Firdavsiy", "Bayhaqiy", "Beruniy", "Narshaxiy"], "U dostonni Mahmudga taqdim etgan."),
        mcq("1040-yilda g'aznaviylarni kim yengdi?", ["Saljuqiylar", "Arablar", "Xitoyliklar", "Safforiylar"], "Dandanakon jangida."),
        mcq("Viloyat hokimi qanday atalgan?", ["Voliy", "Kutvol", "Rais", "Ixshid"], "Rais shahar boshlig'i edi."),
        mcq("Mahmud qaysi o'lkaga ko'p yurish qildi?", ["Hindistonga", "Xitoyga", "Rusga", "Arabistonga"], "Katta boylik olib kelgan."),
    ], terms=[
        ("Voliy", "viloyat hokimi"),
        ("Kutvol", "shahar va qal'a boshlig'i"),
    ], dates=[
        ("962-yil", "Alptegin G'aznani boshqara boshladi"),
        ("1017-yil", "Xorazm bosib olindi"),
        ("1040-yil", "Dandanakon jangi"),
        ("1186-yil", "davlat tugadi"),
    ], people=[
        ("Alptegin", "G'aznaviylar davlati asoschisi"),
        ("Mahmud G'aznaviy", "eng kuchli g'aznaviy sulton"),
        ("Firdavsiy", "\"Shohnoma\" muallifi"),
    ]),

    topic(16, "Qoraxoniylar", TEXT[16], [
        tf("999-yilda qoraxoniylar Buxoroni egalladi.", "T", "Somoniylar davlati tugadi."),
        tf("Qoraxon \"qora kiyimli xon\" degani.", "F", "U \"buyuk xon\" degani."),
        tf("Minorai Kalon XII asrda qurilgan.", "T", "U Buxoroda."),
        tf("Qoraxoniylar davlati hech qachon bo'linmagan.", "F", "XI asrda ikkiga bo'lingan."),
        mcq("Sharqiy Qoraxoniylar markazi qaysi?", ["Bolasog'un", "Samarqand", "G'azna", "Kat"], "G'arbiy qismniki Samarqand."),
        mcq("Qatvon jangida kim yengdi?", ["Qoraxitoylar", "Qoraxoniylar", "Somoniylar", "Arablar"], "1141-yilda."),
        mcq("\"Dehqon\" so'zi bu davrda qanday ma'no oldi?", ["Oddiy yer ishlovchi", "Qishloq hokimi", "Harbiy boshliq", "Savdogar"], "Eski yer egalari mulkidan ayrilgan."),
        mcq("Viloyatlarni kim boshqargan?", ["Eloqxonlar", "Konsullar", "Tudunlar", "Satraplar"], "Ular qoraxon xonadonidan bo'lgan."),
    ], terms=[
        ("Qoraxon", "\"buyuk xon\", hukmdor unvoni"),
        ("Eloqxon", "viloyatni boshqargan xon"),
        ("Qoraxitoylar", "sharqdan kelgan ko'chmanchi xalq"),
    ], dates=[
        ("992-yil", "Buxoroga birinchi yurish"),
        ("999-yil", "Buxoro egallandi"),
        ("1141-yil", "Qatvon jangi"),
    ], people=[
        ("Abdulkarim Sotuq Bug'roxon", "islomni qabul qilgan qoraxon"),
        ("Nasr Eloqxon", "Buxoroni egallagan hukmdor"),
        ("Ibrohim Tamg'achxon", "G'arbiy davlat hukmdori"),
    ]),
]
