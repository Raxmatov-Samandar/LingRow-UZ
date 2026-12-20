"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — II bo'lim, 11–15-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xammurapi birinchi qonun tuzgan hukmdor emas: Ur-Nammu qonunlari undan oldinroq. Qonunlar hamma uchun teng ham bo'lmagan — jazo odamning tabaqasiga bog'liq edi.
- Navuxodonosor II Misr qo'shinini yenggan, lekin Misrni o'z davlatiga qo'shib olmagan.
- Nineviya mil. avv. 612-yilda, Ossuriyaning so'nggi qo'shini 605-yilda yengilgan.
- Isroil va Yahudiya avval bitta podsholik bo'lib, keyin ikkiga bo'lingan (darslikda aksincha).
- Doro I ning «shoh yo'li» Suzadan Sardgacha borgan.
- Veda rivoyatida vayshilar Purushaning sonidan, shudralar tovonidan yaratilgan (darslikda «qovurg'asidan»).
- Hind vodiysi shaharlarining tugash sabablari hali bahsli.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    11: [
        "## Ikki daryo oralig'i",
        "Dajla va Frot orasidagi vodiyni yunonlar Mesopotamiya deb atagan. Bu \"daryolar oralig'i\" degani. Toshqinlar yerga unumdor loy olib kelgan. Miloddan avvalgi IV ming yillikda janubda shumerlar yashay boshladi. Shimoliy qismga akkadlar joylashdi.",
        "## Xo'jalik va savdo",
        "Bu yerda don va chorva mo'l edi, lekin yog'och, tosh va metall kam edi. Shuning uchun odamlar donni mis, qalay va qimmatbaho toshlarga almashtirgan. Savdoda kumush bo'laklari pul o'rnida ishlatilgan.",
        "## Shahar-davlatlar",
        "Uruk, Ur, Lagash va Umma alohida davlat edi. Har biri devor bilan o'ralgan. O'rtada zinapoyali baland ibodatxona — zikkurat turgan. Odamlar quyosh xudosi Shamash, suv xudosi Ea va iloha Ishtarga sig'ingan. Shumerlar loy taxtachaga uchli tayoqcha bilan yozgan. Bu yozuv mixxat deyiladi.",
        "## Gilgamish",
        "Uruk podshosi Gilgamish haqida mashhur doston bor. U do'sti Enkidu bilan yovuz maxluqlarni yengadi. Do'sti o'lgach, abadiy hayot gulini izlab topadi. Ammo gulni ilon o'g'irlab ketadi. Gilgamish odam ezgu ishlari bilan yashab qolishini tushunadi.",
        "## Sargon davlati",
        "Miloddan avvalgi III ming yillikning ikkinchi yarmida Akkad podshosi Sargon I shaharlarni birlashtirdi. U doimiy qo'shin tuzdi va yagona o'lchovlar joriy qildi. Keyinroq bu davlat qo'zg'olon va ko'chmanchilar hujumidan quladi.",
    ],
    12: [
        "## Xudolar darvozasi",
        "Bobil shahri Dajla va Frot bir-biriga yaqin keladigan joyda turgan. Savdogarlar kemalari shu yerda to'xtagan. Shahar nomi \"xudolar darvozasi\" degani. Miloddan avvalgi XVIII asrda podsho Xammurapi butun Mesopotamiyani birlashtirdi.",
        "## Xammurapi qonunlari",
        "Xammurapi qonunlarni toshga yozdirib, odamlar ko'radigan joyga qo'ydirdi. Jazolar juda qattiq edi. Uy qulab, egasi o'lsa, quruvchi o'limga hukm qilingan. Yong'inda o'g'rilik qilgan odam o'sha olovga tashlangan. Lekin jazo odamning boyligi va mavqeyiga ham bog'liq bo'lgan. Bu qadimgi dunyodagi eng mashhur qonunlar to'plamidir.",
        "## Yangi Bobil",
        "Xammurapidan keyin shaharni kassitlar bosib oldi. Miloddan avvalgi VII asrda Yangi Bobil podsholigi paydo bo'ldi. Podsho Navuxodonosor II Quddusni vayron qildi va ko'p yahudiyni asir oldi. U Bobilni kuchli qal'aga aylantirdi. Ishtar darvozasi rangli koshin va hayvon rasmlari bilan bezatildi.",
        "## Maktab va fan",
        "Boylarning bolalari maktabda mixxatni o'rgangan. Ular loy taxtachaga yozgan, keyin taxtacha pishirilgan. Kohinlar zikkurat tepasidan yulduzlarni kuzatgan. Ular quyosh va oy taqvimini tuzgan, dorilar ro'yxatini yozgan.",
        "## Bobilning qulashi",
        "Miloddan avvalgi 539-yilda shaharni forslar egalladi. Yangi Bobil podsholigi tugadi va Fors davlatiga qo'shildi. Ammo Bobil fani va yozuvi qo'shni xalqlarga uzoq vaqt ta'sir qildi.",
    ],
    13: [
        "## Ossuriya",
        "Ossuriya Dajla daryosining yuqori oqimida paydo bo'lgan. Poytaxti avval Oshshur, keyin Nineviya edi. Uning qo'shini deyarli har yili urushga chiqqan. Bosib olingan shaharlar vayron qilinib, aholisi haydab ketilgan. Podsho Oshshurbanapal Nineviyada loy taxtachalardan katta kutubxona yig'dirgan. Bobil va Midiya birlashib, miloddan avvalgi VII asr oxirida Ossuriyani tugatdi.",
        "## Xettlar",
        "Xettlar hozirgi Turkiya yerida yashagan, poytaxti Xattusa edi. Ular jangovar arava va temir qurollari bilan mashhur. Raqibi hozirgi Suriya yeridagi Mitanni davlati bo'lgan. Xett davlati \"dengiz xalqlari\" bosqini davrida quladi.",
        "## Urartu",
        "Urartu Kavkazortida, hozirgi Armaniston va Turkiya sharqida joylashgan. Poytaxti Tushpa edi. U miloddan avvalgi IX–VIII asrlarda kuchaydi, lekin Ossuriya bilan urushlarda zaiflashdi.",
        "## Finikiya",
        "Finikiyaliklar O'rtayer dengizi bo'yida, hozirgi Livan yerida yashagan. Ular mohir dengizchi va savdogar edi. Yirik shaharlari — Tir va Sidon. Ular 22 undosh harfdan iborat alifbo yaratdi. Yunonlar unga unli harflarni qo'shdi.",
        "## Isroil va Yahudiya",
        "Miloddan avvalgi XI asrda Falastinda Isroil podsholigi tuzildi. Keyin u Isroil va Yahudiyaga bo'lindi. Yahudiyani Bobil bosib oldi. Yahudiylarning muqaddas kitoblari keyinchalik Bibliyaga kirdi. Yunoncha bu so'z \"kitoblar\" degani.",
    ],
    14: [
        "## Eronning qadimgi xalqlari",
        "Eron yerlarida avval elamiylar va kassiylar yashagan. Elam davlatining poytaxti Suza edi. Keyin bu yerga midiyaliklar va forslar keldi. Podsho Kiaksar davrida Midiya kuchaydi va Bobil bilan birga Ossuriyani yengdi.",
        "## Kir II",
        "Miloddan avvalgi 558-yilda Ahamoniylar sulolasidan Kir II taxtga chiqdi. U forslarni birlashtirib, Midiyani bo'ysundirdi. Keyin Lidiya va Bobilni oldi. O'g'li Kambiz II Misrni ham qo'shib oldi. Shunday qilib, o'sha davrning eng katta davlati paydo bo'ldi.",
        "## Doro I islohotlari",
        "Doro I miloddan avvalgi 522-yilda shoh bo'ldi. U avval hamma yoqdagi qo'zg'olonlarni bostirdi. Davlatni satraplik degan viloyatlarga bo'ldi va ularga satraplar qo'ydi. \"Darik\" nomli oltin tanga zarb qildirdi. Savdo va choparlar uchun \"shoh yo'li\" qurildi. Uning yurishlari yunonlar bilan uzoq urushga sabab bo'ldi.",
        "## Madaniyat",
        "Persepol shahrida yuz ustunli zali bo'lgan hashamatli saroy qurilgan. Devorlarida shohga o'lpon keltirayotgan xalqlar tasvirlangan. Forslar mixxatda yozgan. Behistun qoyasiga Doro I ning g'alabalari o'yib yozilgan. Bu yozuvlarda O'rta Osiyo yurtlari ham bor.",
        "## Davlatning tugashi",
        "Ahamoniylar davlati ikki asrdan ko'proq yashadi. Makedoniyalik Aleksandr uning qo'shinini bir necha jangda yengdi. Miloddan avvalgi 330-yilda bu ulkan davlat quladi.",
    ],
    15: [
        "## Tabiati",
        "Qadimgi Hindiston Hind va Gang daryolari vodiylarida rivojlangan. Iqlimi issiq, yeri unumdor. Shimolda Himolay tog'lari sovuq shamol va dushmandan to'sib turgan. Gang bo'yida qalin o'rmonlar bo'lgan.",
        "## Moxenjodaro va Xarappa",
        "Miloddan avvalgi III ming yillikda Hind vodiysida yirik shaharlar paydo bo'ldi. Ularning eng mashhurlari — Moxenjodaro va Xarappa. Ko'chalari tekis chizilgan, uylari pishiq va xom g'ishtdan qurilgan. Aholi paxta va shakarqamish yetishtirgan, fillarni qo'lga o'rgatgan.",
        "## Shaharlarning tugashi",
        "Miloddan avvalgi XVIII asrga kelib bu shaharlar bo'shab qoldi. Olimlar buning sababini suv toshqinlari va iqlim o'zgarishi bilan bog'laydi. Bu masala hali to'liq hal bo'lmagan.",
        "## E'tiqod",
        "Hindlar quyosh, momaqaldiroq kabi tabiat kuchlariga sig'ingan. Momaqaldiroq xudosi Indra edi. Donolik xudosi Ganesha fil boshli qilib tasvirlanadi. Sigir muqaddas hisoblangan. Ular jon o'limdan keyin boshqa tanaga o'tadi deb ishongan.",
        "## Varnalar",
        "Jamiyat to'rtta varnaga bo'lingan. Braxmanlar — kohinlar, kshatriylar — jangchilar. Vayshilar dehqonchilik, hunarmandchilik va savdo bilan shug'ullangan. Shudralar esa xizmatkor edi. Rivoyatga ko'ra, har bir varna xudo tanasining alohida qismidan yaratilgan. Bola ota-onasining varnasida qolgan va undan chiqa olmagan. Turli varna vakillari turmush qura olmagan.",
    ],
}

TOPICS = [
    topic(11, "Mesopotamiya sivilizatsiyalari", TEXT[11], [
        tf("Mesopotamiya Dajla va Frot orasida joylashgan.", "T", "Nomi \"daryolar oralig'i\" degani."),
        tf("Shumerlar papirusga yozgan.", "F", "Ular loy taxtachaga mixxatda yozgan."),
        tf("Zikkurat — zinapoyali ibodatxona.", "T", "U xom g'ishtdan qurilgan."),
        tf("Mesopotamiyada yog'och va metall juda ko'p edi.", "F", "Ularni donga almashtirib olishgan."),
        mcq("Shaharlarni birlashtirgan Akkad podshosi kim?", ["Sargon I", "Gilgamish", "Xammurapi", "Enkidu"], "U doimiy qo'shin tuzgan."),
        mcq("Gilgamish qaysi shahar podshosi edi?", ["Uruk", "Ur", "Bobil", "Nineviya"], "U haqida doston yozilgan."),
        mcq("Dostonda abadiy hayot gulini kim olib ketadi?", ["Ilon", "Burgut", "Sher", "Enkidu"], "Gilgamish ko'lda cho'milayotganda."),
        mcq("Savdoda pul o'rnida nima ishlatilgan?", ["Kumush", "Qog'oz", "Chig'anoq", "Tuz"], "U tortib berilgan."),
    ], terms=[
        ("Mixxat", "loyga uchli tayoqcha bilan bosib yoziladigan yozuv"),
        ("Zikkurat", "zinapoyali baland ibodatxona"),
        ("Shahar-davlat", "atrofidagi yerlari bilan mustaqil shahar"),
    ], dates=[
        ("mil. avv. IV ming yillik", "shumer shaharlari va yozuvi"),
        ("mil. avv. III ming yillik 2-yarmi", "Sargon I davlati"),
    ], people=[
        ("Sargon I", "Akkad podshosi"),
        ("Gilgamish", "Uruk podshosi, doston qahramoni"),
    ]),

    topic(12, "Bobil podsholigi", TEXT[12], [
        tf("Xammurapi qonunlari toshga yozilgan.", "T", "Ular odamlar ko'radigan joyga qo'yilgan."),
        tf("Bobil so'zi \"xudolar darvozasi\" degani.", "T", "Shahar savdo markazi edi."),
        tf("Xammurapi davrida jazo hamma uchun bir xil edi.", "F", "Jazo odamning mavqeyiga bog'liq bo'lgan."),
        tf("Bobilni miloddan avvalgi 539-yilda misrliklar oldi.", "F", "Forslar oldi."),
        mcq("Quddusni vayron qilgan podsho kim?", ["Navuxodonosor II", "Xammurapi", "Sargon I", "Kir II"], "U Yangi Bobil podshosi."),
        mcq("Bobilning mashhur darvozasi kimga atalgan?", ["Ishtarga", "Amon-Raga", "Zevsga", "Osirisga"], "U rangli koshin bilan bezatilgan."),
        mcq("O'quvchilar nimaga yozgan?", ["Loy taxtachaga", "Qog'ozga", "Ipakka", "Teriga"], "Keyin taxtacha pishirilgan."),
        mcq("Xammurapi qachon yashagan?", ["Mil. avv. XVIII asrda", "Mil. avv. V asrda", "Milodiy I asrda", "Mil. avv. 30-asrda"], "U Mesopotamiyani birlashtirgan."),
    ], terms=[
        ("Kassitlar", "Bobilni egallagan tog'li qabilalar"),
        ("Koshin", "rangli sirlangan bezak g'isht yoki plitka"),
        ("Taqvim", "vaqtni yil, oy va kunlarga bo'lib hisoblash tizimi"),
    ], dates=[
        ("mil. avv. XVIII asr", "Xammurapi hukmronligi"),
        ("mil. avv. 539-yil", "forslar Bobilni egalladi"),
    ], people=[
        ("Xammurapi", "qonunlari bilan mashhur Bobil podshosi"),
        ("Navuxodonosor II", "Yangi Bobil podshosi"),
    ]),

    topic(13, "Old Osiyo davlatlari", TEXT[13], [
        tf("Oshshurbanapal Nineviyada kutubxona yig'dirgan.", "T", "U loy taxtachalardan iborat edi."),
        tf("Finikiya alifbosida unli harflar ko'p edi.", "F", "U 22 undosh harfdan iborat edi."),
        tf("Xettlar poytaxti Xattusa bo'lgan.", "T", "Hozirgi Turkiya yerida."),
        tf("Urartu Misrning janubida joylashgan.", "F", "U Kavkazortida joylashgan."),
        mcq("Alifboga unli harflarni kim qo'shdi?", ["Yunonlar", "Forslar", "Xettlar", "Misrliklar"], "Finikiya alifbosi asos bo'lgan."),
        mcq("Ossuriyani kimlar tugatdi?", ["Bobil va Midiya", "Misr va Nubiya", "Yunonlar", "Rimliklar"], "Miloddan avvalgi VII asr oxirida."),
        mcq("Tir va Sidon qaysi xalqning shaharlari?", ["Finikiyaliklarning", "Shumerlarning", "Hindlarning", "Urartlarning"], "Ular dengiz bo'yidagi savdo shaharlari."),
        mcq("Urartu poytaxti qaysi?", ["Tushpa", "Nineviya", "Suza", "Memfis"], "Miloddan avvalgi IX–VIII asrlarda kuchaygan."),
    ], terms=[
        ("Alifbo", "tovushlarni bildiruvchi harflar tizimi"),
        ("O'lpon", "bo'ysungan xalq to'laydigan soliq"),
        ("Bibliya", "yahudiy va xristianlarning muqaddas kitoblari to'plami"),
    ], dates=[
        ("mil. avv. XI asr", "Isroil podsholigi tuzildi"),
        ("mil. avv. 605-yil", "Ossuriyaning so'nggi qo'shini yengildi"),
    ], people=[("Oshshurbanapal", "kutubxona yig'dirgan Ossuriya podshosi")]),

    topic(14, "Ahamoniylar davlati", TEXT[14], [
        tf("Kir II Ahamoniylar sulolasidan edi.", "T", "U Midiya, Lidiya va Bobilni bo'ysundirgan."),
        tf("Satraplik — pul birligi.", "F", "Bu viloyat, pul esa darik edi."),
        tf("Persepolda hashamatli saroy qurilgan.", "T", "Yuz ustunli zali bo'lgan."),
        tf("Ahamoniylar davlatini rimliklar tugatgan.", "F", "Makedoniyalik Aleksandr tugatgan."),
        mcq("Doro I qaysi yili taxtga chiqdi?", ["Mil. avv. 522-yil", "Mil. avv. 330-yil", "Mil. avv. 605-yil", "Milodiy 100-yil"], "U qo'zg'olonlarni bostirgan."),
        mcq("\"Darik\" nima?", ["Oltin tanga", "Saroy", "Qo'shin", "Yozuv"], "Uni Doro I chiqargan."),
        mcq("Elam poytaxti qaysi?", ["Suza", "Persepol", "Bobil", "Ekbatana"], "U juda qadimgi shahar."),
        mcq("Doro I ning g'alabalari qayerda yozilgan?", ["Behistun qoyasida", "Rozetta toshida", "Ishtar darvozasida", "Sfinksda"], "Mixxatda o'yilgan."),
    ], terms=[
        ("Satraplik", "Fors davlatidagi viloyat"),
        ("Satrap", "viloyat hokimi"),
        ("Darik", "Doro I chiqargan oltin tanga"),
    ], dates=[
        ("mil. avv. 558-yil", "Kir II hukmronligi boshlandi"),
        ("mil. avv. 522-yil", "Doro I taxtga chiqdi"),
        ("mil. avv. 330-yil", "davlat quladi"),
    ], people=[
        ("Kir II", "Ahamoniylar davlati asoschisi"),
        ("Doro I", "islohotlar o'tkazgan shoh"),
        ("Kiaksar", "Midiya podshosi"),
    ]),

    topic(15, "Qadimgi Hindiston sivilizatsiyasi", TEXT[15], [
        tf("Moxenjodaro Hind daryosi vodiysida joylashgan.", "T", "Xarappa ham shu yerda."),
        tf("Shudralar jangchilar varnasi edi.", "F", "Jangchilar kshatriylar, shudralar xizmatkorlar edi."),
        tf("Hindlar sigirni muqaddas bilgan.", "T", "Uni o'ldirish taqiqlangan."),
        tf("Odam boyib, boshqa varnaga osongina o'ta olgan.", "F", "Varna tug'ilganda belgilangan va o'zgarmagan."),
        mcq("Kohinlar qaysi varnaga kirgan?", ["Braxmanlar", "Kshatriylar", "Vayshilar", "Shudralar"], "U eng yuqori varna."),
        mcq("Momaqaldiroq xudosi kim?", ["Indra", "Ganesha", "Ishtar", "Ptax"], "Ganesha donolik xudosi."),
        mcq("Hindistonni shimoldan qaysi tog'lar to'sgan?", ["Himolay", "Alp", "Boysun", "Kavkaz"], "Ular sovuq shamolni ham to'sgan."),
        mcq("Hind vodiysi aholisi nima yetishtirgan?", ["Paxta va shakarqamish", "Kartoshka", "Kofe", "Makkajo'xori"], "Ular fillarni ham qo'lga o'rgatgan."),
    ], terms=[
        ("Varna", "Qadimgi Hindistondagi ijtimoiy tabaqa"),
        ("Braxman", "hind kohini"),
        ("Kshatriy", "jangchi tabaqasi vakili"),
    ], dates=[
        ("mil. avv. III ming yillik", "Moxenjodaro va Xarappa shaharlari"),
        ("mil. avv. XVIII asr", "bu shaharlarning zavoli"),
    ]),
]
