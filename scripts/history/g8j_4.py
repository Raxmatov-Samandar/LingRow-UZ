"""8-sinf «Jahon tarixi» (2024) — 11–13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Erto'g'rul qabilasi Eskishahar emas, Sog'ut atrofiga joylashgan. 1291-yilgi "Melangiya" yurishi va
  "150 ming otliq" raqami tasdiqlanmagan — tushirildi. Bursa 1326-yilda O'rxon tomonidan olingan.
- Edirnaning olinish sanasi manbalarda turlicha (1361–1369) — "1360-yillarda" deb berildi.
- Sarbadorlarning "xiroj 1/3 foizi", G'ozonxon tangalari og'irligi, O'zbekxonning "300 ming" qo'shini va
  "70 tuman" raqamlari tushirildi.
- Jo'ji ulusi sharqda Irtishdan g'arbda Volgagacha cho'zilgan (darslikda yo'nalishlar teskari).
  Botuxon Polsha, Serbiya, Bolgariyani "bo'ysundirmagan", u yerlarga yurish qilgan.
- Berkaxon 1257–1266, Mangu Temur 1266–1280, O'zbekxon 1313–1341 yillarda hukm surgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Osiyo, Afrika va Amerika xalqlari"

TEXT = {
    11: [
        "## Beylikdan davlatga",
        "Saljuqiylar davlati parchalangach, Anatoliyada mayda beyliklar paydo bo'ldi. O'g'uzlardan bo'lgan Erto'g'rul qabilasi saljuqiy sulton ruxsati bilan Vizantiya chegarasidagi Sog'ut atrofiga joylashdi. Uning o'g'li Usmon I (1299–1326) Vizantiya yerlariga yurishlar qilib, beylikni mustaqil davlatga aylantirdi — davlat uning nomi bilan Usmoniylar deb ataldi. Vizantiyadagi taxt kurashi turklarga qo'l keldi: 1326-yilda Bursa olinib poytaxt bo'ldi, O'rxon davrida Nikeya va Nikomediya egallandi. O'rxon davrida ilk vazir tayinlandi, 1327-yilda birinchi kumush tanga zarb etildi, ulamolar qozi va boshqaruvchi sifatida jalb qilindi.",
        "## Qo'shin va yanicharlar",
        "O'rxon piyoda (yayov) va otliq (musallam) doimiy qo'shin tuzdi. Otliq jangchilar xizmati uchun daromad keltiradigan yer — timar olardi. Murod I (1362–1389) davrida zarbdor qo'shin — yanicharlar (\"yangi qo'shin\") tuzildi. Ular bolqonlik xristian oilalardan olingan bolalardan tarbiyalanib, islomni qabul qilgan, turk tili, harbiy ish, ba'zan xattotlik va huquqni o'rgangan, kazarmada yashab, xazinadan maosh olgan. Sultonga sodiq yanicharlar ko'p janglarda g'alabani hal qilgan. Usmoniylarda kuchli flot ham bor edi.",
        "## Bolqon istilosi va Anqara jangi",
        "Siyosiy tarqoqlik Bolqon davlatlariga birlashishga imkon bermadi. XIV asr o'rtalarida turklar Yevropaga o'tib, egallangan yerlardan Rumeliya viloyatini tuzdi. 1360-yillarda Adrianopol olinib, Edirna nomi bilan poytaxtga aylandi. 1389-yilgi Kosovo jangidan keyin turklar Bolqonda hukmron bo'ldi. Boyazid I (1389–1402) Bolgariyani bo'ysundirdi, Anatoliya beyliklarini qo'shib, Konstantinopolni qamal qildi. Ammo u Amir Temurga qarshi kuchlarni qo'llab-quvvatlagani sababli to'qnashuv muqarrar bo'ldi: 1402-yil iyulida Anqara jangida Boyazid yengilib, asirga tushdi. Temur Usmoniylar yerlarini Boyazidning o'g'illariga bo'lib berdi.",
        "## Konstantinopolning qulashi",
        "Mehmed I (1413–1421) davlat qudratini tikladi, Murod II Konstantinopolni bir necha bor qamal qildi. Shaharni egallash Mehmed II (1451–1481) ga nasib etdi: u og'ir to'plar va katta flot tayyorladi. Ikki oylik qamaldan so'ng 1453-yil 29-mayda shahar olindi, so'nggi imperator Konstantin XI halok bo'ldi va Vizantiya imperiyasi qulab tushdi. Shahar Istanbul deb atalib, poytaxtga aylandi, Avliyo Sofiya ibodatxonasi Ayasofya masjidiga aylantirildi.",
        "## Boshqaruv va yer egaligi",
        "Murod I dan boshlab hukmdorlar sulton deb atalgan; sulton hukumat boshlig'i, bosh qo'mondon va oliy qozi edi. 1517-yilda Salim I Misrni egallagach, xalifalik Usmoniylarga o'tdi va sultonlar musulmon olamining xalifasi hisoblana boshladi. Yerlar davlat yerlari, harbiylarga berilgan mulklar va vaqf yerlariga bo'lingan; vaqf ekin yerlarining uchdan biriga yetgan. Dehqonlar harbiy yer egalariga qaram bo'lib, hosilning bir qismini va yer, chorva, tegirmon soliqlarini to'lagan. XV asr oxiri – XVI asr boshida Usmoniylar Bolqon, Arabiston va Shimoliy Afrikani egallab, uch qit'ani birlashtirgan imperiyaga aylandi.",
    ],
    12: [
        "## Mo'g'ullar istilosi",
        "Arab xalifaligidan keyin Eronda Tohiriylar, Safforiylar, XI asrdan Saljuqiylar hukm surdi; 1194-yilda Eronni Xorazmshohlar egalladi. Movarounnahrdan keyin Chingizxonning o'g'li Tulu boshchiligidagi mo'g'ullar Marv, Niso, Nishopur, Tusni bosib oldi, ammo Jaloliddin Manguberdi qattiq qarshilik ko'rsatdi; u vafot etgach Tabriz va Isfahon ham olindi. 1256-yilda ulug' xon Munke topshirig'i bilan Huloku Eronni to'liq egallab, Hulokuiylar davlatiga asos soldi. Hukmdorlar elxon (ulus xoni) deb atalgani uchun u Elxoniylar davlati deb ham ataladi; unga Eron, Afg'oniston, Turkmaniston va Kavkazortining katta qismi, Iroq kirgan. Istilo shaharlar va sug'orish inshootlarini vayron qildi, ekinzorlar yaylovga aylandi.",
        "## G'ozonxon islohotlari",
        "Xo'jalik inqirozi va norozilik elxonlarni islohotga undadi. G'ozonxon (1295–1304) va uning vaziri, qomusiy olim Rashiduddin ma'muriyat va soliq tizimini tartibga soldi. G'ozonxon islomni qabul qilib, uni davlat dini deb e'lon qildi va musulmon a'yonlarining madadini oldi. U pul islohoti o'tkazdi; bu pul tizimi qulayligi tufayli keyin Chig'atoy ulusida ham qo'llandi. Ammo yirik yer egalarining mustaqillikka intilishi davlatni zaiflashtirdi va 1335-yilda Abu Said vafotidan keyin u parchalanib ketdi.",
        "## Sarbadorlar",
        "Og'ir soliqlar tufayli qarzdorlar qul qilib sotilar, dehqonlar yerini tashlab ketardi. 1337-yilda Sabzavor yaqinidagi Boshtin qishlog'ida mo'g'ullar va yirik mulkdorlar zulmiga qarshi qo'zg'olon boshlandi. Isyonchilar o'zlarini \"sarbadorlar\" — boshini dorga tikkanlar deb atadi va Sabzavor atrofida davlat tuzdi. Ular soliqlarni kamaytirdi, Vojihiddin Mas'ud dehqonlardan maosh oladigan qo'shin tuzdi. Ammo sarbadorlar zodagonlar tarafdorlari va tenglik tarafdorlariga bo'linib ketdi, rahbarlar o'rtasida taxt talashuvi boshlandi. 1381-yilda Amir Temur Sabzavorni egallab, bu davlatga barham berdi.",
        "## Jaloyiriylar, Muzaffariylar, qo'yunlilar",
        "Elxoniylar o'rnida bir nechta davlat paydo bo'ldi. Shayx Hasan Buzurg 1340-yilda poytaxti Bag'dod bo'lgan Jaloyiriylar davlatini tuzdi; u Sulton Uvays I davrida yuksaldi, Amir Temur Bag'dod va Tabrizni olgach unga tobe bo'ldi va 1430-yillarda Qora qo'yunlilar tomonidan tugatildi. Yazddagi mo'g'ul noibi Muboriziddin Muhammad poytaxti Sheroz bo'lgan Muzaffariylar davlatini tuzib, Kirmon, Fors va Isfahonni egalladi; 1393-yilda Amir Temur uni tugatdi. Turkman qabilalari ittifoqi — Qora qo'yunlilar Qora Yusuf boshchiligida Temur vafotidan keyin temuriylarni yengib, 1410-yilda Tabriz va Bag'dodni oldi; Shohrux ularni bir necha bor yengib, tobe qildi. 1468-yilga kelib Oq qo'yunlilar hukmdori Uzun Hasan Qora qo'yunlilarni tugatib, poytaxti Tabriz bo'lgan davlat tuzdi; 1469-yilda temuriy Abu Said unga qarshi yurishda halok bo'ldi. Oq qo'yunlilar Usmoniylardan yengilib, ikkiga bo'lindi va XVI asr boshida Ardabildan chiqqan Safaviylar Eronni yagona davlatga birlashtirdi.",
    ],
    13: [
        "## Jo'ji ulusidan Oltin O'rdaga",
        "Chingizxon davlatni o'g'illariga bo'lganda to'ng'ich o'g'li Jo'jiga eng katta ulus tegdi: u sharqda Irtishdan g'arbda Volgagacha cho'zilib, Dashti Qipchoq, Shimoliy Xorazm, Amudaryo va Sirdaryo quyi oqimini o'z ichiga olgan. Jo'jining o'g'li Botuxon 1237–1242-yillarda Rus yerlarini istilo qilib, Polsha, Vengriya va Bolqonga yurishlar qildi. XIII asr 40-yillari boshida u Volga bulg'orlari yerlari, Dashti Qipchoq, Qrim va G'arbiy Sibirni o'z ichiga olgan Oltin O'rdaga asos soldi. Sharq manbalarida u Jo'ji ulusi deb atalgan; \"O'rda\" — qarorgoh, chodir degani, \"oltin\" nomi esa xonlarning hashamatli oltin chodirlaridan kelib chiqqan.",
        "## Boshqaruv va xo'jalik",
        "Xon faqat Jo'ji avlodidan bo'lishi mumkin edi va uni zodagonlar qurultoyi saylab, oq kigizda ko'tarib taxtga o'tqazgan. Qurultoy urush va tinchlik, ulus chegaralari masalalarini ham hal qilgan. Ijro hokimiyati va qo'shinni beklarbegi, devon va soliqlarni vazir boshqargan; viloyatlarga dorug'alar yuborilgan. Xizmat evaziga suyurg'ol yerlar berilgan. Aholining asosini qipchoqlar, bulg'orlar kabi turkiy xalqlar tashkil etib, mo'g'ullar ular orasida singib ketgan. Volga bo'yidagi Saroy Botu va Saroy Berka yirik shaharlar edi. Buyuk ipak yo'lining shimoliy tarmog'i Oltin O'rda orqali o'tgani uchun savdo bojlari xazinaning asosiy daromadi bo'lgan; bo'ysundirilgan xalqlardan olinadigan o'lpon ham muhim edi.",
        "## Mustaqillik va tashqi siyosat",
        "Botuxon dastlab ulug' xonga bo'ysungan, ammo Munkening ulug' xon bo'lishiga yordam berib, imperiyadagi eng nufuzli chingiziyga aylandi. Berkaxon (1257–1266) davrida Qoraqurum bilan munosabat sovidi, Mangu Temur esa 1269-yildan o'z nomidan tanga zarb qilib, amalda to'la mustaqil bo'ldi. Oltin O'rda Kavkazorti uchun Hulokuiylar bilan raqobatlashib, ularga qarshi Misr sultonlari bilan ittifoq tuzdi. Rus knyazliklari Oltin O'rda tarkibiga kirmagan, ammo vassal sifatida o'lpon to'lab, xondan yorliq olgan. 1480-yilda Ivan III ni bo'ysundirish urinishi muvaffaqiyatsiz tugab, rus yerlarida mo'g'ul hukmronligi barham topdi.",
        "## Yuksalish va inqiroz",
        "Oltin O'rda O'zbekxon (1313–1341) va Jonibekxon (1342–1357) davrida eng qudratli bo'ldi. O'zbekxon ma'muriy islohot o'tkazib, ayirmachilikni bostirdi va islomni davlat dini deb e'lon qildi, boshqa dinlarga ham erkinlik berdi. Jonibekdan keyin taxt uchun kurash boshlanib, qisqa vaqtda yigirmaga yaqin xon almashdi. Amir Temur yordamida taxtga chiqqan To'xtamishxon (1380–1395) davlat birligini tikladi, ammo keyin Temurga qarshi chiqdi va 1395-yilda tor-mor etildi. XV asrda Oltin O'rda Qozon, Qrim, Astraxan, Sibir, Qozoq xonliklari va No'g'ay O'rdasiga bo'linib ketdi; 1502-yilda Qrim xoni Mengli Garay uning qoldig'i — Katta O'rdani tugatdi.",
    ],
}

TOPICS = [
    topic(11, "Uch qit'ani birlashtirgan sultonlik (Usmoniy turklar davlati)", TEXT[11], [
        tf("Konstantinopol 1453-yil 29-mayda egallangan.", "T", "Mehmed II davrida."),
        tf("Yanicharlar qo'shini Murod I davrida tuzilgan.", "T", "\"Yangi qo'shin\" degani."),
        tf("Anqara jangida Boyazid Amir Temurni yengan.", "F", "Boyazid yengilib, asirga tushgan."),
        tf("Usmoniylarning birinchi poytaxti Istanbul bo'lgan.", "F", "Avval Bursa, keyin Edirna poytaxt bo'lgan."),
        mcq("Usmoniylar davlatining asoschisi kim?", ["Usmon I", "Erto'g'rul", "O'rxon", "Murod I"], "1299–1326-yillarda hukm surgan."),
        mcq("Konstantinopolni egallagan sulton kim?", ["Mehmed II", "Boyazid I", "Salim I", "Murod II"], "1451–1481-yillarda hukm surgan."),
        mcq("Anqara jangi qaysi yili bo'lgan?", ["1402", "1389", "1453", "1395"], "1402-yil iyulida."),
        mcq("Usmoniylar Bolqonda tuzgan viloyat qanday atalgan?", ["Rumeliya", "Anatoliya", "Bosniya", "Frakiya"], "Rum eli."),
    ], terms=[
        ("Yanichar", "sultonning muntazam piyoda qo'shini"),
        ("Rumeliya", "Bolqondagi Usmoniy yerlari"),
        ("Bey", "turk qabila va beylik boshlig'i"),
        ("Vaqf", "diniy muassasaga berilgan mulk"),
    ], dates=[
        ("1299-yil", "Usmoniylar davlati"),
        ("1389-yil", "Kosovo jangi"),
        ("1402-yil", "Anqara jangi"),
        ("1453-yil", "Konstantinopol olindi"),
    ], people=[
        ("Usmon I", "Usmoniylar asoschisi"),
        ("Boyazid I", "Usmoniy sultoni"),
        ("Mehmed II", "Usmoniy sultoni"),
    ]),

    topic(12, "O'rta asrlarda Eron", TEXT[12], [
        tf("Hulokuiylar davlati hukmdorlari elxon deb atalgan.", "T", "Shuning uchun Elxoniylar davlati ham deyiladi."),
        tf("Sarbadorlar qo'zg'oloni 1337-yilda boshlangan.", "T", "Sabzavor yaqinida."),
        tf("G'ozonxon buddizmni davlat dini deb e'lon qilgan.", "F", "U islomni davlat dini qilgan."),
        tf("Sarbadorlar davlatini Usmoniylar tugatgan.", "F", "Uni 1381-yilda Amir Temur tugatgan."),
        mcq("Hulokuiylar davlatiga kim asos solgan?", ["Huloku", "Tulu", "G'ozonxon", "Munke"], "1256-yilda."),
        mcq("G'ozonxonning vaziri, qomusiy olim kim?", ["Rashiduddin", "Nasiriddin Tusiy", "Juvayniy", "Hofiz"], "U islohotlarda qatnashgan."),
        mcq("Jaloyiriylar davlatining poytaxti qaysi shahar?", ["Bag'dod", "Sheroz", "Tabriz", "Isfahon"], "Shayx Hasan Buzurg tuzgan."),
        mcq("Oq qo'yunlilar davlatining asoschisi kim?", ["Uzun Hasan", "Qora Yusuf", "Muboriziddin", "Abu Said"], "1453–1478-yillarda hukm surgan."),
    ], terms=[
        ("Elxon", "ulus xoni"),
        ("Sarbadorlar", "\"boshini dorga tikkanlar\""),
        ("Xiroj", "yer solig'i"),
    ], dates=[
        ("1256-yil", "Hulokuiylar davlati"),
        ("1337-yil", "Sarbadorlar qo'zg'oloni"),
        ("1381-yil", "Temur Sabzavorni oldi"),
        ("1469-yil", "Abu Said halok bo'ldi"),
    ], people=[
        ("Huloku", "elxon"),
        ("G'ozonxon", "elxon, islohotchi"),
        ("Uzun Hasan", "Oq qo'yunlilar hukmdori"),
    ]),

    topic(13, "Oltin O'rda xonligi", TEXT[13], [
        tf("Oltin O'rda Jo'ji ulusi hududida tashkil topgan.", "T", "Jo'ji — Chingizxonning to'ng'ich o'g'li."),
        tf("O'zbekxon islomni davlat dini deb e'lon qilgan.", "T", "Boshqa dinlarga ham ruxsat berilgan."),
        tf("Rus knyazliklari Oltin O'rda tarkibiga to'g'ridan-to'g'ri kiritilgan.", "F", "Ular vassal bo'lib, o'lpon to'lagan."),
        tf("To'xtamishxon Amir Temur bilan umrbod ittifoqchi bo'lib qolgan.", "F", "U Temurga qarshi chiqib, 1395-yilda yengilgan."),
        mcq("Oltin O'rdaga kim asos solgan?", ["Botuxon", "Berkaxon", "O'zbekxon", "Jo'ji"], "XIII asr 40-yillarida."),
        mcq("Oltin O'rdada ijro hokimiyati boshlig'i kim edi?", ["Beklarbegi", "Vazir", "Dorug'a", "Ulusbegi"], "U qo'shinni ham boshqargan."),
        mcq("Oltin O'rdaning dastlabki poytaxti qaysi?", ["Saroy Botu", "Saroy Berka", "Qozon", "Qoraqurum"], "Volga quyi oqimida."),
        mcq("Oltin O'rdani 1502-yilda yakuniy mag'lub etgan kim?", ["Mengli Garay", "Ivan III", "Amir Temur", "Uzun Hasan"], "Qrim xoni."),
    ], terms=[
        ("Ulus", "chingiziyga berilgan hudud va aholi"),
        ("Qurultoy", "zodagonlar yig'ini"),
        ("Suyurg'ol", "xizmat uchun in'om etilgan yer-mulk"),
        ("Beklarbegi", "ijro va qo'shin boshlig'i"),
    ], dates=[
        ("1237–1242-yillar", "Botuxon yurishlari"),
        ("1269-yil", "Oltin O'rda mustaqilligi"),
        ("1395-yil", "To'xtamish yengildi"),
        ("1502-yil", "Oltin O'rda tugadi"),
    ], people=[
        ("Botuxon", "Oltin O'rda asoschisi"),
        ("O'zbekxon", "Oltin O'rda xoni"),
        ("To'xtamishxon", "Oltin O'rda xoni"),
    ]),
]
