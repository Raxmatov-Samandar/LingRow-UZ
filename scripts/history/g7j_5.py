"""7-sinf «Jahon tarixi» (2022) — 10, 11-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi "Jand (hozirgi Navoiy viloyati)" noto'g'ri — Jand Sirdaryoning quyi oqimida, joylashuvi matnda shunday berildi.
Qutuzning Jaloliddin Manguberdiga qarindoshligi manbalarda rivoyat sifatida keladi — shunday ko'rsatildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. V–XIII asrlarda Osiyo va Amerika"

TEXT = {
    10: [
        "## Davlatning tashkil topishi",
        "Saljuqiylar turkiy o'g'uzlar tarkibida dastlab hozirgi Janubiy Qozog'iston va Sirdaryoning o'rta oqimida ko'chmanchi bo'lib yashagan. Shimoldagi qabilalar siquvi bilan ular Sirdaryoning quyi oqimidagi Jand shahri atrofiga ko'chib, Saljuqbek boshchiligida islomni qabul qildi. Sulola nomi o'g'uzlar boshlig'i Saljuqbek ibn Do'qoq nomidan olingan. Qoraxoniylar Movarounnahrni egallagach, saljuqiylar Mahmud G'aznaviy roziligi bilan 1025-yilda Xurosonga ko'chdi va qoraxoniylar bilan g'aznaviylar kurashidan foydalanib, Xurosonni asta-sekin egalladi. 1038-yilda Saljuqning nabirasi To'g'rulbek sulton deb e'lon qilindi va Saljuqiylar davlatiga asos solindi.",
        "## G'arbga yurishlar",
        "To'g'rulbek ukasi Chag'ribekni Xurosonda qoldirib, g'arbga yurdi va qisqa vaqtda G'arbiy Eron, Ozarbayjon va Iroqni bo'ysundirdi. 1055-yilda Bag'dodda To'g'rulbek nomiga xutba o'qildi: Abbosiy xalifa Al-Qoim uni sulton va \"Sharq va G'arb podshohi\" deb tan olishga majbur bo'ldi. Shu tariqa saljuqiylar Amudaryodan Frotgacha bo'lgan hududda hukmronlik o'rnatdi.",
        "## Yuksalish davri",
        "Davlat Alp Arslon (1063–1072) va uning o'g'li Malikshoh davrida yanada kuchaydi. Alp Arslon Kichik Osiyoga yurishlar qildi va 1071-yilgi Manzikert (Malazgird) jangida Vizantiya qo'shinini yengdi. Saljuqiylar qudratining cho'qqisi Malikshoh (1072–1092) davriga to'g'ri keladi: u 1074-yilda qoraxoniylardan Buxoro va Samarqandni oldi, Farg'onani egallab, Sharqiy Turkistongacha yetdi. XI asr oxirida davlat Sharqiy Turkistondan O'rta Yer va Marmar dengizlarigacha cho'zilgan edi. Malikshoh vafotidan keyin taxt uchun kurash boshlanib, XII asr boshida davlat sharqiy va g'arbiy qismlarga bo'linib ketdi.",
        "## Davlat boshqaruvi",
        "Saljuqiylar boshqaruv, soliq va yer egaligi tartiblarini sharqdagi musulmon davlatlaridan olgan. Oliy hukmdor — sulton (sulton ul-a'zam) bo'lib, taxt otadan o'g'ilga o'tgan, uning nomidan xutba o'qilib, tanga zarb qilingan. Boshqaruv dargoh (saroy) va devonlarga bo'lingan; barcha devonlarga bosh vazir devoni — devoni a'lo rahbarlik qilgan. Eng mashhur bosh vazir Nizomulmulk davlat boshqaruviga oid \"Siyosatnoma\" asarini yozgan. Viloyatlarni sulton tayinlagan voliylar boshqargan.",
        "## Ko'niya sultonligi va turk xalqining shakllanishi",
        "Manzikert g'alabasidan keyin Anatoliyaga ko'plab o'g'uzlar ko'chib keldi. XI asr oxirida ular bu yerda Ko'niya sultonligini tuzdi; uning markazi avval Nikeya, keyin Ko'niya bo'lgan. Sultonlik Alouddin Kayqubod davrida eng yuksak cho'qqiga chiqdi, Ko'niya, Qaysari, Sivas hunarmandchilik va savdo markazlari edi. Kichik Osiyoda rasman saljuqiylarga tobe, amalda mustaqil beyliklar (bekliklar) ham paydo bo'ldi. O'troqlashgan turklar dehqonchilik va hunarmandchilikka o'tdi, yunon va armanlarning bir qismi islomni qabul qildi. XI asr oxiridan o'g'uz turklari va ular bilan qo'shilgan yunonlar, forslar, armanlar, gruzinlardan turk millati shakllana boshladi. 1243-yilda mo'g'ullar bosqini sultonlikni zaiflashtirdi, 1308-yilda u beyliklarga bo'linib ketdi. Ulardan biri — Usmon beyligi keyinchalik Usmonli imperiyasining asosiga aylandi.",
    ],
    11: [
        "## Mo'g'ul qabilalarining hayoti",
        "Mo'g'ul qabilalari qadimdan Janubiy Sibir, Manchjuriya va Mo'g'uliston hududlarida yashagan. Ko'pchiligi ko'chmanchi chorvador bo'lgan, o'rmondagi ayrim urug'lar ov va baliqchilik bilan kun kechirgan. Ularda ajdodlar ruhiga sig'inish va shomonlik e'tiqodlari kuchli edi. XII asrning ikkinchi yarmidan mulkiy tabaqalanish kuchaydi: urug' jamoalari alohida xo'jaliklar — ayllarga bo'lindi, boy xonadonlar paydo bo'ldi. Urug' boshliqlari — no'yonlar urug'doshlaridan navkarlar olib, harbiy bo'linmalar tuzdi. Qabilalar xonlar boshqargan harbiy ittifoqlarga birlashdi; ularning yig'ini — qurultoy urush, sulh, xon saylash va hatto aybdor xonni sud qilish masalalarini hal qilgan.",
        "## Chingizxon davlati",
        "Qabilalar o'rtasidagi urushlarda Temuchin (1155–1227) g'olib chiqdi. 1206-yilda Onon daryosi bo'yidagi qurultoyda u ulug' xon deb e'lon qilindi va bosh shomon unga Chingizxon unvonini berdi; \"chingiz\" so'zi \"kuchli\", \"qudratli\" ma'nolarini anglatadi. Davlat poytaxti Qoraqurum bo'ldi.",
        "## Mo'g'ullar qo'shini",
        "Ko'chmanchi hayot mo'g'ullarga a'lo otliq qo'shin tuzish imkonini berdi. Tinchlikda chorvador bo'lgan mo'g'ullar urush boshlanishi bilan o'nlik tizimidagi muntazam qo'shinga aylangan, uni o'nboshi, yuzboshi, mingboshi va tumanboshilar boshqargan. Xitoyga yurishlarda ular devor teshadigan palaxmon va o't sochuvchi qurollarni o'zlashtirib, shahar olish san'atini egallagan. Sevimli qurol kamon bo'lib, jangchilar nayza, qilich va arqon bilan ham qurollangan. Qo'shin markaz va ikki qanotga bo'lingan: markaz yolg'ondan chekinib, dushmanni qanotlar zarbasiga olib kelgan. Chingizxonning \"keshik\" deb atalgan maxsus gvardiyasi doim jangga shay turgan. Mohir qo'mondonlik, intizom va qo'shni mamlakatlardagi siyosiy tarqoqlik mo'g'ullarga g'alaba keltirdi.",
        "## Istilolar",
        "Chingizxon naymanlar, uyg'urlar, yoqutlar, qirg'izlar va buryatlarni bo'ysundirib, 1211-yilda Shimoliy Xitoyga urush boshladi. 1218-yilda Yettisuv va Sharqiy Turkistonga, 1219–1221-yillarda Xorazmshohlar davlatiga bosqin uyushtirildi, keyin Afg'oniston va Sharqiy Eron egallanib, Kavkaz orqali Dashti Qipchoqqa chiqildi; Kalka daryosi bo'yida qipchoqlar va ruslarning ittifoqchi qo'shini yengildi. 1224-yilda Chingizxon bosib olingan yerlarni uluslarga bo'lib, o'g'illari Jo'ji, Chig'atoy, O'qtoy va Tuluga berdi, O'qtoyni vorisi qilib tayinladi. Nabirasi Botuxon 1237–1242-yillarda Rus knyazliklarini istilo qilib, Sharqiy Yevropaga yurishlar qildi va Oltin O'rda davlatiga asos soldi. Tuluning o'g'li Xuloku 1256-yilda Eronni egallab, Xulokuylar davlatini tuzdi, 1258-yilda Bag'dodni olib, uch haftadan ko'proq taladi; kutubxonadagi kitoblar Dajlaga tashlangani, daryo siyohdan qorayib ketgani aytiladi. Keyin Suriya egallanib, Halab vayron qilindi, Damashq jangsiz taslim bo'ldi.",
        "## \"Mo'g'ullar g'olibi\"",
        "Xuloku Misrdan taslim bo'lishni talab qildi, lekin sulton rozi bo'lmadi. 1260-yilda Ayn-Jalut jangida Sayfiddin Qutuz boshchiligidagi misrliklar mo'g'ullarni yengib, ularning Yaqin Sharq va Afrikaga yurishini to'xtatdi. Rivoyatlarga ko'ra, Qutuz Xorazmshohlar avlodidan, Jaloliddin Manguberdining jiyani bo'lgan; u qul sifatida sotilib, Misr mamluklari qo'shinida xizmat qilgan va bosh sarkardalikkacha ko'tarilgan. Shu g'alaba uchun uni \"Mo'g'ullar g'olibi\" deyishgan.",
    ],
}

TOPICS = [
    topic(10, "Saljuqiylar davlati", TEXT[10], [
        tf("Saljuqiylar sulolasi nomi o'g'uzlar boshlig'i Saljuqbek nomidan olingan.", "T", "Saljuqbek ibn Do'qoq."),
        tf("Saljuqiylar davlatiga Alp Arslon asos solgan.", "F", "Davlatga 1038-yilda To'g'rulbek asos solgan."),
        tf("\"Siyosatnoma\" asarini bosh vazir Nizomulmulk yozgan.", "T", "Davlat boshqaruviga oid asar."),
        tf("Malikshoh Hindistonni bosib olgan.", "N", "Matnda bunday ma'lumot yo'q; u Movarounnahr va Sharqiy Turkistongacha borgan."),
        mcq("Saljuqiylar qaysi yili Bag'dodni egallab, xalifani o'zlariga tobe qildi?", ["1055-yil", "1038-yil", "1071-yil", "1092-yil"], "1055-yilda To'g'rulbek nomiga xutba o'qildi."),
        mcq("Saljuqiylar qudratining cho'qqisi qaysi sulton davriga to'g'ri keladi?", ["Malikshoh", "To'g'rulbek", "Alp Arslon", "Chag'ribek"], "Malikshoh (1072–1092)."),
        mcq("1071-yilgi Manzikert jangida saljuqiylar kimni yengdi?", ["Vizantiyani", "Qoraxoniylarni", "G'aznaviylarni", "Mo'g'ullarni"], "Shundan keyin o'g'uzlar Anatoliyaga ko'chib kelgan."),
        mcq("Ko'niya sultonligi qaysi yili beyliklarga bo'linib ketdi?", ["1308-yil", "1243-yil", "1092-yil", "1258-yil"], "1308-yilda; ulardan biri Usmon beyligi."),
    ], terms=[
        ("Sulton", "saljuqiylarda oliy hukmdor"),
        ("Devoni a'lo", "bosh vazir devoni"),
        ("Xutba", "juma namozidagi va'z; unda hukmdor nomi tilga olingan"),
        ("Beylik", "Kichik Osiyodagi turk bekligi"),
    ], dates=[
        ("1025-yil", "saljuqiylar Xurosonga ko'chdi"),
        ("1038-yil", "Saljuqiylar davlati tashkil topdi"),
        ("1055-yil", "Bag'dod egallandi"),
        ("1071-yil", "Manzikert jangi"),
        ("1072–1092-yillar", "Malikshoh hukmronligi"),
        ("1308-yil", "Ko'niya sultonligi parchalandi"),
    ], people=[
        ("To'g'rulbek", "Saljuqiylar davlati asoschisi"),
        ("Alp Arslon", "Manzikertda Vizantiyani yenggan sulton"),
        ("Malikshoh", "saljuqiylar eng qudratli bo'lgan davr sultoni"),
        ("Nizomulmulk", "bosh vazir, \"Siyosatnoma\" muallifi"),
    ]),

    topic(11, "Mo'g'ullar davlati", TEXT[11], [
        tf("Temuchin 1206-yilda Onon daryosi bo'yidagi qurultoyda ulug' xon deb e'lon qilingan.", "T", "Bosh shomon unga Chingizxon unvonini bergan."),
        tf("Chingizxon davlatining poytaxti Bag'dod bo'lgan.", "F", "Poytaxt Qoraqurum bo'lgan."),
        tf("Chingizxonning maxsus gvardiyasi keshik deb atalgan.", "T", "U doim jangga shay turgan."),
        tf("Chingizxon Yaponiyaga dengiz yurishi qilgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Mo'g'ullarning Xorazmshohlar davlatiga bosqini qaysi yillarda bo'lgan?", ["1219–1221", "1237–1242", "1211–1215", "1256–1258"], "1219–1221-yillarda."),
        mcq("Oltin O'rda davlatiga kim asos solgan?", ["Botuxon", "Xuloku", "O'qtoy", "Chig'atoy"], "Chingizxonning nabirasi Botuxon."),
        mcq("Xuloku Bag'dodni qaysi yili egalladi?", ["1258-yil", "1256-yil", "1260-yil", "1224-yil"], "Shu bilan Arab xalifaligi tugadi."),
        mcq("1260-yilda Ayn-Jalutda mo'g'ullarni kim yengdi?", ["Sayfiddin Qutuz", "Jaloliddin Manguberdi", "Alp Arslon", "Al-Mansur Ali"], "Misr qo'shini sarkardasi Qutuz."),
    ], terms=[
        ("Ayl", "mo'g'ullarda alohida ko'chmanchi xo'jalik"),
        ("No'yon", "urug' boshlig'i, zodagon"),
        ("Qurultoy", "qabila ittifoqining oliy yig'ini"),
        ("Keshik", "Chingizxonning maxsus gvardiyasi"),
        ("Ulus", "Chingizxon o'g'illariga bo'lib bergan mulk-hudud"),
    ], dates=[
        ("1206-yil", "Chingizxon ulug' xon deb e'lon qilindi"),
        ("1211-yil", "Shimoliy Xitoyga yurish"),
        ("1219–1221-yillar", "Xorazmshohlar davlatiga bosqin"),
        ("1224-yil", "uluslarga bo'linish"),
        ("1237–1242-yillar", "Botuxonning Sharqiy Yevropaga yurishlari"),
        ("1258-yil", "Bag'dod egallandi"),
        ("1260-yil", "Ayn-Jalut jangi"),
    ], people=[
        ("Chingizxon (Temuchin)", "Mo'g'ullar davlati asoschisi (1155–1227)"),
        ("Botuxon", "Oltin O'rda asoschisi"),
        ("Xuloku", "Xulokuylar davlati asoschisi, Bag'dodni olgan"),
        ("Sayfiddin Qutuz", "\"Mo'g'ullar g'olibi\", Misr sarkardasi"),
    ]),
]
