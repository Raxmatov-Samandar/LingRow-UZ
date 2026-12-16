"""7-sinf «Jahon tarixi» (2022) — 17, 18-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikda Imomiddin Zangiy "Malikshohning ishonchli vakili" deyilgan — u Malikshoh lashkarboshisining o'g'li;
matnda "saljuqiylar amiri" deb berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. O'rta asr xalqlarining ijtimoiy-iqtisodiy va madaniy hayotidagi o'zgarishlar"

TEXT = {
    17: [
        "## Xristianlikning tarqalishi",
        "Xristian dini Yevropada IV asrdan keng tarqala boshladi va shu davrdan german qabilalari orasiga ham kirib bordi. V asr oxirida Franklar qiroli Xlodvig xristianlikni qabul qildi. Angliya va Irlandiya monastirlaridan chiqqan g'ayratli rohiblar Yevropaning chekka burchaklarigacha borib, aholini yangi dinga o'tkazgan. X asr oxirida Kiyev Rusi va Bolgariya Vizantiyadan xristianlikning pravoslav yo'nalishini qabul qildi.",
        "## Cherkovning bo'linishi",
        "Rim imperiyasining G'arbiy va Sharqiy qismlarga ajralishi cherkovni ham bo'lib yubordi. 756-yilda frank qiroli ko'magida Italiyada Rim papalari davlati — Papa viloyati tuzildi. Vizantiya cherkovi esa davlatga bo'ysunuvchi, Konstantinopol patriarxi boshqaradigan tashkilotga aylandi. Bolgarlarni o'z ta'siriga olish uchun raqobat cherkovning rasman ikkiga bo'linishiga olib keldi: 1054-yildan g'arbiy katolik (\"jahon\") va sharqiy pravoslav (\"chin e'tiqod\") cherkovlari alohida faoliyat yuritadi. G'arbda ibodat lotin tilida, sharqda yunon tilida olib borilgan. Katolik cherkovi barcha ruhoniylarga uylanishni taqiqlagan (selebat), pravoslavlarda esa faqat rohiblar oila qurmagan.",
        "## Cherkov va davlat",
        "Cherkov yirik yer egasiga aylandi: ekinzorlarning uchdan bir qismi ibodatxona va monastirlar qo'lida bo'lib, bu yerlar davlat soliqlaridan ozod edi va ularda yuz minglab qaram dehqonlar ishlagan. Cherkov aholidan ushr — hosilning o'ndan birini undirgan, cho'qintirish, nikoh va dafn marosimlari uchun ham pul olgan; daromadning ancha qismi Rim papasi xazinasiga yuborilgan. Katolik cherkovi indulgensiya — gunohlar kechirilgani haqidagi pullik yorliqlar sotib ham boyigan. Cherkov siyosat va iqtisodga aralashgan, sud vazifasini ham bajargan; uning eng og'ir jazosi interdikt — mamlakatda ibodat va marosimlarni vaqtincha taqiqlash edi. Papa Innokentiy III (1198–1216) davrida katolik cherkovi qudrati cho'qqiga chiqdi: papa \"Oy nurini Quyoshdan olganidek, qirol hokimiyati jilosini papalikdan oladi\" deb hisoblagan va interdikt orqali german, fransuz va ingliz hukmdorlarini tavba qildirgan.",
        "## Yeretiklar va inkvizitsiya",
        "Cherkov ta'limotiga qarshi chiqqanlar yeretiklar deb atalgan. O'zlarini \"sof xristianlar\" deb hisoblagan bu kishilar cherkov boyligi va hashamatli marosimlarni qoralab, cherkov havoriylar kabi kambag'al va sodda bo'lishi kerak, har kim Xudoga ruhoniysiz murojaat qila oladi, deb ta'kidlagan. Ularga ko'plab shaharliklar, dehqonlar va hatto ritsarlar ergashgan. Ularga qarshi papalik cherkov sudi — inkvizitsiya (\"qidiruv\") tuzdi, u ayniqsa papa Grigoriy IX (1227–1241) davrida avj oldi. Inkvizitorlar shaharlarga borib, aholini so'roq qilgan; ikki guvoh yeretik deb ko'rsatgan kishi zindonga tashlanib, qiynoqqa solingan. O'z ixtiyori bilan tavba qilganlarga yengilroq jazo berilgan, qolganlar umrbod qamoq yoki gulxanda yoqishga hukm qilingan. Ommaviy yoqish autodafe (\"din ishi\") deb atalgan. Inkvizitsiya ayniqsa Ispaniyada keng tus olgan.",
    ],
    18: [
        "## Sabablar va boshlanishi",
        "Salib yurishlari — G'arbiy Yevropa feodallarining 1096–1270-yillarda Yaqin Sharqqa uyushtirgan bosqinchilik urushlari. XI asr oxirida Kichik Osiyo saljuqiylar qo'lida edi, Quddus esa besh asrga yaqin musulmonlar tasarrufida bo'lgan; musulmon hukmdorlarning o'zaro urushlari xristian ziyoratchilari yo'lini xavfli qilgan. Vizantiya imperatori G'arbdan yordam so'radi. 1095-yilda papa Urban II Fransiyaning Klermon shahrida \"Iso qabri\"ni ozod qilishga chaqirib, qatnashchilarning gunohlari kechirilishini va'da qildi, Falastinni \"sut va asal oqadigan\" boy o'lka deb ta'rifladi. Yig'ilganlar kiyimlariga matodan xoch (salib) tikib oldi — shundan \"salibchilar\" nomi kelib chiqdi. Cherkov dehqonlarning qarzlaridan kechish va oilalarini himoya qilishni ham e'lon qildi.",
        "## Qatnashchilarning maqsadlari",
        "Yurishlarda ritsarlar bilan birga oddiy odamlar, hatto ayollar va bolalar ham qatnashgan. Dehqonlar og'ir hayotdan qutulib, Sharqda yer va baxt topishni orzu qilgan. Ritsarlarning ko'pchiligi kambag'al oilalardan edi: mayorat tartibiga ko'ra meros katta o'g'ilga o'tgani uchun kichik o'g'illar shon-shuhrat va boylik izlagan. Gersog, graf va qirollar yangi yerlar, savdogarlar Sharq mollari bilan savdo qilib boyishni ko'zlagan. Moddiy manfaat diniy ishonch bilan qorishib ketgan edi.",
        "## Birinchi salib yurishi",
        "1096-yil kuzidan Konstantinopolga to'plangan fransuz, italyan va nemis ritsarlaridan imperator Aleksey I vassallik qasamyodini olib, ularni Kichik Osiyoga o'tkazdi. 1099-yilgacha davom etgan yurish natijasida salibchilar Suriya va Falastinda o'z davlatlarini tuzdi, ularning asosiysi Quddus qirolligi edi. Quddus olinganda birgina masjidda 10 ming musulmon qirildi, yahudiylar sinagogada yoqib yuborildi. Salibchilar mahalliy dehqonlarni qaramlikka tushirib, hosilning uchdan birini soliq qilib olgan, bu esa nafrat va qo'zg'olonlarni keltirib chiqargan.",
        "## Diniy-ritsarlik ordenlari",
        "Falastinda yarim harbiy, yarim rohiblik birlashmalari — diniy-ritsarlik ordenlari tuzildi; ularning asosiy ishi urush, salibchilar mulkini himoya qilish va isyonlarni bostirish edi. Birinchisi gospitalyerlar (ioanniylar) ordeni bo'lib, keyinchalik Rodosga, so'ng Maltaga ko'chgan; ular qizil matoda oq xoch kiygan. Ziyoratchilarni himoya qilish uchun tuzilgan tampliyerlar (oq matoda qizil xoch) sudxo'rlik bilan ham shug'ullanib, mashhur boylikka ega bo'lgan. Uchinchisi — a'zolari asosan nemislar bo'lgan Tevton (Nemis) ordeni (oq matoda qora xoch).",
        "## Ikkinchi va uchinchi yurishlar",
        "XII asrda musulmon amirliklari birlasha boshladi. Saljuqiylar amiri Imomiddin Zangiy Mosul va Halab oralig'ini egalladi, o'g'li Nuriddin Zangiy 1146-yildan salibchilarga qarshi urushni davom ettirdi. 1147–1149-yillardagi ikkinchi salib yurishi Fransiya va Germaniya qirollari qatnashganiga qaramay muvaffaqiyatsiz tugadi: nemislar Kichik Osiyoda tor-mor etildi, fransuzlar Damashqni ololmadi. 1155-yilda Nuriddin Damashqni olib, Suriyani birlashtirdi, 1169-yilda Shirkuh va uning jiyani Salohiddin boshchiligida Misrni egalladi. Salohiddin Misrda Ayyubiylar davlatini tuzib, 1187-yilda Quddusni qaytarib oldi. Bunga javoban uyushtirilgan uchinchi salib yurishi (1189–1192) german imperatori, Fransiya va Angliya qirollari qatnashganiga qaramay maqsadiga erishmadi.",
        "## To'rtinchi yurish va bolalar yurishi",
        "Papa Innokentiy III tashabbusi bilan boshlangan to'rtinchi salib yurishida (1202–1204) salibchilar Venetsiyaga kemalar uchun 85 ming kumush marka to'lashi kerak edi. Pulning taxminan uchdan birini to'lay olmagan salibchilar Venetsiyaning savdodagi raqibi — Vizantiyaga qarshi burildi; bahona taxtdan ag'darilgan Isaak II Angelni qayta o'tqazish edi. Konstantinopol tarixda ilk bor dushman qo'liga o'tdi va uning o'rnida Lotin imperiyasi tuzildi, ammo u yunonlar qarshiligi tufayli tez orada mayda knyazliklarga bo'linib ketdi. 1212-yilda fransuz cho'pon bolasi Stefan bolalarni salib yurishiga chaqirdi va minglab bolalar Marselga keldi. Ularni kemalarga o'tqazgan ikki savdogar Misrga olib borib, qul qilib sotib yubordi; keyinchalik imperator Fridrix II ularni qatl ettirgan.",
        "## Yakuni va oqibatlari",
        "Oxirgi, sakkizinchi salib yurishini 1269–1270-yillarda Fransiya qiroli Lyudovik IX uyushtirdi. Tez orada salibchilarning Sharqdagi mulklari musulmonlarga qaytdi. Yurishlar to'xtashiga Yevropadagi o'zgarishlar sabab bo'ldi: dehqonchilik va hunarmandchilik o'sdi, yersizlar shaharlarga ketdi, kuchaygan qirollar ritsarlarni o'z xizmatiga oldi, papalar esa siyosiy mavqeini yo'qotdi. Salib yurishlari Sharqda kuchli xristian davlati tuzish maqsadiga erishmadi, yuz minglab odamlar halok bo'ldi. Biroq yevropaliklar Sharq madaniyati bilan tanishdi: limon, o'rik, sholi, grechixa, tarvuz, shakarqamish, arbalet, temirni toblash, shamol tegirmoni, aloqa kaptarlari va issiq hammomdan foydalanishni o'zlashtirdi.",
    ],
}

TOPICS = [
    topic(17, "O'rta asrlarda xristian olamida sodir bo'lgan o'zgarishlar", TEXT[17], [
        tf("Xristian cherkovi 1054-yilda rasman katolik va pravoslav cherkovlariga bo'lindi.", "T", "O'shandan beri ular alohida faoliyat yuritadi."),
        tf("Pravoslav cherkovida barcha ruhoniylarga uylanish taqiqlangan.", "F", "Bu katolik cherkovida (selebat); pravoslavlarda faqat rohiblar oila qurmagan."),
        tf("Interdikt — mamlakatda ibodat va marosimlarni vaqtincha taqiqlash.", "T", "Cherkovning eng og'ir jazosi."),
        tf("Inkvizitsiya Vizantiyada tuzilgan.", "F", "Uni Rim papaligi tuzgan, ayniqsa Ispaniyada keng tus olgan."),
        mcq("Katolik cherkovi qudrati qaysi papa davrida cho'qqiga chiqdi?", ["Innokentiy III", "Grigoriy IX", "Urban II", "Leo III"], "Innokentiy III (1198–1216)."),
        mcq("Ushr solig'i hosilning qancha qismi bo'lgan?", ["O'ndan biri", "Uchdan biri", "Yarmi", "Beshdan biri"], "Ushr — hosilning 1/10 qismi."),
        mcq("Papa viloyati qaysi yili tashkil topgan?", ["756-yil", "800-yil", "1054-yil", "476-yil"], "Frank qiroli ko'magida 756-yilda."),
        mcq("Yeretiklarni gulxanda yoqish qanday atalgan?", ["Autodafe", "Indulgensiya", "Interdikt", "Selebat"], "Autodafe — \"din ishi\"."),
    ], terms=[
        ("Katolik", "\"jahon\" — g'arbiy cherkov"),
        ("Pravoslav", "\"chin e'tiqod\" — sharqiy cherkov"),
        ("Indulgensiya", "gunohlar kechirilgani haqidagi pullik yorliq"),
        ("Interdikt", "ibodat va marosimlarni vaqtincha taqiqlash jazosi"),
        ("Yeretik", "cherkov ta'limotiga qarshi chiqqan kishi"),
        ("Inkvizitsiya", "yeretiklarni qidirib jazolovchi cherkov sudi"),
    ], dates=[
        ("756-yil", "Papa viloyati tuzildi"),
        ("1054-yil", "cherkovning bo'linishi"),
        ("1198–1216-yillar", "papa Innokentiy III"),
        ("1227–1241-yillar", "papa Grigoriy IX, inkvizitsiya avj oldi"),
    ], people=[
        ("Xlodvig", "xristianlikni qabul qilgan frank qiroli"),
        ("Innokentiy III", "qudratli Rim papasi"),
        ("Grigoriy IX", "inkvizitsiyani kuchaytirgan papa"),
    ]),

    topic(18, "Salib yurishlari", TEXT[18], [
        tf("Salib yurishlari 1096–1270-yillarda bo'lib o'tgan.", "T", "Birinchisidan sakkizinchisigacha."),
        tf("To'rtinchi salib yurishida salibchilar Quddusni qaytarib oldi.", "F", "Ular Konstantinopolni egallab, Lotin imperiyasini tuzgan."),
        tf("Salohiddin Ayyubiy 1187-yilda Quddusni salibchilardan tortib oldi.", "T", "Bu uchinchi salib yurishiga sabab bo'ldi."),
        tf("Bolalar salib yurishi Quddusni ozod qilish bilan tugagan.", "F", "Bolalar Misrda qul qilib sotilgan."),
        mcq("Salib yurishiga chaqiriq qaysi shaharda yangradi?", ["Klermon", "Rim", "Venetsiya", "Marsel"], "1095-yilda papa Urban II Klermonda nutq so'zlagan."),
        mcq("Birinchi salib yurishidan keyin tuzilgan salibchilarning asosiy davlati qaysi?", ["Quddus qirolligi", "Lotin imperiyasi", "Edessa grafligi", "Antioxiya knyazligi"], "Quddus qirolligi."),
        mcq("Qaysi orden a'zolari asosan nemislardan iborat bo'lgan?", ["Tevton ordeni", "Tampliyerlar", "Gospitalyerlar", "Ioanniylar"], "Tevton (Nemis) ordeni."),
        mcq("Sakkizinchi, so'nggi salib yurishini kim uyushtirgan?", ["Lyudovik IX", "Fridrix II", "Aleksey I", "Urban II"], "Fransiya qiroli Lyudovik IX, 1269–1270."),
    ], terms=[
        ("Salib yurishlari", "G'arbiy Yevropa feodallarining Yaqin Sharqqa urushlari"),
        ("Mayorat", "meros faqat katta o'g'ilga o'tish tartibi"),
        ("Diniy-ritsarlik ordeni", "yarim harbiy, yarim rohiblik birlashmasi"),
        ("Lotin imperiyasi", "salibchilar Vizantiya o'rnida tuzgan davlat"),
    ], dates=[
        ("1095-yil", "Urban II ning Klermondagi chaqirig'i"),
        ("1096–1099-yillar", "birinchi salib yurishi"),
        ("1147–1149-yillar", "ikkinchi salib yurishi"),
        ("1187-yil", "Salohiddin Quddusni oldi"),
        ("1189–1192-yillar", "uchinchi salib yurishi"),
        ("1202–1204-yillar", "to'rtinchi salib yurishi"),
        ("1212-yil", "bolalar salib yurishi"),
        ("1269–1270-yillar", "sakkizinchi salib yurishi"),
    ], people=[
        ("Urban II", "salib yurishiga chaqirgan papa"),
        ("Aleksey I", "Vizantiya imperatori"),
        ("Nuriddin Zangiy", "Suriyani birlashtirgan hukmdor"),
        ("Salohiddin Ayyubiy", "Ayyubiylar davlati asoschisi, Quddusni qaytargan"),
        ("Lyudovik IX", "so'nggi salib yurishini uyushtirgan qirol"),
    ]),
]
