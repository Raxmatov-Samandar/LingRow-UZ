"""6-sinf «Qadimgi dunyo tarixi» — II bo'lim, Qadimgi Misr (6–10-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    6: [
        "## Misr – Nil in'omi",
        "Afrikaning shimoli-sharqida oqadigan Nil daryosi sivilizatsiya vujudga kelishi uchun zamin yaratgan. Nilning uzunligi 6 ming kilometr. Uning quyi qismida kengligi 3 km dan 22 km gacha bo'lgan qora tuproqli serhosil vodiy cho'zilgan, shuning uchun aholi o'z yurtini \"Qora tuproq\" yoki \"Nil in'omi\" deb atagan. Qadimda vodiy papirus butalari chirmashib ketgan botqoqliklar bilan qoplangan, suvda timsohlar, quruqlikda yovvoyi hayvonlar, botqoqlarda zaharli ilonlar yashagan. Odamlar mil. avv. 4-mingyillik boshlarida Nil qirg'oqlarini o'zlashtirishga kirishgan.",
        "## Misrliklarning mashg'ulotlari",
        "Nil dalalarni suvga bostirib, mo'l oqqan yillari hosil ham barakali bo'lgan. Misrliklar bug'doy, arpa va poliz ekinlarini ekkan, kanopdan gazlama to'qigan; uzum, qovun, anor, xurmo, piyoz, bodring va loviya yetishtirgan. Avval urug' qo'lda sepilib, uni yerga singdirish uchun dala ustidan qoramol haydalgan; keyin omoch va hayvon kuchidan foydalanilgan. Misrliklar sigir, qo'y-echki boqqan, ho'kizlarni dala ishlariga solgan. Boshoqlar mis o'roq bilan o'rilib, ustidan hayvonlar haydab yanchilgan, don esa kemiruvchilardan saqlash uchun sopol xumlarda saqlangan.",
        "## Hunarmandchilikning rivojlanishi",
        "Misr hunarmandlarining 30 dan ortiq kasbi bo'lgan. Misgarlar misdan qurol quygan, kulollar idishlarni xumdonda pishirgan, quruvchilar saroy, ibodatxona va uylar qurgan. Oddiy misrliklarning uyi loy suvalgan papirus poyalaridan, zodagonlarniki xom g'ishtdan, fir'avn saroylari va ibodatxonalar esa toshdan qurilgan. Duradgorlar eshik-deraza, kemasozlar qamishdan qayiq va yog'ochdan kema yasagan; to'quvchi, tikuvchi va zargarlar ham bo'lgan.",
        "## Misr davlatining tashkil topishi",
        "Mil. avv. 4-mingyillik oxirida tarqoq manzilgohlar \"nom\" deb ataluvchi kichik davlatlarga birlashdi, ularni nomarxlar boshqargan. Qabila sardorlari asta-sekin podsholarga aylandi. Misrda ikki podsholik bo'lgan: Quyi (Shimoliy) va Yuqori (Janubiy) Misr. Mil. avv. 3000-yilda ular o'rtasidagi urushda Yuqori Misr hukmdori Menes g'alaba qozonib, birlashgan mamlakatning birinchi fir'avni bo'ldi va yangi poytaxt — Memfis shahrini qurdirdi. Keyinchalik nom hukmdorlari boyib, mamlakat yana mustaqil nomlarga parchalandi; qayta birlashgan Misrning poytaxti Fiva shahri bo'ldi.",
    ],
    7: [
        "## Qadimgi misrliklarning qo'shnilari",
        "Misr janubda Nubiya (Shimoliy Sudan) bilan chegaradosh edi. G'arbda, Liviya cho'lida ko'chmanchi chorvadorlar yashaydigan Liviya joylashgan. Quyi Misrdagi Memfis orqali o'tgan yo'l mis qazib olinadigan Sinay yarimoroliga olib borgan. Undan shimolda Falastin va Suriya bo'lib, ular mis, temir rudasi va boshqa qazilmalarga boy edi. Misrliklar bu yerlardan hunarmandlar yasagan nodir buyumlar va qimmatbaho toshlar olib kelgan.",
        "## Fir'avnlarning istilolari",
        "Qadimgi podsholik davrida Sinay yarimoroli bosib olinib, mahalliy qabilalar Misrga soliq to'lay boshladi. Fir'avnlar Nubiya va Liviyaga ham yurish qilib, shaharlarni talagan, asir, chorva va boylik olib ketgan. O'rta podsholik fir'avnlari Janubiy Falastin va Nubiya shimolini Misrga qo'shib oldi.",
        "Mil. avv. XVIII asr oxirida ko'chmanchi giksos qabilalari Quyi Misrni bosib olib, shahar va qishloqlarni taladi. Bu paytda mamlakat mayda nomlarga bo'lingan va ular giksoslarga soliq to'lardi; faqat Fiva hukmdorlari bo'ysunmadi. Yuqori Misrning barcha nomlari Fiva fir'avni atrofida birlashdi. Fir'avn Yaxmos bir necha jangda giksoslarni tor-mor etib, Misrdan haydab chiqardi va yangi sulolaga asos soldi — shu bilan Yangi podsholik davri boshlandi.",
        "Yangi podsholik fir'avnlari Nubiya va Old Osiyoga bosqinchilik yurishlari qildi. Tutmos II davrida Falastin, Finikiya va Suriyani istilo qilish boshlandi, Tutmos III esa yurishlarni davom ettirib, Old Osiyoda Misr hukmronligini o'rnatdi. Mil. avv. VII asrda Misr yana yagona davlatga birlashib, iqtisodiyot va madaniyat yuksaldi. Lekin mil. avv. 525-yilda fors shahanshohi Kir II ning o'g'li Kambiz II katta qo'shin bilan Misrni bosib oldi.",
    ],
    8: [
        "## Misrliklarning ma'budlari",
        "Qadimgi misrliklar uchun din kundalik hayotning ajralmas qismi edi. Ular ma'budlar mushuk, qo'y, ho'kiz, arslon yoki sigir qiyofasida odamlar orasida yashaydi, ularning bir necha joni bor — biri hayvon tanasida, boshqasi haykalida yashaydi, deb ishongan. Ibodatxona ruhoniylari — kohinlar ma'budlarni dindorlar keltirgan nazrlar bilan \"boqadi\", deb hisoblangan.",
        "Poytaxt Memfisning ma'budi Ptax edi: e'tiqodga ko'ra, u olamni yaratayotib har bir narsaning nomini odamga o'rgatgan. Uni asl qiyofasida ko'rib bo'lmaydi, deb hisoblangani uchun Ptaxning yerdagi qiyofasi Apis — peshonasi va belida oq qashqasi bor qora ho'kiz timsolida tasavvur qilingan.",
        "Quyosh ma'budi Amon-Ra fir'avnlarning bosh ilohi va homiysi hisoblangan. Dastlab ular ikki ma'bud bo'lgan — Fiva homiysi Amon va Quyosh ma'budi Ra, keyin yagona ma'budga birlashgan; Ra ibodatxonasi Geliopolda bo'lgan. Fir'avnlar Quyosh ma'budining o'g'illari deb hisoblangan va hamma ishni \"samoviy otasi\" amri bilan qiladi, deb ishonilgan. Xapi — Nil ma'budi, Misrdagi hayotning manbai va posboni, Osiris esa yerosti saltanati ma'budi bo'lgan.",
        "## Kohinlar va ibodatxonalar",
        "Kohinlar ma'budlar va odamlar o'rtasida vositachi hisoblangan. Misrliklar maxsus marosimlar o'tkazilmasa, ma'budlar yordam bermay qo'yadi, deb ishongan. Kohinlar marosimlarni bilgan, qurbonlik qilgan, kundalik hayotda ham ularsiz ish bitmagan. Ular Nil toshqini, urug' sepish va hosil yig'ish muddatlarini aniq bilgan. Har bir nomda ibodatxonalar bo'lgan, fir'avnlar ularga katta boylik va yerlar hadya qilgan — kohinlar nufuzining sabablaridan biri shu edi.",
    ],
    9: [
        "## \"Hamma narsa vaqtdan qo'rqadi, vaqt esa piramidalardan!\"",
        "Qadimgi va O'rta podsholiklar davrida qurilgan ulkan piramidalar fir'avnlarning maqbaralari bo'lgan. Ming yillar davomida ko'p shahar va davlatlar yo'qolib, saroy va ibodatxonalar xarobaga aylandi, piramidalar esa to'rt ming yildan ortiq vaqtdan beri deyarli o'zgarmay turibdi. Eng mashhurlari Memfis yaqinida uch fir'avn — Xufu, Xafra va Menkaura uchun qurilgan piramidalar bo'lib, ular jahonning yetti mo'jizasidan biri sanaladi va bugungacha saqlanib qolgan.",
        "Eng kattasi — yunonlar Xeops deb atagan Xufu piramidasi mil. avv. 2600-yil atrofida qurilgan, balandligi 147 metr bo'lgan. U har biri ikki tonnadan og'ir 2,5 million tosh blokdan iborat; toshlar shunchalik tekis taroshlanganki, oralaridagi yoriq 0,5 millimetrdan oshmaydi. Piramida ichida dahlizlar bilan tutashgan xonalar bor, ulardan birida fir'avnning mumiyolangan jasadi solingan toshtobut — sarkofag turgan. Devorlar fir'avnni himoya qilishi va narigi dunyoga o'tishida yordam berishi kerak bo'lgan duo va qarg'ish bitiklari bilan qoplangan.",
        "Piramidalarni sfinks — tanasi sherniki, boshi odamniki bo'lgan ulkan tosh haykal qo'riqlaydi; \"Sahro shohi\" deb ataluvchi bu haykalning balandligi 20 metr. Yangi podsholik davrida piramida qurish to'xtadi: fir'avnlar tog'larga o'yilgan tosh maqbaralarga — Shohlar vodiysiga dafn etila boshladi. Ularning eng mashhuri fir'avn Tutanxamon maqbarasi bo'lib, undagi ulkan boyliklar bizgacha yetib kelgan.",
        "## Mumiyolash",
        "Misrliklar inson o'lgach marhumlar saltanatiga ketib, u yerda yashashni davom ettiradi, deb ishongan. Uning taqdirini Osiris sudi hal qilgan: tarozining bir pallasiga marhumning yuragi, ikkinchisiga qush pati qo'yilgan. Pallalar tenglashsa, inson faqat ezgu ishlar qilgan bo'lib, narigi dunyoda yaxshi yashaydi; yurak og'ir kelsa, u ko'p yomonlik qilgan bo'lib, maxluqlarga yem bo'ladi.",
        "Osiris oldida munosib qiyofada turish uchun jasad mumiyolangan. Bu ish bilan kohin-tabiblar shug'ullangan va u qariyb 70 kun davom etgan: jasadga maxsus ishlov berilib, ko'p qavat mato bilan o'ralgan, qatlar orasiga omad keltiruvchi tumorlar qo'yilgan. Mumiyolash faqat boy-badavlat oilalarga nasib etgan.",
    ],
    10: [
        "## Yozuv",
        "Misr yozuvi insoniyatning ilk yozuvlaridan biri. Dastlab har bir so'z rasm bilan ifodalangan. Yozuv duo va marosimlarni qayd etish uchun ishlatilgani sababli \"muqaddas kalom\" yoki \"ma'budlar kalomi\" deb atalgan; yunonlar ularni \"iyerogliflar\", ya'ni \"muqaddas bitiklar\" deb nomlagan. Misr yozuvi 750 ta iyeroglifdan iborat bo'lib, har bir so'z bir necha ramz va timsolni ifodalagan. Uni o'rganish qiyin bo'lgani uchun savod hammaga ham nasib etmagan.",
        "Bitiklar maqbara devorlari va haykallarga o'yilgan, tosh va sopolga ham yozilgan. Asosan qamish qalam bilan papirusga — papirus poyasidan tayyorlangan qog'ozga yozilgan, siyoh o'rnida rangli mineral bo'yoqlar ishlatilgan. O'quvchilar sopol siniqlari yoki ohaktoshga yozib mashq qilgan. Husnixatni egallagan xattotlar katta hurmat va imtiyozlarga ega bo'lgan.",
        "## Iyerogliflar sirining kashf etilishi",
        "1822-yilda fransuz olimi Jan-Fransua Shampolyon Misr matnlarini o'qishga muvaffaq bo'ldi. Bunga Qohira yaqinidagi Rozett shahri yonida topilgan tosh sabab bo'ldi: unda bir xil matn qadimgi misr va qadimgi yunon tillarida yozilgan edi. Yunoncha qismini o'qib, matnlarni solishtirgan olim har bir iyeroglif ma'nosini aniqlay oldi. Shundan keyin papirus, ibodatxona va piramida bitiklari \"tilga kirdi\". Rozett bitiktoshi bugun Londondagi Britaniya muzeyida saqlanadi.",
        "## Amaliy bilimlarning dunyoga kelishi",
        "Misrda bilimlar kundalik hayot ehtiyojidan tug'ilgan. Dehqonlar ekish va o'rim vaqtini yulduzlarga qarab aniqlagan — shunday qilib astronomiya paydo bo'ldi. Misrliklar yilni 365 kun deb belgilab, birinchi bo'lib taqvim tuzdi: yilni 30 kunlik 12 oyga bo'lib, qolgan 5 kunni bayram sifatida hisobga kiritmagan. Anhor qazish va bino qurishda maydonni o'lchash zarurati geometriyani — yer o'lchash ilmini yaratdi. Ular kasr va murakkab hisob-kitoblarni bilgan, shu asosda matematika rivojlangan.",
        "Mumiyolash tufayli misrliklar odam tanasining ichki tuzilishini yaxshi bilgan; giyoh damlamasi, ma'danli suv va tuz bilan davolagan, shaharlarda tabiblar tayyorlaydigan maktablar bo'lgan. Asosiy o'lchov birligi \"tirsak\" — tirsakdan barmoq uchigacha bo'lgan uzunlik edi. Qo'llar har xil bo'lgani uchun 52,5 sm ga teng \"podsho tirsagi\" joriy etilgan; bir tirsak yetti kaftga, bir kaft to'rt barmoqqa teng. Vaqt 24 bo'lmali idishdan iborat suv soati bilan o'lchangan: bir bo'lmadan ikkinchisiga oqib o'tgan suv bir soat hisoblangan.",
    ],
}

TOPICS = [
    topic(6, "Nil vodiysi va uning aholisi", TEXT[6], [
        tf("Misrliklar o'z yurtini \"Qora tuproq\" deb atagan.", "T", "Serhosil qora tuproq tufayli \"Qora tuproq\" yoki \"Nil in'omi\" deyilgan."),
        tf("Misrni birinchi bo'lib Quyi Misr hukmdori birlashtirgan.", "F", "Yuqori Misr hukmdori Menes g'olib chiqib birlashtirgan."),
        tf("Oddiy misrliklarning uylari loy suvalgan papirus poyalaridan qurilgan.", "T", "Zodagonlarniki xom g'ishtdan, saroylar toshdan qurilgan."),
        tf("Menes Memfisda 40 yil hukmronlik qilgan.", "N", "Menes hukmronligi muddati matnda aytilmagan."),
        mcq("Nil daryosining uzunligi qancha?", ["6 ming km", "3 ming km", "22 ming km", "1 ming km"], "Nil — 6 ming kilometr."),
        mcq("Birlashgan Misrning birinchi poytaxti qaysi shahar?", ["Memfis", "Fiva", "Geliopol", "Rozett"], "Menes yangi poytaxt — Memfisni qurdirgan."),
        mcq("Misrdagi kichik davlatlar — \"nom\"larni kim boshqargan?", ["Nomarxlar", "Kohinlar", "Fir'avnlar", "Xattotlar"], "Nomlarni nomarxlar boshqargan."),
        mcq("Misr qachon yagona davlatga birlashgan?", ["Mil. avv. 3000-yilda", "Mil. avv. 525-yilda", "Mil. avv. 2600-yilda", "Mil. avv. 1500-yilda"], "Mil. avv. 3000-yilda Menes Misrni birlashtirdi."),
    ], terms=[
        ("Nom", "Qadimgi Misrdagi kichik davlat (viloyat)"),
        ("Nomarx", "nom hukmdori"),
        ("Fir'avn", "Qadimgi Misr hukmdori"),
        ("Papirus", "Nil bo'yida o'sadigan o'simlik; undan qog'oz tayyorlangan"),
    ], dates=[
        ("Mil. avv. 4-mingyillik boshi", "odamlar Nil qirg'oqlarini o'zlashtira boshladi"),
        ("Mil. avv. 3000-yil", "Menes Misrni birlashtirdi"),
    ], people=[
        ("Menes", "Yuqori Misr hukmdori, birlashgan Misrning birinchi fir'avni"),
    ]),

    topic(7, "Qadimgi Misr va qo'shni davlatlar", TEXT[7], [
        tf("Misr janubda Nubiya bilan chegaradosh bo'lgan.", "T", "Nubiya — hozirgi Shimoliy Sudan."),
        tf("Giksoslar Yuqori Misrni bosib olgan.", "F", "Giksoslar Quyi Misrni bosib olgan; Fiva hukmdorlari bo'ysunmagan."),
        tf("Sinay yarimorolida mis qazib olingan.", "T", "Memfis orqali o'tgan yo'l mis koni bo'lgan Sinayga olib borgan."),
        tf("Kambiz II Misrni bosib olgach, poytaxtni Fivaga ko'chirgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Giksoslarni Misrdan haydab chiqargan fir'avn kim?", ["Yaxmos", "Tutmos III", "Menes", "Tutanxamon"], "Yaxmos giksoslarni tor-mor etib, Yangi podsholikni boshlagan."),
        mcq("Old Osiyoda Misr hukmronligini o'rnatgan fir'avn kim?", ["Tutmos III", "Yaxmos", "Xufu", "Menes"], "Tutmos III yurishlarni davom ettirib, Old Osiyoda hukmronlik o'rnatgan."),
        mcq("Misrni mil. avv. 525-yilda kim bosib olgan?", ["Kambiz II", "Kir II", "Doro I", "Aleksandr"], "Kir II ning o'g'li Kambiz II."),
        mcq("Giksoslar Misrga qachon hujum qilgan?", ["Mil. avv. XVIII asr oxirida", "Mil. avv. VII asrda", "Mil. avv. 3000-yilda", "Mil. avv. VI asrda"], "Mil. avv. XVIII asr oxirida."),
    ], dates=[
        ("Mil. avv. XVIII asr oxiri", "giksoslar Quyi Misrni bosib oldi"),
        ("Mil. avv. VII asr", "Misr yana birlashdi"),
        ("Mil. avv. 525-yil", "Kambiz II Misrni bosib oldi"),
    ], people=[
        ("Yaxmos", "giksoslarni haydagan fir'avn, Yangi podsholik asoschisi"),
        ("Tutmos III", "Old Osiyoda Misr hukmronligini o'rnatgan fir'avn"),
        ("Kambiz II", "fors shohi, Kir II ning o'g'li, Misrni bosib olgan"),
    ], terms=[
        ("Giksoslar", "Misrga bostirib kirgan ko'chmanchi qabilalar"),
    ]),

    topic(8, "Qadimgi Misrda din", TEXT[8], [
        tf("Misrliklar ma'budlar hayvon qiyofasida yashaydi deb ishongan.", "T", "Mushuk, qo'y, ho'kiz, arslon, sigir qiyofasida."),
        tf("Apis — Quyosh ma'budining yerdagi qiyofasi.", "F", "Apis — Memfis ma'budi Ptaxning yerdagi qiyofasi."),
        tf("Kohinlar Nil toshqini vaqtini aniq bilgan.", "T", "Ular toshqin, ekish va o'rim muddatlarini bilgan."),
        tf("Har bir fir'avn o'z nomida yangi ma'bud o'ylab topgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Fir'avnlarning bosh ilohi va homiysi kim bo'lgan?", ["Amon-Ra", "Ptax", "Xapi", "Apis"], "Quyosh ma'budi Amon-Ra."),
        mcq("Yerosti saltanati ma'budi kim?", ["Osiris", "Xapi", "Ptax", "Ra"], "Osiris — yerosti (marhumlar) saltanati ma'budi."),
        mcq("Nil ma'budi qanday atalgan?", ["Xapi", "Amon", "Osiris", "Apis"], "Xapi — Nil ma'budi, hayot manbai."),
        mcq("Ma'budlar va odamlar o'rtasida kim vositachi hisoblangan?", ["Kohinlar", "Nomarxlar", "Xattotlar", "Jangchilar"], "Kohinlar vositachi bo'lgan."),
    ], terms=[
        ("Ma'bud", "xudo, iloh"),
        ("Kohin", "ibodatxona ruhoniysi"),
        ("Apis", "qora ho'kiz timsolidagi Ptaxning yerdagi qiyofasi"),
    ], people=[
        ("Amon-Ra", "Quyosh ma'budi, fir'avnlar homiysi"),
        ("Ptax", "Memfis ma'budi"),
        ("Osiris", "yerosti saltanati ma'budi"),
        ("Xapi", "Nil ma'budi"),
    ]),

    topic(9, "Piramidalar va daxmalar", TEXT[9], [
        tf("Piramidalar fir'avnlarning maqbaralari bo'lgan.", "T", "Ular Qadimgi va O'rta podsholiklarda fir'avnlar uchun qurilgan."),
        tf("Xufu piramidasining balandligi 20 metr bo'lgan.", "F", "Xufu piramidasi 147 metr; 20 metr — sfinks balandligi."),
        tf("Yangi podsholik davrida fir'avnlar tog'lardagi tosh maqbaralarga dafn etilgan.", "T", "Piramida qurish to'xtab, Shohlar vodiysidagi maqbaralar qurilgan."),
        tf("Xufu piramidasini qurishda 100 ming ishchi qatnashgan.", "N", "Ishchilar soni matnda aytilmagan."),
        mcq("Xufu piramidasi taxminan qachon qurilgan?", ["Mil. avv. 2600-yil atrofida", "Mil. avv. 3000-yilda", "Mil. avv. 525-yilda", "Mil. avv. 1500-yilda"], "Mil. avv. 2600-yil atrofida."),
        mcq("Mumiyolash odatda qancha davom etgan?", ["Qariyb 70 kun", "Bir hafta", "Bir yil", "3 kun"], "Qariyb 70 kun."),
        mcq("Osiris sudida tarozining ikkinchi pallasiga nima qo'yilgan?", ["Qush pati", "Oltin", "Tosh", "Non"], "Bir pallada yurak, ikkinchisida qush pati."),
        mcq("Sfinks qanday haykal?", ["Tanasi sherniki, boshi odamniki", "Tanasi odamniki, boshi sherniki", "Ho'kiz qiyofasidagi haykal", "Qush qiyofasidagi haykal"], "Sfinks — sher tanali, odam boshli haykal."),
    ], terms=[
        ("Piramida", "Misr fir'avnlarining ulkan maqbarasi"),
        ("Sarkofag", "mumiyo solinadigan toshtobut"),
        ("Sfinks", "sher tanali, odam boshli haykal"),
        ("Mumiyolash", "jasadni uzoq saqlash uchun maxsus ishlov berish"),
    ], dates=[
        ("Mil. avv. 2600-yil atrofi", "Xufu (Xeops) piramidasi qurildi"),
    ], people=[
        ("Xufu (Xeops)", "eng katta piramida qurilgan fir'avn"),
        ("Tutanxamon", "maqbarasi boyliklari bilan mashhur fir'avn"),
    ]),

    topic(10, "Qadimgi Misr madaniyati", TEXT[10], [
        tf("\"Iyeroglif\" so'zi \"muqaddas bitik\" degan ma'noni bildiradi.", "T", "Yunonlar Misr yozuvini shunday atagan."),
        tf("Misr yozuvi 33 ta harfdan iborat bo'lgan.", "F", "Misr yozuvi 750 ta iyeroglifdan iborat bo'lgan."),
        tf("Rozett bitiktoshi Londondagi Britaniya muzeyida saqlanadi.", "T", "Shunday."),
        tf("Shampolyon Misr tilini Qohira universitetida o'rgangan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Misr iyerogliflarini birinchi bo'lib kim o'qigan?", ["Jan-Fransua Shampolyon", "Gerodot", "Strabon", "Arrian"], "Fransuz olimi Shampolyon 1822-yilda."),
        mcq("\"Podsho tirsagi\" necha santimetrga teng?", ["52,5 sm", "30 sm", "100 sm", "24 sm"], "Podsho tirsagi — 52,5 sm."),
        mcq("Misr taqvimida bir oy necha kun bo'lgan?", ["30 kun", "28 kun", "31 kun", "24 kun"], "12 oy × 30 kun + 5 bayram kuni."),
        mcq("Yer yuzasini o'lchash ehtiyojidan qaysi fan paydo bo'lgan?", ["Geometriya", "Astronomiya", "Tibbiyot", "Tarix"], "Geometriya — yer o'lchash ilmi."),
    ], terms=[
        ("Iyeroglif", "\"muqaddas bitik\", Misr yozuvidagi belgi"),
        ("Astronomiya", "yulduzlar haqidagi fan"),
        ("Geometriya", "yer yuzasini o'lchash ilmi"),
        ("Tirsak", "Misrdagi asosiy uzunlik o'lchovi"),
    ], dates=[
        ("1822-yil", "Shampolyon Misr iyerogliflarini o'qidi"),
    ], people=[
        ("Jan-Fransua Shampolyon", "Misr yozuvini o'qigan fransuz olimi"),
    ]),
]
