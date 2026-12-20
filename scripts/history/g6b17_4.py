"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — II bo'lim, 16–20-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Shaxmatning ajdodi (chaturanga) va nol belgisi milodiy asrlarda paydo bo'lgan; darslikda ular mil. avv. I ming yillik mavzusida berilgan.
- Sholi Xitoyning o'zida (Yantszi vodiysida) madaniylashtirilgan, Hindistondan keltirilmagan.
- Sin Shixuandi mil. avv. 246-yilda Sin podshosi bo'lgan, Xitoyni esa 221-yilda birlashtirgan.
- Maqbaradagi sopol askarlar soni 6 mingdan ortiq (taxminan 8 ming).
- Xitoy zilzila asbobi zilzilani oldindan aytmagan, uning bo'lganini va yo'nalishini ko'rsatgan.
- Zardushtning yashagan vaqti bahsli; «Avesto»ning 21 kitobli nusxasi uzoq vaqt davomida to'plangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    16: [
        "## Hind davlatlari",
        "Miloddan avvalgi VII–VI asrlarda Hindistonda Magadha va Koshala kabi davlatlar bor edi. Miloddan avvalgi 327-yilda Makedoniyalik Aleksandr Panjobga bostirib kirdi. Aholi qattiq qarshilik ko'rsatdi. Charchagan qo'shin ortga qaytdi.",
        "## Maurya davlati",
        "Sarkarda Chandragupta bosqinchilarning qolgan qo'shinini haydadi. U Shimoliy Hindistonni birlashtirib, Maurya davlatini tuzdi. Poytaxti Pataliputra edi. Bu davlat miloddan avvalgi III asrda podsho Ashoka davrida eng kuchaydi.",
        "## Budda ta'limoti",
        "Rivoyatga ko'ra, shahzoda Siddhartha Gautama saroyda g'amsiz yashagan. Bir kuni u keksa, kasal va o'lgan odamni ko'rib, hayot haqida o'yga tolgan. U saroyni tashlab ketdi va haqiqatni izladi. Uni Budda, ya'ni \"uyg'ongan\" deb atashdi. Budda istaklar azob keltiradi deb o'rgatdi. Uning izdoshlari yolg'on gapirmaslik, boylik to'plamaslik va jonzotni o'ldirmaslikka chaqirdi.",
        "## Fan",
        "Hindlar hisobda o'nlik tizimdan foydalandi. Keyingi asrlarda ular nol belgisini ham kiritdi. Bugungi raqamlarimiz Hindistondan chiqqan. Ular dunyoga arab tilidagi kitoblar orqali tarqalgani uchun \"arab raqamlari\" deyiladi. Shaxmatning ajdodi ham Hindistonda yaratilgan.",
        "## Adabiyot",
        "\"Mahabharata\" va \"Ramayana\" — hindlarning buyuk dostonlari. Ular sanskrit tilida yozilgan va hozir ham sevib o'qiladi. Hindlar birinchi bo'lib shakarqamishdan shakar olishni ham o'rgangan.",
    ],
    17: [
        "## Ikki buyuk daryo",
        "Xitoy sivilizatsiyasi Xuanxe va Yantszi daryolari bo'yida boshlangan. Rivoyatlarga ko'ra, ilk davlatni Sya sulolasi boshqargan. Keyin Shan qabilasi boshlig'i hokimiyatni olib, yangi davlat tuzdi. Shan davrida yozuv va bronza buyumlar yasash rivojlangan.",
        "## Chjou davlati",
        "Qo'shni chjou qabilasi Shanni yengdi va katta davlat tuzdi. Uning hukmdorlari o'zini \"Osmon o'g'li\" deb atagan. Davlat esa \"Osmon ostidagi yurt\" deyilgan. Shu bilan ular hokimiyatni osmon bergan deb ko'rsatmoqchi bo'lgan.",
        "## Dehqonchilik",
        "Xitoyda dehqonchilik eng hurmatli ish edi. Shimolda tariq va bug'doy, janubda sholi ekilgan. Sholi uchun dalalar suvga to'ldirilgan. Aholi choy ham yetishtirgan. Uning barglari avval dori sifatida ishlatilgan.",
        "## Ipak siri",
        "Xitoyliklar tut bargi bilan ipak qurtini boqqan. Qurt o'zini ingichka tola bilan o'rab, pilla hosil qiladi. Shu toladan yengil va chiroyli shoyi to'qilgan. Xitoy ipak sirini boshqalarga uzoq vaqt oshkor qilmagan. Shu sababli ipak juda qimmat turgan.",
        "## Parchalanish",
        "Miloddan avvalgi VIII–VII asrlarda podsho hokimiyati kuchsizlandi. Viloyat hokimlari mustaqil bo'lib oldi. Bu vaqt \"ko'p podsholiklar\" davri deb ataladi. Ular bir-biri bilan ikki yuz yildan ortiq urushdi. Oxirida Sin davlati hammadan kuchli chiqdi va yagona Xitoyni tuzdi.",
    ],
    18: [
        "## Birinchi imperator",
        "Miloddan avvalgi 246-yilda Sin davlati taxtiga yosh podsho chiqdi. U raqiblarini birin-ketin yengib, 221-yilda Xitoyni birlashtirdi. Shundan keyin Sin Shixuandi, ya'ni \"Sinning birinchi hukmdori\" degan nom oldi. Mamlakatni 36 viloyatga bo'ldi va ularga noiblar qo'ydi.",
        "## Maqbara",
        "Imperator hali tirikligida o'ziga ulkan maqbara qurdirgan. Unda yuz minglab odam ishlagan. Yonidan minglab sopol askar haykallari topildi. Ular hukmdorni \"qo'riqlashi\" kerak edi.",
        "## Buyuk Xitoy devori",
        "Shimoldan ko'chmanchi xunnlar hujum qilib turgan. Himoya uchun eski devorlar birlashtirilib, mustahkamlandi. Devor balandligi 6–10 metr, uzunligi minglab kilometr edi. Dehqonlar bu yerda majburan ishlagan, ko'pi halok bo'lgan. Devor asrlar davomida yana uzaytirildi va qayta tiklandi.",
        "## Xalq qo'zg'olonlari",
        "Miloddan avvalgi 206-yilda Lyu Ban boshchiligidagi qo'zg'olon Sin davlatini ag'dardi. Xan sulolasi boshlandi. U imperator U-Di davrida kuchaydi. Ammo soliqlar yana og'irlashdi. Avval \"qizil qoshlilar\", milodiy II asrda esa \"sariq ro'mollilar\" qo'zg'oldi. III asrda davlat uchga bo'lindi.",
        "## Ixtirolar",
        "Xitoyliklar iyeroglif yozuvini bambuk va shoyiga yozgan. Keyin arzon va qulay qog'ozni ixtiro qildi. Kompas janubni ko'rsatgan. Ular zilzila qaysi tomonda bo'lganini bildiradigan asbob ham yasagan.",
    ],
    19: [
        "## Qadimgi aholi",
        "Miloddan avvalgi VII–VI asrlarda yurtimizda bir necha xalq yashagan. So'g'diylar Zarafshon va Qashqadaryo vodiylarida, xorazmliklar Amudaryoning quyi qismida edi. Baqtriyaliklar Surxon vohasi va unga qo'shni yerlarda yashagan. Yunonlar bu yurtlarni So'g'diyona, Xorasmiya va Baqtriana deb atagan.",
        "## Ko'chmanchilar",
        "Cho'l va dashtlarda massagetlar va saklar mol boqqan. Ular ot, tuya va qo'y yetishtirgan. Saklarning bir guruhi uchli kigiz qalpoq kiygan. Chorvadorlar teri va junni don va mevaga almashtirgan.",
        "## Dehqonlar va hunarmandlar",
        "Vohalarda yer kanallar orqali sug'orilgan. Ustalar sifatli sopol idish, temir va bronza buyumlar yasagan. Savdo rivojlanib, shaharlar kattalashgan.",
        "## Ilk shaharlar",
        "Afrosiyob, Yerqo'rg'on, Uzunqir, Qiziltepa va Ko'zaliqir — eng qadimgi shaharlarimiz. Ularning yoshi 2700 yilga yaqin. Shahar qalin devor va burjlar bilan o'ralgan. Ichida hokim qal'asi, uylar va ustaxonalar bo'lgan. Devordagi tor teshiklardan dushmanga o'q otilgan.",
        "## Ilk davlatlar",
        "Qadimgi Baqtriya miloddan avvalgi VII asrga oid yirik davlat hisoblanadi. So'g'd va Marg'iyona uning ta'sirida bo'lgan. Yana bir davlat Xorazmda tuzilgan. U qo'shni yerlarni ham birlashtirgan. Xorazmliklar mohir quruvchi va zargar bo'lgan. Ko'zaliqir uning katta markazlaridan biri edi.",
    ],
    20: [
        "## Zardusht kim edi?",
        "Zardushtiylik — O'rta Osiyo va Eronda keng tarqalgan qadimgi din. Asoschisi Zardusht hisoblanadi. Yunonlar uni Zoroastr deb atagan. U miloddan avvalgi I ming yillik boshida yoki undan ham oldin yashagan. Rivoyatga ko'ra, 30 yoshida unga xudo Ahuramazda ko'rinib, ezgulikni tarqatishni buyurgan.",
        "## Asosiy g'oya",
        "Zardushtiylikka ko'ra, dunyoda yaxshilik va yomonlik kurashadi. Ahuramazda — yaxshilik xudosi, Ahriman — yovuzlik ruhi. Inson o'z yo'lini o'zi tanlaydi. Uning vazifasi uchta: ezgu fikr, ezgu so'z va ezgu amal. Yolg'on gapirish va va'dani buzish katta gunoh sanalgan.",
        "## \"Avesto\"",
        "Bu zardushtiylarning muqaddas kitobi. Dastlab kohinlar matnlarni yod olib, og'zaki o'rgatgan. Keyin ular yozib olindi va 21 kitobga jamlandi. Izohlari \"Zand\" deyiladi. Fransuz olimi Anketil Dyuperron \"Avesto\"ni Yevropa tiliga birinchi bo'lib tarjima qilgan.",
        "## Boshqa xudolar",
        "Mitra quyosh va yorug'lik xudosi edi. Anaxita suv va hosildorlik ilohasi hisoblangan. Olov, suv, yer va havo muqaddas edi. Marosimlar olov yonida o'tkazilgan.",
        "## Dafn odati",
        "Yer, suv va olovni bulg'amaslik kerak edi. Shuning uchun marhum darhol ko'milmagan va yoqilmagan. Jasad tepalikka qo'yilgan. Keyin tozalangan suyaklar ossuariy degan sopol quticha ichida saqlangan. Bunday qutichalar O'zbekistonda ko'p topilgan.",
    ],
}

TOPICS = [
    topic(16, "Miloddan avvalgi I ming yillikda Hindiston", TEXT[16], [
        tf("Maurya davlatini Chandragupta tuzgan.", "T", "Poytaxti Pataliputra edi."),
        tf("Budda boylik to'plashni buyurgan.", "F", "U istaklardan voz kechishga chaqirgan."),
        tf("Bugungi raqamlar Hindistondan kelib chiqqan.", "T", "Ular arab kitoblari orqali tarqalgan."),
        tf("\"Ramayana\" yunon tilida yozilgan.", "F", "U sanskrit tilida yozilgan."),
        mcq("Maurya davlati kim davrida eng kuchaygan?", ["Ashoka", "Aleksandr", "Doro I", "Budda"], "Miloddan avvalgi III asrda."),
        mcq("Buddaning asl ismi nima?", ["Siddhartha Gautama", "Chandragupta", "Ashoka", "Indra"], "U shahzoda bo'lgan."),
        mcq("Hindlar shakarni nimadan olgan?", ["Shakarqamishdan", "Lavlagidan", "Uzumdan", "Asaldan"], "Ular buni birinchi bo'lib o'rgangan."),
        mcq("Aleksandr Hindistonning qaysi o'lkasiga kirdi?", ["Panjobga", "Magadhaga", "Bengaliyaga", "Himolayga"], "Miloddan avvalgi 327-yilda."),
    ], terms=[
        ("Buddaviylik", "Budda ta'limotiga asoslangan din"),
        ("Sanskrit", "qadimgi hind adabiy tili"),
        ("O'nlik tizim", "o'nta raqamga asoslangan hisob tizimi"),
    ], dates=[
        ("mil. avv. 327-yil", "Aleksandrning Hindistonga yurishi"),
        ("mil. avv. III asr", "Ashoka hukmronligi"),
    ], people=[
        ("Chandragupta", "Maurya davlati asoschisi"),
        ("Budda", "buddaviylik asoschisi"),
        ("Ashoka", "Maurya podshosi"),
    ]),

    topic(17, "Qadimgi Xitoy sivilizatsiyalari", TEXT[17], [
        tf("Xitoy sivilizatsiyasi daryolar bo'yida boshlangan.", "T", "Xuanxe va Yantszi bo'yida."),
        tf("Ipak paxtadan olinadi.", "F", "U ipak qurti pillasidan olinadi."),
        tf("Chjou hukmdorlari o'zini \"Osmon o'g'li\" degan.", "T", "Hokimiyatni osmon bergan deb ko'rsatishgan."),
        tf("\"Ko'p podsholiklar\" davrida Xitoy yagona va tinch edi.", "F", "Bu o'zaro urushlar davri bo'lgan."),
        mcq("Ipak qurti nima bilan boqiladi?", ["Tut bargi", "Sholi", "Choy bargi", "Bug'doy"], "Shuning uchun tut ko'p ekilgan."),
        mcq("Rivoyatdagi ilk sulola qaysi?", ["Sya", "Shan", "Chjou", "Xan"], "Undan keyin Shan kelgan."),
        mcq("Urushlarda oxiri qaysi davlat yengdi?", ["Sin", "Shan", "Sya", "Maurya"], "U Xitoyni birlashtirdi."),
        mcq("Choy barglari avval nima sifatida ishlatilgan?", ["Dori", "Bo'yoq", "Yem", "Pul"], "Keyin u kundalik ichimlikka aylandi."),
    ], terms=[
        ("Pilla", "ipak qurti tolasidan hosil bo'lgan g'ilof"),
        ("Sulola", "bir oiladan chiqqan hukmdorlar"),
        ("Osmon o'g'li", "Xitoy hukmdorining unvoni"),
    ], dates=[
        ("mil. avv. III ming yillik oxiri", "rivoyatdagi Sya davlati"),
        ("mil. avv. II ming yillik", "Shan davlati"),
        ("mil. avv. VII–V asrlar", "ko'p podsholiklar davri"),
    ]),

    topic(18, "Miloddan avvalgi III – milodiy II asrlarda Xitoy", TEXT[18], [
        tf("Sin Shixuandi Xitoyni 36 viloyatga bo'lgan.", "T", "Har biriga noib qo'ygan."),
        tf("Buyuk devor dengiz qaroqchilaridan himoya uchun qurilgan.", "F", "U xunnlardan himoya qilgan."),
        tf("Qog'oz Xitoyda ixtiro qilingan.", "T", "Undan oldin bambuk va shoyiga yozishgan."),
        tf("Lyu Ban Sin sulolasini himoya qilgan.", "F", "U qo'zg'olon bilan Sin davlatini ag'dargan."),
        mcq("Sin Shixuandi maqbarasi yonidan nima topildi?", ["Sopol askarlar", "Piramida", "Sfinks", "Temir kema"], "Minglab haykal."),
        mcq("Xitoy kompasi qaysi tomonni ko'rsatgan?", ["Janubni", "Sharqni", "G'arbni", "Yuqorini"], "U qoshiqqa o'xshagan."),
        mcq("II asrdagi yirik qo'zg'olon nomi nima?", ["Sariq ro'mollilar", "Yashil to'nlilar", "Oq otlilar", "Qora qalpoqlar"], "Undan oldin \"qizil qoshlilar\" qo'zg'olgan."),
        mcq("Xitoy qachon birlashtirildi?", ["Mil. avv. 221-yil", "Mil. avv. 776-yil", "Milodiy 476-yil", "Mil. avv. 330-yil"], "Sin Shixuandi tomonidan."),
    ], terms=[
        ("Xunnlar", "Xitoyning shimolidagi ko'chmanchi qabilalar"),
        ("Noib", "hukmdor nomidan viloyatni boshqaruvchi"),
        ("Iyeroglif", "so'z yoki bo'g'inni bildiruvchi belgi"),
    ], dates=[
        ("mil. avv. 221-yil", "Xitoy birlashdi"),
        ("mil. avv. 206-yil", "Sin davlati ag'darildi"),
        ("milodiy III asr", "Xan davlati bo'linib ketdi"),
    ], people=[
        ("Sin Shixuandi", "Xitoyning birinchi imperatori"),
        ("Lyu Ban", "Xan sulolasi asoschisi"),
        ("U-Di", "Xan davlatining kuchli imperatori"),
    ]),

    topic(19, "O'zbekiston hududidagi ilk davlatlar", TEXT[19], [
        tf("Xorazm Amudaryoning quyi qismida joylashgan.", "T", "Yunonlar uni Xorasmiya degan."),
        tf("Massagetlar asosan sholi ekkan.", "F", "Ular ko'chmanchi chorvador edi."),
        tf("Qadimgi shaharlar devor bilan o'ralgan.", "T", "Devorlarda burjlar bor edi."),
        tf("Afrosiyob — hozirgi Xiva shahrining o'rni.", "F", "U Samarqandda joylashgan."),
        mcq("So'g'diylar qayerda yashagan?", ["Zarafshon va Qashqadaryo vodiylarida", "Orol bo'yida", "Pomirda", "Nil vodiysida"], "Yurtlari So'g'diyona deyilgan."),
        mcq("Ko'zaliqir qayerda?", ["Xorazmda", "Surxondaryoda", "Farg'onada", "Toshkentda"], "Qalin devorli qal'a."),
        mcq("Uchli qalpoq kiygan xalq qaysi?", ["Saklar", "Baqtriyaliklar", "So'g'diylar", "Yunonlar"], "Ularning bir guruhi shunday kiyingan."),
        mcq("So'g'd va Marg'iyona qaysi davlat ta'sirida edi?", ["Baqtriya", "Misr", "Bobil", "Xitoy"], "Miloddan avvalgi VII asrda."),
    ], terms=[
        ("Voha", "cho'ldagi suvli, obod joy"),
        ("Shinak", "devordagi o'q otiladigan tor teshik"),
        ("Massagetlar", "Amudaryo bo'yi va cho'llardagi ko'chmanchi qabilalar"),
    ], dates=[("mil. avv. VII–VI asrlar", "Baqtriya va Xorazm davlatlari, ilk shaharlar")]),

    topic(20, "Zardushtiylik", TEXT[20], [
        tf("\"Avesto\" — zardushtiylarning muqaddas kitobi.", "T", "Unga yozilgan izohlar \"Zand\" deyiladi."),
        tf("Ahriman yaxshilik xudosi hisoblangan.", "F", "U yovuzlik ruhi, Ahuramazda esa yaxshilik xudosi."),
        tf("Zardushtiylar olovni muqaddas bilgan.", "T", "Marosimlar olov yonida o'tgan."),
        tf("Marhumlarni olovda yoqish buyurilgan.", "F", "Olovni bulg'amaslik uchun bu taqiqlangan."),
        mcq("Ossuariy nima?", ["Suyak saqlanadigan sopol quticha", "Ibodat kiyimi", "Muqaddas daryo", "Olov idishi"], "O'zbekistonda ko'p topilgan."),
        mcq("Anaxita nimaning ilohasi?", ["Suv va hosildorlikning", "Urushning", "Savdoning", "O'limning"], "Mitra esa quyosh xudosi."),
        mcq("Zardushtiylikning uch asosiy talabi qaysi?", ["Ezgu fikr, so'z va amal", "Boylik, kuch, shon-shuhrat", "Ov, urush, savdo", "Sukut, uyqu, sayohat"], "Inson yaxshilikni tanlashi kerak."),
        mcq("Yunonlar Zardushtni qanday atagan?", ["Zoroastr", "Gerodot", "Zevs", "Strabon"], "Ular uni donishmand deb bilgan."),
    ], terms=[
        ("Ossuariy", "suyaklar saqlanadigan sopol quticha"),
        ("Zand", "\"Avesto\"ga yozilgan izoh"),
        ("Ahuramazda", "zardushtiylikdagi oliy xudo"),
    ], dates=[("mil. avv. I ming yillik", "zardushtiylik keng tarqaldi")],
       people=[
        ("Zardusht", "zardushtiylik asoschisi"),
        ("Anketil Dyuperron", "\"Avesto\" tarjimoni"),
    ]),
]
