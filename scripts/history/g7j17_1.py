"""7-sinf «Jahon tarixi» (2017) — I bob, 1–5-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Roland 778-yilda arablar emas, basklar hujumida halok bo'lgan.
- Buyuk Alfred 899-yilda vafot etgan (darslikda 900), daniyaliklar bilan sulh 878–886-yillarda — «taxminan 879».
- Qirol Artur obrazining asosi haqida olimlar bahslashadi: matnda «ehtimol» deb berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarning ilk davri"

TEXT = {
    1: [
        "## Buyuk ko'chishlar",
        "IV–VI asrlarda Yevropada ko'p xalqlar joyini o'zgartirdi. Bu davr \"Xalqlarning buyuk ko'chishi\" deb ataladi. Unga sabab ko'p edi: aholi ko'paydi, iqlim sovidi, sharqdan xunnlar bostirib keldi. German qabilalari yangi yer izlab, Rim imperiyasiga kira boshladi.",
        "## German qabilalari",
        "Franklar, gotlar, vandallar, burgundlar va langobardlar german qabilalari edi. Ular Reyn va Elba daryolari bo'yida yashagan. Rimliklar ularni \"varvarlar\" deb atagan. Ular haqida Sezar va Tatsit yozib qoldirgan.",
        "## Xo'jaligi",
        "Germanlar mol boqqan, ov va baliqchilik qilgan. Keyin o'rmonni kesib, dalalar ochgan. Avval yog'och so'qa, so'ng temir plug ishlatgan. Ular dalani ikkiga bo'lgan: biriga don ekkan, ikkinchisiga dam bergan. Bu ikki dalali almashlab ekish deyiladi. Shu usul hosilni oshirgan. Rimga qul, teri va kahrabo sotgan, undan vino va mato olgan.",
        "## Jamiyat",
        "Avval hamma ishni xalq yig'ini hal qilgan. IV asrda boylar va kambag'allar paydo bo'ldi. Zodagonlarning yo'lboshchisi konung deb atalgan. Urushdagi o'ljaning ko'pi sarkardaga tekkan. Shunday qilib, harbiy boshliqlar kuchaydi. Qabilalar katta ittifoqlarga birlashdi.",
        "## Rimning qulashi",
        "Zaif Rim bosqinlarni to'xtata olmadi. Og'ir hayotdan charchagan aholi ham ba'zan germanlar tomoniga o'tdi. V asr boshida vestgotlar Galliya va Ispaniyada davlat tuzdi. Vandallar Afrikada, angl-sakslar Britaniyada o'rnashdi. 476-yilda sarkarda Odoakr so'nggi imperator Romul Avgustulni taxtdan tushirdi. G'arbiy Rim imperiyasi tugadi. O'rta asrlar shu sanadan boshlanadi.",
    ],
    2: [
        "## Xlodvig davlati",
        "Franklar Reyn daryosining quyi oqimida yashagan. Ularga merovinglar urug'idan Xlodvig boshchilik qildi. 486-yilda u Galliyadagi Rim noibini yengib, Franklar davlatiga asos soldi. Keyinchalik bu yurt Fransiya deb atala boshladi.",
        "## Xristianlikni qabul qilish",
        "Xlodvig xristianlikni Rim cherkovidan qabul qildi. Ko'p franklar buni yoqtirmadi, lekin qiroldan qo'rqdi. Bu foydali qaror edi. Galliyadagi yepiskoplar va rimliklar qirolni qo'llay boshladi. Franklar va mahalliy aholi asta-sekin bitta xalqqa aylandi.",
        "## Boshqaruv",
        "Mamlakat viloyatlarga bo'lindi. Ularni qirol tayinlagan graflar boshqargan. Graf soliq yig'gan, sud qilgan va qo'shin to'plagan. Xalq yig'inlari esa o'z kuchini yo'qotdi. Qirol muhim ishlarni o'zi hal qila boshladi.",
        "## Feodallar va qaram dehqonlar",
        "Qirol jangchilariga xizmati uchun yer bergan. Bunday yer benefitsiy deyilgan. Yer bergan odam senyor, olgan odam vassal deb atalgan. Meros qoladigan va sotiladigan yer allod edi. Qurg'oqchilik va soliqlardan qashshoqlashgan dehqonlar yerini yo'qotdi. Ular katta yer egasiga qaram bo'lib qoldi. Shunday qilib, feodallar va qaram dehqonlar paydo bo'ldi.",
        "## \"Sali haqiqati\"",
        "Xlodvig eski odatlarni yozib chiqishni buyurdi. Bu qonunlar to'plami \"Sali haqiqati\" deb nomlandi. Unda jinoyatlar uchun jarimalar ko'rsatilgan. Qirol o'ziga foydali odatlarni qoldirgan. Bu kitob franklar hayotini o'rganish uchun juda muhim manba. Undan ularning xo'jaligi, oilasi va odatlarini bilib olamiz.",
    ],
    3: [
        "## Buyuk Karl",
        "Karl 768–814-yillarda hukmronlik qildi. U ko'p yurishlar qilib, katta davlat tuzgani uchun \"Buyuk\" deb atalgan. Uning ismidan \"korol\", ya'ni qirol so'zi kelib chiqqan.",
        "## Yurishlari",
        "773-yilda Karl Italiyadagi langobardlarga qarshi urush boshladi va ularning yerini qo'shib oldi. 778-yilda Ispaniyaga yurishi muvaffaqiyatsiz chiqdi. Qaytishda graf Roland halok bo'ldi. Xalq u haqda \"Roland haqida qo'shiq\" dostonini yaratgan. Sakslar bilan urush esa 772–804-yillarda davom etdi. Karl ularni majburan xristian qildi.",
        "## Imperator toji",
        "800-yilda Rimda papa Lev III ga qarshi isyon ko'tarildi. Karl isyonni bostirib, papani qutqardi. Buning uchun papa uning boshiga imperator tojini kiydirdi. G'arbda yana imperiya paydo bo'ldi. Karl o'zini Rim imperatorlarining vorisi deb bildi.",
        "## Boshqaruv va maorif",
        "Karl mamlakatni graflar yordamida boshqargan. Maxsus vakillar graflarning ishini tekshirgan. Poytaxti Axen shahri edi. U maktablar ochdi va olimlarni saroyga yig'di. Karlning o'zi ham o'qish-yozishni o'rganishga harakat qilgan.",
        "## Imperiyaning bo'linishi",
        "Imperiyada turli xalqlar yashagan. Ularni faqat Karlning kuchi birlashtirib turgan. U o'lgach, nevaralari taxt talashdi. 843-yilda Verden shahrida davlat uchga bo'lindi. Shu yerlarda keyin Fransiya, Germaniya va Italiya paydo bo'ldi. Feodallar kuchaydi, qirollar esa zaiflashdi. Yevropada siyosiy tarqoqlik davri boshlandi.",
    ],
    4: [
        "## Angl-sakslar bosqini",
        "V asr boshida Rim qo'shini Britaniyadan chiqib ketdi. Orolda keltlar, ya'ni brittlar yashagan. Tez orada dengiz ortidan angllar, sakslar va yutlar bostirib keldi. Ular shaharlarni vayron qildi. Ko'p brittlar qochib, Galliyaning shimoli-g'arbiga o'tdi. O'sha joy Bretan deb ataldi.",
        "## Qirol Artur",
        "Brittlarni Amvrosiy Avrelian degan sarkarda birlashtirdi. U bosqinni yarim asrcha to'xtatib turdi. Ehtimol, qirol Artur haqidagi afsonalar shu kurash xotirasidan tug'ilgan. Keyin yozuvchilar Artur va uning ritsarlari haqida ko'p asar yaratgan.",
        "## Angliyaning paydo bo'lishi",
        "Angl-sakslar orolda yettita qirollik tuzdi. Vaqt o'tib ular bitta xalqqa birlashdi. Ularning tili ingliz tili, yurti Angliya deb ataldi. Keltlar esa Shotlandiya, Uels va Irlandiyada saqlanib qoldi.",
        "## Normannlar hujumi",
        "IX asrda Daniya va Norvegiyadan normannlar, ya'ni vikinglar kela boshladi. Ular tez kemalarda suzib, monastir va shaharlarni talagan. 842-yilda Londonni yoqishdi. Keyin orolning katta qismini egallashdi.",
        "## Buyuk Alfred",
        "Uesseks qiroli Alfred (871–899) daniyaliklarni yengdi. Sulhga ko'ra, janub Alfredga, shimol daniyaliklarga qoldi. Alfred yangi qo'shin tuzdi: besh qishloqi bitta jangchini boqqan va qurollantirgan. U qal'alar va kemalar ham qurdirdi. Qonunlar yozildi, yurt tarixi haqida solnoma boshlandi. Alfredning vorislari X asrda butun Angliyani birlashtirdi. XI asr boshida esa uni Daniya qiroli bosib oldi.",
    ],
    5: [
        "## Germaniya qirolligi",
        "Karl imperiyasi bo'lingach, sharqiy qismdan Germaniya paydo bo'ldi. 919-yilda zodagonlar Saksoniya gersogi Genrix I ni qirol qilib sayladi. U vengerlar bilan vaqtincha sulh tuzdi va tayyorgarlik ko'rdi.",
        "## Burglar",
        "Genrix burg degan qal'alar qurdirdi. Har to'qqiz dehqondan biri burgga ko'chgan va jangchi bo'lgan. Qolgan sakkiztasi uni boqqan. Yig'in va bayramlar ham burgda o'tkazilgan. Shu tariqa mudofaa kuchaydi.",
        "## Lex jangi",
        "O'g'li Otton I (936–973) og'ir qurolli ritsarlar otliq qo'shinini tuzdi. 955-yilda Lex daryosi bo'yida u vengerlarni yengdi. Ular Germaniyaga boshqa hujum qilmadi. Bu g'alaba Ottonni Yevropadagi eng kuchli qirolga aylantirdi.",
        "## Yangi imperiya",
        "962-yilda Otton Rimga bordi. Papa unga imperator tojini kiydirdi. Shunday qilib, Muqaddas Rim imperiyasi tuzildi. Unga Germaniya va Shimoliy Italiya kirgan. Imperatorlar o'zini qadimgi Rimning davomchisi deb bilgan. Italiya shaharlari esa ularga to'liq bo'ysunmagan. Imperiya 1806-yilgacha yashadi.",
        "## Cherkovga tayanish",
        "Gersoglar ko'pincha imperatorga itoat qilmasdi. Shuning uchun Otton yepiskop va abbatlarga tayandi. Ularga yer va huquqlar berdi. Yepiskoplarni imperatorning o'zi tayinlagan. Ba'zan hatto papani ham almashtirgan. Bu imperatorni kuchaytirdi. Lekin keyin papalar bunga qarshi chiqdi va ular orasida uzoq kurash boshlandi. Otton III Rimni poytaxt qilmoqchi bo'ldi, ammo bu orzu amalga oshmadi.",
    ],
}

TOPICS = [
    topic(1, "German qabilalari va Rim imperiyasi", TEXT[1], [
        tf("G'arbiy Rim imperiyasi 476-yilda quladi.", "T", "Odoakr so'nggi imperatorni ag'dardi."),
        tf("Germanlar yozma tarixini o'zlari Sezarga yozdirgan.", "F", "Ular haqida rimliklar — Sezar va Tatsit yozgan."),
        tf("Buyuk ko'chishga xunnlar hujumi ham sabab bo'lgan.", "T", "Iqlim sovishi va yer yetishmasligi ham ta'sir qilgan."),
        tf("Franklar slavyan qabilasi edi.", "F", "Ular german qabilasi."),
        mcq("Konung kim?", ["Zodagonlar yo'lboshchisi", "Qul", "Kohin", "Savdogar"], "Uning mavqei asta-sekin kuchaygan."),
        mcq("Ikki dalali ekishda ikkinchi dala nima bo'lgan?", ["Dam olgan", "Suv bosgan", "Sotilgan", "Qurilgan"], "Yer kuchini tiklagan."),
        mcq("Vandallar qayerda davlat tuzdi?", ["Shimoliy Afrikada", "Britaniyada", "Galliyada", "Skandinaviyada"], "V asrda."),
        mcq("Rimliklar qo'shni xalqlarni qanday atagan?", ["Varvarlar", "Vassallar", "Senyorlar", "Romeylar"], "Madaniyati past deb bilishgan."),
    ], terms=[
        ("Varvar", "rimliklar boshqa xalqlarga bergan nom"),
        ("Konung", "german qabilalari yo'lboshchisi"),
        ("Plug", "yerni chuqur haydaydigan temir asbob"),
    ], dates=[
        ("IV–VI asrlar", "Xalqlarning buyuk ko'chishi"),
        ("476-yil", "G'arbiy Rim imperiyasining qulashi"),
    ], people=[
        ("Odoakr", "so'nggi imperatorni ag'dargan sarkarda"),
        ("Romul Avgustul", "G'arbiy Rimning oxirgi imperatori"),
    ]),

    topic(2, "Franklar davlatining tashkil topishi", TEXT[2], [
        tf("Franklar davlatiga Xlodvig asos solgan.", "T", "486-yilda."),
        tf("Vassal yerni bergan odam.", "F", "Yerni senyor beradi, vassal oladi."),
        tf("\"Sali haqiqati\" qonunlar to'plami.", "T", "Franklar odatlari yozilgan."),
        tf("Xlodvig xristianlikni taqiqlagan.", "F", "U o'zi xristian bo'lgan."),
        mcq("Graf nima ish qilgan?", ["Viloyatni boshqargan", "Faqat she'r yozgan", "Papani saylagan", "Kema yasagan"], "Soliq, sud va qo'shin unga bog'liq edi."),
        mcq("Benefitsiy nima?", ["Xizmat uchun berilgan yer", "Jarima", "Cherkov bayrami", "Qurol"], "Sharqda unga iqto o'xshaydi."),
        mcq("Xlodvig qaysi sulolaga mansub?", ["Merovinglar", "Karolinglar", "Kapetinglar", "Piastlar"], "Franklarning birinchi sulolasi."),
        mcq("Xristianlikning Xlodvigga foydasi nima?", ["Yepiskoplar va rimliklar uni qo'lladi", "Soliq yo'qoldi", "Urushlar tugadi", "U papa bo'ldi"], "Hokimiyati kuchaydi."),
    ], terms=[
        ("Senyor", "vassali bor yirik yer egasi"),
        ("Vassal", "senyorga xizmat qiluvchi feodal"),
        ("Allod", "meros qoladigan, sotiladigan yer"),
        ("Benefitsiy", "harbiy xizmat uchun berilgan yer"),
    ], dates=[("486-yil", "Franklar davlati tuzildi")], people=[("Xlodvig", "franklar qiroli")]),

    topic(3, "Franklar imperiyasi", TEXT[3], [
        tf("Karl 800-yilda imperator bo'ldi.", "T", "Tojni papa Lev III kiydirdi."),
        tf("Sakslar Karlga urushsiz taslim bo'ldi.", "F", "Urush 30 yildan ortiq davom etdi."),
        tf("\"Korol\" so'zi Karl ismidan kelib chiqqan.", "T", "Qirol degan ma'noni bildiradi."),
        tf("Karl imperiyasi hozirgacha saqlangan.", "F", "843-yilda uchga bo'lingan."),
        mcq("Imperiya qaysi shaharda bo'lindi?", ["Verdenda", "Rimda", "Axenda", "Parijda"], "843-yilgi shartnoma."),
        mcq("Roland kim?", ["Dostonda kuylangan graf", "Rim papasi", "Langobard qiroli", "Rohib tarixchi"], "U 778-yilda halok bo'lgan."),
        mcq("Karl 773-yilda kimga qarshi yurdi?", ["Langobardlarga", "Vikinglarga", "Vizantiyaga", "Vengerlarga"], "Italiyada."),
        mcq("Imperiya nega parchalandi?", ["Xalqlari turlicha, vorislari taxt talashdi", "Zilzila bo'ldi", "Arablar bosib oldi", "Papa taqiqladi"], "Uni Karlning kuchi ushlab turgan."),
    ], terms=[
        ("Imperiya", "ko'p xalqlarni birlashtirgan yirik davlat"),
        ("Siyosiy tarqoqlik", "davlatning mayda bo'laklarga ajralishi"),
    ], dates=[
        ("768–814-yillar", "Buyuk Karl hukmronligi"),
        ("800-yil", "Karl imperator bo'ldi"),
        ("843-yil", "Verden bo'linishi"),
    ], people=[
        ("Buyuk Karl", "Franklar imperatori"),
        ("Lev III", "Karlga toj kiydirgan papa"),
    ]),

    topic(4, "Britaniyadan Angliyaga", TEXT[4], [
        tf("Angl-sakslar yettita qirollik tuzgan.", "T", "Keyin ular birlashdi."),
        tf("Brittlar vikinglarning boshqa nomi.", "F", "Brittlar — kelt xalqi."),
        tf("Alfred daniyaliklarni yengdi.", "T", "U Uesseks qiroli edi."),
        tf("Bretan Britaniyaning sharqida joylashgan.", "F", "U Fransiyaning shimoli-g'arbida."),
        mcq("Alfredning yangi qo'shini qanday tuzildi?", ["Besh kishi bitta jangchini ta'minladi", "Yollanma arablardan", "Faqat qullardan", "Hamma askar bo'ldi"], "Jangchi doim mashq qilgan."),
        mcq("Vikinglar Londonni qachon yoqdi?", ["842-yil", "486-yil", "955-yil", "1066-yil"], "Talonchilik hujumi edi."),
        mcq("Afsonaviy himoyachi qirol kim?", ["Artur", "Otton", "Karl", "Meshko"], "Uning ritsarlari haqida ko'p asar bor."),
        mcq("Keltlar qayerda saqlanib qoldi?", ["Irlandiya va Shotlandiyada", "Daniyada", "Londonda", "Italiyada"], "Uelsda ham."),
    ], terms=[
        ("Viking (normann)", "Skandinaviyadan kelgan dengiz jangchisi"),
        ("Drujina", "ko'ngilli jangchilar bo'linmasi"),
        ("Solnoma", "voqealar yilma-yil yozilgan kitob"),
    ], dates=[
        ("V asr", "angl-sakslar bosqini"),
        ("871–899-yillar", "Buyuk Alfred hukmronligi"),
    ], people=[
        ("Amvrosiy Avrelian", "brittlar sarkardasi"),
        ("Buyuk Alfred", "Uesseks qiroli"),
    ]),

    topic(5, "Muqaddas Rim imperiyasi", TEXT[5], [
        tf("Otton I 962-yilda imperator bo'ldi.", "T", "Tojni Rimda kiydi."),
        tf("Lex jangida vengerlar yengdi.", "F", "Otton I yengdi."),
        tf("Imperator yepiskoplarni o'zi tayinlagan.", "T", "Ularga tayanib boshqargan."),
        tf("Muqaddas Rim imperiyasi 100 yil yashagan.", "F", "U 1806-yilgacha yashagan."),
        mcq("Burg nima?", ["Qal'a", "Kema", "Soliq", "Cherkov"], "Vengerlardan himoya uchun."),
        mcq("Genrix I qachon qirol bo'ldi?", ["919-yil", "843-yil", "962-yil", "1000-yil"], "Uni zodagonlar saylagan."),
        mcq("Imperiyaga qaysi yerlar kirgan?", ["Germaniya va Shimoliy Italiya", "Angliya va Daniya", "Ispaniya va Misr", "Polsha va Rus"], "Italiya shaharlari to'liq bo'ysunmagan."),
        mcq("Otton nega cherkovga tayandi?", ["Gersoglar unga itoat qilmagani uchun", "Qo'shini yo'q edi", "U rohib edi", "Papa buyurgani uchun"], "Yepiskoplar sodiq xizmat qilgan."),
    ], terms=[
        ("Gersog", "yirik viloyat hukmdori"),
        ("Yepiskop", "yuqori martabali ruhoniy"),
        ("Ritsar", "og'ir qurolli otliq jangchi"),
    ], dates=[
        ("919-yil", "Genrix I qirol bo'ldi"),
        ("955-yil", "Lex jangi"),
        ("962–1806-yillar", "Muqaddas Rim imperiyasi"),
    ], people=[
        ("Genrix I", "Germaniya qiroli"),
        ("Otton I", "Muqaddas Rim imperiyasi asoschisi"),
    ]),
]
