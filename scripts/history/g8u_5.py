"""8-sinf «O'zbekiston tarixi» (2023) — 9–11-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    9: [
        "## Ulusning bekliklarga bo'linishi",
        "XIV asrning 40–50-yillarida Chig'atoy ulusida o'zaro urushlar va o'zboshimchalik hukm surdi. 1346-yil bahorida Qarshi yaqinidagi jangda amir Qazag'on Qozonxonni yengdi, xon halok bo'ldi. Chingiziy bo'lmagani uchun Qazag'on taxtga o'tira olmas edi, shu sababli Donishmandchaxonni, keyin Bayonqulixonni taxtga o'tqazib, hokimiyatni o'zi boshqardi. 1358-yilda fitnachilar Qazag'onni o'ldirdi, o'g'li Abdulla hokimiyatni ushlab tura olmadi. Hisor hokimi Bayon Suldus va Kesh hokimi Hoji Barlos taxtga Temurshohni o'tqazdi, ammo uning ta'siri kam bo'lib, ulus mayda bekliklarga bo'linib ketdi.",
        "## Tug'luq Temur yurishi va Temurbek",
        "Ulusning sharqiy qismida — Mo'g'ulistonda xon deb e'lon qilingan Tug'luq Temur g'arbda ham chingiziylar hukmini tiklash uchun 1360-yil fevral–mart oylarida Movarounnahrga bostirib kirdi. Shu voqealar bilan bog'liq holda manbalarda ilk bor Amir Temur nomi tilga olinadi. Amir Temur 1336-yil 9-aprelda Kesh yaqinidagi Xo'ja Ilg'or qishlog'ida barlos urug'idan bo'lgan Tarag'oy bahodir oilasida tug'ilgan. U diniy va dunyoviy ilmlarni o'rgangan, tarix, tibbiyot, astronomiya, me'morchilikni yaxshi bilgan, mohir shaxmatchi bo'lgan. Hoji Barlos Xurosonga qochganda, Temur \"ikkovimiz ketsak, merosiy yurtimiz begonalarga qoladi\" deb, Tug'luq Temur xizmatiga bordi va 24 yoshida Kesh dorug'asi (hokimi) etib tayinlandi. Ammo xon Movarounnahrda noib qilib qoldirgan o'g'li Ilyosxo'ja va amir Bekchikning zo'ravonligi tufayli Temur yurtni tark etishga majbur bo'ldi.",
        "## Amir Husayn bilan ittifoq",
        "1360-yilda Temur Qazag'onning nabirasi, Balx hokimi Amir Husayn bilan yaqinlashib, uning singlisi O'ljoy Turkon og'oga uylandi. To'qqiz yil davomida u Husayn bilan avval yonma-yon, keyin raqib bo'lib faoliyat yuritdi. 1362-yilda Seyistonda jangda o'ng qo'li va o'ng oyog'iga o'q tegib, bir umr oqsoq bo'lib qoldi. 1363–1364-yillarda ikki amir Ilyosxo'jani Movarounnahrdan haydab chiqardi; Husayn ulug' amir bo'lib, Qobilshohni nomigagina xon qildi, Temur yana Keshni boshqardi.",
        "## Loy jangi",
        "1365-yil 22-mayda Chinoz bilan Toshkent oralig'ida mo'g'ullar bilan hal qiluvchi jang bo'ldi. Kuchli yomg'irdan maydon loyga aylangani uchun u \"Loy jangi\" deb ataladi; yoy iplari bo'shab, kamonchilar ojiz qoldi. Temur boshqargan so'l qanot dushmanni ortga surdi, lekin Husayn mo'g'ullarning soxta chekinish hiylasidan qo'rqib, Temurning birgalikda hujum qilish taklifiga quloq solmadi. Jang yutqazildi, amirlar o'z yurtlariga chekindi va Samarqand himoyasiz qoldi.",
        "## Samarqanddagi sarbadorlar",
        "Shahar mudofaasini sarbadorlar (\"boshi dorda\") o'z qo'liga oldi. Bu harakat XIV asr 30-yillarida Xurosonda mo'g'ul zulmiga qarshi paydo bo'lgan edi. Samarqandda unga madrasa mudarrisi Mavlonozoda, mergan Xurdak Buxoriy va hunarmandlar oqsoqoli Abu Bakr Kalaviy boshchilik qildi. Mo'g'ullar bosh ko'chadan kirganda kamonchilar pistirmasiga duch kelib, katta talafot ko'rdi; ot o'lati ham tarqalib, Ilyosxo'ja Movarounnahrni tark etdi. 1366-yil bahorida Amir Husayn Konigilda sarbadorlar boshliqlarini ziyofatga chaqirib, ertasiga ularni qatl ettirdi. Mavlonozodani Amir Temur himoyasiga olib qutqardi, bu Samarqand xalqining unga hurmatini oshirdi.",
    ],
    10: [
        "## Ikki amir o'rtasidagi raqobat",
        "Konigil voqeasidan keyin Samarqand xalqi orasida Husaynga ishonch kamayib, Temurning nufuzi oshdi. Husayn amirlarga og'ir soliq solib, Temurning safdoshlarini siquvga oldi; Temur esa ularning qarzini to'lashda hatto xotinining taqinchoqlarini ham ayamadi. 1366-yilda O'ljoy Turkon og'oning vafoti ikki amir orasidagi so'nggi rishtani uzdi. 1370-yilda Husayn Balxda, Temur Termiz yaqinidagi Biyo degan joyda jangga hozirlandi. Shu yerda diniy arbob Mir Sayyid Baraka Temurga hokimiyat ramzi — nog'ora va bayroq topshirdi, Husayndan norozi amirlar Temurga qo'shila boshladi.",
        "## Movarounnahr amiri",
        "1370-yil aprelida Balx ikki kunlik qamaldan keyin taslim bo'ldi. Masjid minorasiga yashiringan Husayn qo'lga olinib, qasos olish maqsadida amir Kayxusrav tomonidan o'ldirildi. Qurultoy chingiziy Suyurg'atmishni (1370–1388) xon qildi, davlatni esa \"Movarounnahr amiri\" bo'lgan Amir Temur boshqardi. 34 yoshli Temur Samarqandni poytaxt qildi. Suyurg'atmish va uning o'g'li Sulton Mahmudxon nomigagina xon bo'lib, barcha hokimiyat Temur qo'lida edi. Qurultoyga bo'ysunmagan Shiburg'on hokimi Zinda Chashm mag'lub etildi, ammo Temur uni afv etdi. \"Temur tuzuklari\"da u muxoliflarning ko'nglini ovlab, ularni do'stga aylantirish tadbirlarini qo'llaganini yozadi.",
        "## Dastlabki islohotlar",
        "Amir Temur qonun ustuvorligini ta'minladi, maxsus qo'shin tuzib, sipohsolorlar, vazir, tuman boshliqlari va mingboshilarni tayinladi. Samarqanddagi qurultoyda amirlarga martabasiga qarab mansab va mulk ulashdi. Dastlabki farmonlarida yo'llar xavfsizligi, pochta, xarob yerlarni obod qilish, rabot va xonaqohlar, kambag'allar uchun xayrxonalar qurish buyurilgan. U sayyidlar, ulamolar, qozi va shayxlarga katta hurmat ko'rsatdi. \"Tuzuklar\"da u har ishni kengash bilan boshlaganini, ishga kirishishdan oldin undan chiqish yo'llarini ham o'ylab qo'yganini yozgan. Amir Temur Turon zaminida davlat mustaqilligini tiklab, markazlashgan davlat tizimini yaratdi.",
        "## Suiqasd",
        "1372-yilda Mo'g'uliston yurishidan qaytayotganda Temurni O'tror yaqinida ov paytida qo'lga olish rejasi tuzildi. Xavfsizlik xizmati fitnani fosh etdi. Ayrim fitnachilar jazolandi, Saroymulkxonimning qarindoshi Amir Muso afv etildi, payg'ambar avlodidan bo'lganlar esa hajga jo'natildi. Temur sayyidlar va ulamolarni o'limga hukm qilmay, nufuzli kishilarning iltimoslarini inobatga olib, jamiyat barqarorligini saqlashga intildi.",
    ],
    11: [
        "## Chegaralarni mustahkamlash",
        "XIV asr 70-yillari boshida Amir Temur Amudaryo va Sirdaryo oralig'idagi yerlarni birlashtirdi, Farg'ona vodiysi, O'tror, Yassi va Sayramni egalladi. 1376-yilda o'g'li Umarshayx Mirzoni Farg'ona hokimi qildi. Mo'g'uliston bilan kurash 1371–1390-yillarda davom etdi: Temur mo'g'ul xonlarini Irtish ortiga chekinishga majbur qilib, ularning qarorgohini egalladi va Xizirxo'jani xon qilib tayinladi. Shu bilan Sirdaryo bo'yi va Farg'onaga solinayotgan xavfga chek qo'yildi. Shimolda u Jo'chi ulusining ikki qismi — Oltin O'rda va Oq O'rda bilan ham kurashdi.",
        "## Xorazmga yurishlar",
        "Mo'g'ullar davrida Xorazm ikkiga bo'lingan edi: markazi Urganch (Gurganj) bo'lgan shimoliy qismi Jo'chi ulusiga, markazi Kat bo'lgan janubiy qismi Chig'atoy ulusiga qarardi. 1360-yillarda qo'ng'irot so'fiylari sulolasidan Husayn So'fi ikki qismni birlashtirib oldi. Temur yuborgan elchiga u \"Mamlakatni qilich bilan olganman, faqat qilich bilan olish mumkin\" deb javob berdi, ikkinchi elchi zindonga tashlandi. 1371-yilda Temur Xorazmga yurib, Katni oldi; Husayn So'fi yengilib, Gurganjda vafot etdi. Uning akasi Yusuf So'fi sulh tuzib, uni bir necha bor buzdi, shuning uchun yurishlar takrorlandi. Yusuf So'fining qizi Sevinchbeka (Xonzoda begim) Temurning o'g'li Jahongir Mirzoga uzatilgan, ulardan valiahd Muhammad Sulton tug'ilgan. Oxiri Sulaymon So'fi To'xtamish bilan birlashib hujum qilgach, 1388-yilgi beshinchi yurishda Gurganj egallandi va so'fiylar sulolasi tugatildi; Xorazmda Temur nomiga xutba o'qilib, tanga zarb etildi.",
        "## Xuroson va Eron",
        "Xurosonda kurdlar sulolasidan Hirot hukmdori Malik G'iyosiddin Pir Ali Temurning elchisini ushlab qoldi. 1381-yil fevralida Temur Xurosonga yurdi va Hirot kalitlarini topshirdi; Temur 2000 asirni ozod qilishni buyurdi. Shayx Zayniddin Toyobodiy Temurga shaharni vayron qilmaslik va xalqqa zulm qilmaslikni nasihat qilgan va uning pirlaridan biriga aylangan. Temurning katta yurishlari \"uch yillik\" (1386–1388), \"besh yillik\" (1392–1396) va \"yetti yillik\" (1399–1405) deb ataladi. Uch yillik yurishda Ozarbayjon, Mozandaron, G'ilon, Tiflis va Van qal'alari egallandi. Temur o'z ixtiyori bilan taslim bo'lgan shaharlarga ziyon yetkazmagan, ammo Isfahon aholisi u qoldirgan 3 ming askarni qirib tashlagach, aybdorlarni qattiq jazolagan. Besh yillik yurishda Erondagi muzaffariylar sulolasi tugatildi, so'nggi hukmdor Shoh Mansur jangda halok bo'ldi. 1394-yilda Mordin qamali paytida nabirasi Ulug'bek tug'ilgani haqida xabar kelgach, Temur xursandligidan qal'a aholisining gunohidan kechgan.",
    ],
}

TOPICS = [
    topic(9, "XIV asrning o'rtalarida Turonda yuzaga kelgan siyosiy vaziyat", TEXT[9], [
        tf("Amir Temur 1336-yil 9-aprelda tug'ilgan.", "T", "Kesh yaqinidagi Xo'ja Ilg'or qishlog'ida."),
        tf("Amir Temur Seyistondagi jangda jarohatlanib, oqsoq bo'lib qolgan.", "T", "1362-yilda."),
        tf("Loy jangida Amir Husayn va Amir Temur g'alaba qozongan.", "F", "Jang mo'g'ullar foydasiga tugagan."),
        tf("Mavlonozodani Amir Husayn afv etgan.", "F", "Uni Amir Temur himoyasiga olib qutqargan."),
        mcq("Loy jangi qachon bo'lgan?", ["1365-yil 22-may", "1360-yil mart", "1370-yil aprel", "1346-yil bahor"], "Chinoz va Toshkent oralig'ida."),
        mcq("Amir Temur 1360-yilda qaysi viloyatga dorug'a etib tayinlangan?", ["Kesh", "Samarqand", "Balx", "Farg'ona"], "24 yoshida Kesh dorug'asi bo'lgan."),
        mcq("\"Sarbador\" so'zi nimani anglatadi?", ["Boshi dorda", "Ozod odam", "Mard jangchi", "Yer egasi"], "Forscha \"boshi dorda\"."),
        mcq("Samarqand sarbadorlarining rahbarlaridan biri kim edi?", ["Mavlonozoda", "Hoji Barlos", "Bekchik", "Bayon Suldus"], "Madrasa mudarrisi Mavlonozoda."),
    ], terms=[
        ("Dorug'a", "viloyat yoki tuman hokimi"),
        ("Sarbadorlar", "\"boshi dorda\" — mo'g'ul zulmiga qarshi harakat"),
        ("Loy jangi", "1365-yilda mo'g'ullar bilan bo'lgan jang"),
    ], dates=[
        ("1336-yil 9-aprel", "Amir Temur tug'ildi"),
        ("1346-yil", "Qazag'on Qozonxonni yengdi"),
        ("1360-yil", "Tug'luq Temur yurishi, Temur Kesh dorug'asi"),
        ("1362-yil", "Seyistondagi jarohat"),
        ("1365-yil 22-may", "Loy jangi"),
        ("1366-yil", "Konigil voqeasi"),
    ], people=[
        ("Tug'luq Temur", "Mo'g'uliston xoni"),
        ("Ilyosxo'ja", "Tug'luq Temurning o'g'li, Movarounnahr noibi"),
        ("Amir Husayn", "Balx hokimi, Qazag'onning nabirasi"),
        ("Mavlonozoda", "sarbadorlar rahbari"),
    ]),

    topic(10, "Amir Temur – Movarounnahr hukmdori", TEXT[10], [
        tf("Mir Sayyid Baraka Temurga nog'ora va bayroq topshirgan.", "T", "Bu hokimiyat ramzlari edi."),
        tf("1370-yilgi qurultoyda Amir Temur xon deb e'lon qilingan.", "F", "Xon qilib chingiziy Suyurg'atmish ko'tarilgan, Temur \"Movarounnahr amiri\" bo'lgan."),
        tf("Amir Temur Samarqandni poytaxt qilgan.", "T", "Keshdan Samarqandga ko'chgan."),
        tf("Amir Temur Zinda Chashmni qatl ettirgan.", "F", "U Zinda Chashmni afv etgan."),
        mcq("Amir Husayn qaysi shaharda taslim bo'lgan?", ["Balx", "Samarqand", "Termiz", "Hirot"], "1370-yil aprelida."),
        mcq("Suyurg'atmish qaysi yillarda nomigagina xon bo'lgan?", ["1370–1388", "1388–1402", "1360–1370", "1346–1348"], "Undan keyin o'g'li Sulton Mahmudxon."),
        mcq("Amir Temur qarorlari va o'gitlari jamlangan asar qaysi?", ["\"Temur tuzuklari\"", "\"Zafarnoma\"", "\"Siyosatnoma\"", "\"Jome at-tavorix\""], "\"Temur tuzuklari\"."),
        mcq("1372-yildagi suiqasd qayerda amalga oshirilishi kerak edi?", ["O'tror yaqinida", "Samarqandda", "Balxda", "Keshda"], "Qarosomon mavzeyida ov paytida."),
    ], terms=[
        ("Qurultoy", "amirlar va lashkarboshilarning kengashi"),
        ("Sipohsolor", "qo'shin boshlig'i"),
        ("Rabot", "yo'l bo'yidagi karvonsaroy"),
        ("\"Temur tuzuklari\"", "Amir Temurning davlat boshqaruvi haqidagi o'gitlari"),
    ], dates=[
        ("1366-yil", "O'ljoy Turkon og'o vafot etdi"),
        ("1370-yil aprel", "Amir Temur Movarounnahr amiri bo'ldi"),
        ("1372-yil", "Temurga suiqasd fosh etildi"),
    ], people=[
        ("Mir Sayyid Baraka", "Temurning piri"),
        ("Suyurg'atmish", "nomigagina xon"),
        ("Zinda Chashm", "Shiburg'on hokimi"),
        ("Saroymulkxonim", "Temurning rafiqasi"),
    ]),

    topic(11, "Amir Temur markazlashgan davlat tuzish yo'lida", TEXT[11], [
        tf("Amir Temurning Mo'g'ulistonga qarshi kurashi yigirma yilga yaqin davom etgan.", "T", "1371–1390-yillarda."),
        tf("Mo'g'ullar davrida Janubiy Xorazmning markazi Urganch bo'lgan.", "F", "Janubiy Xorazm markazi Kat, shimoliyniki Urganch bo'lgan."),
        tf("Xorazmdagi so'fiylar sulolasi 1388-yilda tugatilgan.", "T", "Beshinchi yurishda."),
        tf("Muzaffariylar sulolasi \"uch yillik\" yurishda tugatilgan.", "F", "U \"besh yillik\" yurishda tugatilgan."),
        mcq("\"Besh yillik\" yurish qaysi yillarda bo'lgan?", ["1392–1396", "1386–1388", "1399–1405", "1371–1376"], "1392–1396-yillarda."),
        mcq("Kimning tug'ilgani haqidagi xabardan keyin Temur Mordin aholisini afv etgan?", ["Ulug'bek", "Shohrux", "Muhammad Sulton", "Boysung'ur"], "1394-yilda."),
        mcq("Amir Temur 1376-yilda Farg'ona hokimi qilib kimni tayinlagan?", ["Umarshayx Mirzo", "Mironshoh Mirzo", "Jahongir Mirzo", "Shohrux Mirzo"], "Umarshayx Mirzoni."),
        mcq("Hirot hukmdori kim edi?", ["Malik G'iyosiddin Pir Ali", "Husayn So'fi", "Shoh Mansur", "Sulton Iso"], "Kurdlar sulolasidan."),
    ], terms=[
        ("Oltin O'rda / Oq O'rda", "Jo'chi ulusining ikki qismi"),
        ("So'fiylar", "Xorazmdagi qo'ng'irot sulolasi"),
        ("Muhassil", "tovon pulini yig'uvchi amaldor"),
    ], dates=[
        ("1371-yil", "Xorazmga birinchi yurish"),
        ("1376-yil", "Umarshayx Farg'ona hokimi"),
        ("1381-yil", "Hirot egallandi"),
        ("1386–1388-yillar", "uch yillik yurish"),
        ("1388-yil", "Gurganj egallandi"),
        ("1392–1396-yillar", "besh yillik yurish"),
        ("1399–1405-yillar", "yetti yillik yurish"),
    ], people=[
        ("Husayn So'fi", "Xorazm hukmdori"),
        ("Yusuf So'fi", "sulhni buzgan Xorazm hukmdori"),
        ("Zayniddin Toyobodiy", "Temurning piri"),
        ("Shoh Mansur", "muzaffariylarning so'nggi hukmdori"),
    ]),
]
