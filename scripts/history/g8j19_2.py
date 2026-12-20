"""8-sinf «Jahon tarixi» (2019) — II bob, 5–8-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1714-yilda vafot etgan qirolicha Anna styuartlar sulolasidan (darslikda «oranyelar»); Georg I — Yakov I ning avlodi (darslikda «ajdodi»).
- Valmi jangi 1792-yil 20-sentabrda bo'lgan, monarxiya 21-sentabrda bekor qilingan, respublika 22-sentabrdan hisoblanadi.
- 1792-yilda saylash huquqi yoshi darslikda 25 deyilgan (aslida 21) — yosh kiritilmadi.
- Qirol Karl I 1649-yil yanvarda qatl etilgan (darslikda aytilmagan, qo'shildi).
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. XVI–XVIII asrlarda Yevropa va Amerika mamlakatlari"

TEXT = {
    5: [
        "## Absolutizm",
        "XVI asrda Angliyada tyudorlar sulolasi davrida qirolning cheklanmagan hokimiyati — absolutizm shakllandi. Genrix VIII cherkovni ham, parlamentni ham o'ziga bo'ysundirdi. 1558–1603-yillarda hukmronlik qilgan Yelizaveta I davrida Angliya kuchli dengiz davlatiga aylandi. Undan keyin taxtga styuartlar sulolasidan Yakov I keldi.",
        "## Inqilob sabablari",
        "Yangi zodagonlar va savdogarlar kapitalistik tartiblar tarafdori edi, qirol esa eski tartibni saqlamoqchi bo'ldi. Karl I parlamentni tarqatib, yakka o'zi boshqardi, kalvinist puritanlarni ta'qib qildi. Xazina bo'shagach, 1640-yilda u yana parlament chaqirishga majbur bo'ldi. \"Uzoq muddatli parlament\" deb nomlangan bu majlis inqilobni boshlab berdi.",
        "## Fuqarolar urushi",
        "Mamlakat qirol va parlament tarafdorlariga bo'lindi. 1643-yil oxirida hududning to'rtdan uch qismi qirol qo'lida edi, ammo Shotlandiya yordami va Oliver Kromvel otliqlari parlamentga g'alaba keltirdi. Karl I qatl etildi, 1649-yil 19-mayda Angliya respublika deb e'lon qilindi.",
        "## Protektorat va \"Sharafli inqilob\"",
        "Kromvel Irlandiya va Shotlandiyani bo'ysundirib, protektor sifatida yakka hukmron bo'ldi. Uning o'limidan keyin styuartlar qaytdi. 1688-yilda parlament Yakov II ni taxtdan tushirib, Gollandiya hukmdori Villem van Oranyeni taklif etdi. Angliya konstitutsion monarxiyaga aylandi.",
        "## XVIII asr",
        "1707-yilda Angliya va Shotlandiya birlashib, Buyuk Britaniya nomini oldi. 1714-yilda taxtga gannoverlik Georg I o'tirdi. Britaniya Fransiya bilan kurashda Hindiston va Shimoliy Amerikada yerlarni egallab, \"dengizlar hukmroni\"ga aylandi.",
    ],
    6: [
        "## Mojaro sabablari",
        "XVI–XVIII asrlarda Yevropa davlatlari hududlar, savdo yo'llari va mustamlakalar uchun kurashdi. Gabsburglar sulolasi yagona katolik imperiyasini, Angliya va Fransiya esa mustaqil milliy davlatlarni yoqladi. Katolik va protestantlar ziddiyati hamda iqtisodiy raqobat ham urushlarga olib keldi. Usmoniylar imperiyasi Gabsburglarga doimiy xavf solib turardi, shu sababli Fransiya u bilan yaxshi munosabatda bo'ldi.",
        "## O'ttiz yillik urush",
        "1618–1648-yillardagi urush nemis katoliklari va protestantlari nizosidan boshlanib, umumyevropa urushiga aylandi. Janglar asosan Germaniyada bo'ldi. 1648-yilgi Vestfal sulhi Gollandiya mustaqilligini, katolik va protestant cherkovlarining tengligini tan oldi. Germaniya tarqoqligicha qoldi, Fransiyaning mavqeyi oshdi.",
        "## Ispan merosi uchun urush",
        "1700-yilda Ispaniya qiroli Karl II vafot etgach, taxtga Fransiya qirolining nabirasi Filipp Anjuy o'tirdi. Bu qo'shnilarini xavotirga solib, yangi urush boshlandi. 1714-yilgi sulhga ko'ra Filipp Fransiya taxtidan voz kechdi. Fransiya va Gabsburglar zaiflashdi, Angliya kuchaydi.",
        "## Shimoliy va Yetti yillik urushlar",
        "Shimoliy urushda (1700–1721) Rossiya Shvetsiyani yengdi. Yetti yillik urushdan (1756–1763) eng ko'p foydani Angliya ko'rdi: Hindiston va Shimoliy Amerikadagi fransuz yerlari unga o'tdi.",
        "## Rossiya va Usmoniylar",
        "1768–1774-yillardagi rus-turk urushi Kuchukqaynarji shartnomasi bilan tugadi. Qrim xonligi Usmoniylardan ajralib, Rossiya ta'siriga tushdi va keyinroq unga qo'shib olindi, Rossiya Qora dengizda flot saqlash huquqini oldi.",
    ],
    7: [
        "## Inqilob arafasi",
        "XVIII asr oxirida Fransiya aholisi ko'p, yirik davlat edi, ammo jamiyat uch tabaqaga bo'lingandi: ruhoniylar, dvoryanlar va qolgan hamma — uchinchi tabaqa. Soliqlarni asosan uchinchi tabaqa to'lardi. Mutlaq monarxiya zarur islohotlarni o'tkaza olmadi.",
        "## 1789-yil",
        "1789-yil 5-mayda qirol Lyudovik XVI yangi soliqlar uchun General shtatlarni ochdi. Gabriel de Mirabo boshchiligidagi uchinchi tabaqa deputatlari o'zini Milliy kengash, keyin Ta'sis majlisi deb e'lon qildi. 14-iyulda parijliklar Bastiliya qal'asini egalladi — inqilob boshlandi. \"Inson va fuqaro huquqlari deklaratsiyasi\" so'z erkinligi va mulk daxlsizligini e'lon qildi, inqilob shiori \"Ozodlik, Tenglik, Birodarlik!\" bo'ldi.",
        "## Konstitutsiya va siyosiy guruhlar",
        "1791-yil sentabrda Fransiyaning ilk konstitutsiyasi qabul qilindi, qirol hokimiyati cheklandi. Deputatlar orasida qirol tarafdorlari — royalistlar, jirondachilar va eng keskin guruh — yakobinchilar ajralib turdi.",
        "## Respublika",
        "1792-yilda Avstriya va Prussiya bilan urush boshlandi. Fransuzlar Valmi yonida dushmanni to'xtatdi. Shundan so'ng Konvent monarxiyani bekor qilib, 22-sentabrdan respublika tuzumi boshlanganini e'lon qildi. 1793-yil yanvarda Lyudovik XVI qatl etildi.",
        "## Yakobinchilar diktaturasi",
        "Hokimiyat Robespyer, Marat va Danton boshchiligidagi yakobinchilarga o'tdi. Ular raqiblarini ommaviy qatl etib, terror o'rnatdi. 1794-yil 27-iyulda Robespyer qamoqqa olinib, qatl qilindi, diktatura quladi. Inqilob absolutizmni tugatdi, dehqonlarga yer berdi.",
    ],
    8: [
        "## Termidorchilar",
        "Robespyerni inqilob taqvimidagi termidor oyida ag'dargan kuchlar termidorchilar deb ataldi. Ular savdo cheklovlarini bekor qildi, natijada narxlar oshib, pul qadrsizlandi. \"Yangi boylar\" dabdabada yashar, xalq esa och edi. 1795-yil aprel va may oylarida parijliklar qo'zg'oldi, ammo harakat bostirildi.",
        "## Direktoriya",
        "1795-yil avgustda Konvent yangi konstitutsiya qabul qildi. Umumiy saylov huquqi bekor qilindi. Qonunlarni Besh yuzlar kengashi va Oqsoqollar kengashi chiqarar, ijro hokimiyati besh kishilik Direktoriyaga tegishli edi. Monarxiya tarafdorlari isyonini yosh general Napoleon Bonapart artilleriya bilan bostirdi.",
        "## Urushlar",
        "Direktoriya davrida Fransiya bosqinchilik urushlarini olib bordi: Belgiya va Reynning chap sohili qo'shib olindi, Gollandiya qaram respublikaga aylandi. Napoleon Italiyadagi g'alabalari bilan mashhur bo'ldi. Bosib olingan yerlarda feodal tartiblar bekor qilinar, ayni paytda boyliklar talanardi. 1798-yilda u Misrga yurish qildi.",
        "## 1799-yil 9-noyabr",
        "Xalq ham, boylar ham Direktoriyadan norozi edi. Misrdan qaytgan Napoleon fitnachilar bilan birga 1799-yil 9-noyabrda davlat to'ntarishi o'tkazdi. Hokimiyat uch konsulga o'tdi, ulardan biri Napoleon edi. Burjua inqilobi shu bilan yakunlandi.",
        "## Ahamiyati",
        "Inqilob feodal tartiblarni yo'q qildi va \"Ozodlik, Tenglik, Birodarlik!\" g'oyalarini butun dunyoga yoydi. Shu bilan birga uning terrori va siyosiy raqiblarni qirib tashlash amaliyoti boshqa xalqlar uchun og'ir saboq bo'ldi.",
    ],
}

TOPICS = [
    topic(5, "Angliyada qirol hokimiyatining kuchayishi. XVII asrdagi Angliya burjua inqilobi", TEXT[5], [
        tf("1649-yilda Angliya respublika deb e'lon qilindi.", "T", "1649-yil 19-mayda e'lon qilingan."),
        tf("Oliver Kromvel qirol tarafida jang qilgan.", "F", "U parlament qo'shiniga qo'mondonlik qilgan."),
        tf("\"Sharafli inqilob\" natijasida qirolning hokimiyati cheklanmagan bo'lib qoldi.", "F", "Aksincha, konstitutsion monarxiya o'rnatildi."),
        tf("Uzoq muddatli parlamentda 500 nafar deputat bo'lgan.", "N", "Deputatlar soni matnda yo'q."),
        mcq("Angliya bilan Shotlandiya qachon birlashib, Buyuk Britaniya nomini oldi?", ["1707-yilda", "1603-yilda", "1688-yilda", "1714-yilda"], "1707-yildagi uniya bilan."),
        mcq("Yelizaveta I qaysi sulolaga mansub edi?", ["tyudorlar", "styuartlar", "gannoverliklar", "gabsburglar"], "U tyudorlarning so'nggi vakili."),
        mcq("1688-yilda taxtga kim taklif etildi?", ["Villem van Oranye", "Karl II", "Georg I", "Yakov I"], "Gollandiya hukmdori Villem van Oranye."),
        mcq("Puritanlar kimlar edi?", ["Angliyadagi kalvinistlar", "qirol amaldorlari", "katolik ruhoniylar", "Shotlandiya askarlari"], "Kalvinistlar Angliyada puritanlar deb atalgan."),
    ], terms=[("Absolutizm", "monarx hokimiyati cheklanmagan boshqaruv"), ("Protektorat", "Kromvelning protektor sifatidagi yakka hokimiyati"), ("Konstitutsion monarxiya", "qirol hokimiyati parlament bilan cheklangan tuzum")],
        dates=[("1640", "Uzoq muddatli parlament, inqilob boshlandi"), ("1649", "Angliya respublika deb e'lon qilindi"), ("1688", "\"Sharafli inqilob\""), ("1707", "Buyuk Britaniya tashkil topdi")],
        people=[("Yelizaveta I", "Angliya qirolichasi (1558–1603)"), ("Karl I", "qatl etilgan ingliz qiroli"), ("Oliver Kromvel", "parlament qo'mondoni, lord-protektor")]),
    topic(6, "XVI–XVIII asrlarda xalqaro munosabatlar", TEXT[6], [
        tf("O'ttiz yillik urush Vestfal sulhi bilan yakunlandi.", "T", "1648-yilda."),
        tf("Vestfal sulhidan keyin Germaniya yagona davlatga birlashdi.", "F", "Germaniya tarqoqligicha qoldi."),
        tf("Shimoliy urushda Shvetsiya g'alaba qozondi.", "F", "Rossiya g'olib chiqdi."),
        tf("O'ttiz yillik urushda Germaniya aholisining yarmi halok bo'ldi.", "N", "Qurbonlar soni matnda berilmagan."),
        mcq("Yetti yillik urushdan eng ko'p foyda ko'rgan davlat qaysi?", ["Angliya", "Fransiya", "Ispaniya", "Avstriya"], "Fransuz mustamlakalari Angliyaga o'tdi."),
        mcq("Kuchukqaynarji shartnomasi qaysi davlatlar o'rtasida tuzilgan?", ["Rossiya va Usmoniylar", "Angliya va Fransiya", "Ispaniya va Gollandiya", "Shvetsiya va Rossiya"], "U 1768–1774-yillardagi rus-turk urushini yakunladi."),
        mcq("Vestfal sulhi qaysi davlatning mustaqilligini tan oldi?", ["Gollandiyaning", "Qrim xonligining", "Italiyaning", "Prussiyaning"], "Gollandiyaning Ispaniyadan mustaqilligi tan olindi."),
        mcq("O'ttiz yillik urush qaysi yillarda bo'lgan?", ["1618–1648", "1700–1721", "1756–1763", "1768–1774"], "1618–1648-yillarda."),
    ], terms=[("Vestfal sulhi", "O'ttiz yillik urushni tugatgan shartnoma"), ("Sulh", "urushni to'xtatuvchi kelishuv")],
        dates=[("1618–1648", "O'ttiz yillik urush"), ("1700–1721", "Shimoliy urush"), ("1756–1763", "Yetti yillik urush"), ("1774", "Kuchukqaynarji shartnomasi")],
        people=[("Filipp Anjuy", "Ispaniya taxtiga o'tirgan fransuz shahzodasi"), ("Mustafo III", "Usmoniylar sultoni")]),
    topic(7, "Fransiyada mutlaq monarxiya. Buyuk fransuz burjua inqilobi", TEXT[7], [
        tf("Bastiliya 1789-yil 14-iyulda egallandi.", "T", "Bu inqilobning boshlanishi edi."),
        tf("Uchinchi tabaqa ruhoniylardan iborat edi.", "F", "Ruhoniylar — birinchi tabaqa."),
        tf("Lyudovik XVI 1791-yilgi konstitutsiyadan keyin ham cheklanmagan hokimiyatga ega bo'lib qoldi.", "F", "Konstitutsiya uning hokimiyatini chekladi."),
        tf("Bastiliyada o'sha kuni yetti nafar mahbus bor edi.", "N", "Matnda mahbuslar haqida aytilmagan."),
        mcq("Fransiyaning ilk konstitutsiyasi qachon qabul qilindi?", ["1791-yilda", "1789-yilda", "1793-yilda", "1795-yilda"], "1791-yil sentabrda."),
        mcq("Yakobinchilar yo'lboshchisi kim edi?", ["Robespyer", "Mirabo", "Lyudovik XVI", "Napoleon"], "Robespyer, Marat va Danton."),
        mcq("Inqilobning shiori qaysi?", ["Ozodlik, Tenglik, Birodarlik!", "Duo o'qi va ishla!", "Xalq, uyg'on!", "Vatan va qirol!"], "Deklaratsiya mohiyati shu uch so'zda ifodalangan."),
        mcq("Lyudovik XVI qachon qatl qilindi?", ["1793-yil yanvarda", "1792-yil sentabrda", "1794-yil iyulda", "1789-yil mayda"], "Konvent qarori bilan 1793-yil yanvarda."),
    ], terms=[("Uchinchi tabaqa", "ruhoniy va dvoryanlardan boshqa barcha aholi"), ("Ta'sis majlisi", "konstitutsiya qabul qiluvchi parlament"), ("Yakobinchilar", "inqilobning eng keskin guruhi"), ("Royalistlar", "qirol tarafdorlari")],
        dates=[("1789-yil 14-iyul", "Bastiliyaning olinishi"), ("1791", "ilk konstitutsiya"), ("1792", "respublika e'lon qilindi"), ("1794-yil 27-iyul", "yakobinchilar diktaturasi quladi")],
        people=[("Lyudovik XVI", "Fransiya qiroli, qatl etilgan"), ("Gabriel de Mirabo", "uchinchi tabaqa yetakchisi"), ("Robespyer", "yakobinchilar rahbari")]),
    topic(8, "Buyuk fransuz burjua inqilobining yakunlanishi va tarixiy ahamiyati", TEXT[8], [
        tf("Direktoriya besh kishidan iborat ijro hokimiyati edi.", "T", "1795-yilgi konstitutsiyaga ko'ra."),
        tf("1795-yilgi konstitutsiya umumiy saylov huquqini joriy qildi.", "F", "Aksincha, uni bekor qildi."),
        tf("1795-yilgi Parij qo'zg'oloni hokimiyatni ag'dardi.", "F", "Qo'zg'olon bostirildi."),
        tf("Napoleon Misrga 400 ta kema bilan borgan.", "N", "Kemalar soni matnda yo'q."),
        mcq("Davlat to'ntarishi qachon bo'ldi?", ["1799-yil 9-noyabrda", "1795-yil avgustda", "1798-yil iyulda", "1794-yil 27-iyulda"], "Direktoriya o'rnini Konsullik egalladi."),
        mcq("Konsullikda nechta konsul bor edi?", ["uchta", "beshta", "ikkita", "yettita"], "Uch konsuldan biri Napoleon edi."),
        mcq("Napoleon qaysi yurtdagi g'alabalari bilan mashhur bo'ldi?", ["Italiyadagi", "Angliyadagi", "Rossiyadagi", "Ispaniyadagi"], "Italiya yurishi unga katta shuhrat keltirdi."),
        mcq("Termidor nima?", ["inqilob taqvimidagi oy nomi", "Parijdagi qal'a", "harbiy unvon", "parlament palatasi"], "Robespyer shu oyda ag'darilgan."),
    ], terms=[("Direktoriya", "1795–1799-yillardagi besh kishilik ijro hokimiyati"), ("Konsul", "1799-yildan ijro hokimiyatining uch rahbaridan biri"), ("Konvent", "maxsus vakolatli vakillik organi"), ("Terror", "raqiblarni qo'rqitish va yo'q qilish siyosati")],
        dates=[("1795", "yangi konstitutsiya, Direktoriya"), ("1798", "Misr yurishi"), ("1799-yil 9-noyabr", "Napoleonning davlat to'ntarishi")],
        people=[("Napoleon Bonapart", "general, 1799-yildan konsul")]),
]
