"""9-sinf «O'zbekiston tarixi» (2024, yangi nashr) — III bob, 17–20-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xiva Arab Muhammadxon davrida, ya'ni XVII asr boshida poytaxt bo'lgan (20-§ da «XVIII asr» deb xato yozilgan).
- Ichan qal'a devori perimetri «6250 m» deyilgan — bu Dishan qal'aga yaqin son; Ichan qal'a uchun berilmadi.
- 1511-yilgi Elbarsxon va 1740-yilda Nodirshohdan yengilgan Elbarsxon — ikki xil shaxs (izoh qo'shildi).
"""
from helpers import mcq, tf, topic

CHAPTER = "Qo'ng'irotlar boshqaruvi"

TEXT = {
    17: [
        "## Xiva xonligining tuzilishi",
        "1505-yilda Shayboniyxon Xorazmni egalladi, 1510-yildan u safaviylar qo'liga o'tdi. 1511-yilda Vazir shahrining qozisi Umar Shayx boshchiligida qo'zg'olon ko'tarilib, eroniy noiblar quvildi. Xorazmliklar Shaybon avlodidan Elbarsxonni taxtga taklif qilishdi. Shu tariqa ikkinchi o'zbek davlati — Xiva xonligi va arabshohiylar sulolasi paydo bo'ldi.",
        "## Buxoro bilan kurash",
        "Ubaydullaxon Xorazmni bosib oldi, lekin 1538-yilda Dinmuhammad sulton uni ozod qildi. 1593-yilda Abdullaxon II butun Xorazmni bo'ysundirdi, uning vafotidan so'ng arabshohiylar taxtni qaytarib oldi. 1740-yilgi Nodirshoh bosqinidan keyin esa xonlar tez-tez almashadigan bo'ldi.",
        "## Qo'ng'irotlar",
        "Otaliq mansabidagi qo'ng'irot yetakchisi Muhammad Amin inoq raqiblarini yengib, 1770-yilda hokimiyatni o'z qo'liga oldi. Shundan qo'ng'irotlar sulolasi davri boshlandi.",
        "## Boshqaruv",
        "Arabshohiylarda taxt suloladagi eng yoshi ulug' sultonga o'tgan, shaharlar xon qarindoshlariga mulk qilib berilgan. Abulg'ozixon aholini to'rt to'pga bo'ldi: uyg'ur-nayman, qiyot-qo'ng'irot, nukus-mang'it, qang'li-qipchoq.",
        "## Muhammad Rahimxon I islohoti",
        "Muhammad Rahimxon I davlat lavozimlarini 360 tadan 100 taga qisqartirdi, quyi hududlarda masjid jamoalarini joriy etdi. Xiva xonligida bosh vazir mehtar deb atalgan, qushbegi soliq va qo'shin ta'minotiga javob bergan. Oliy va Kichik Kengash bo'lgan. Bekliklarni hokimlar boshqargan, ammo o'lim jazosini faqat xon tayinlagan.",
    ],
    18: [
        "## Aloqalar doirasi",
        "Xiva xonlari Buxoro, Qo'qon, qozoq juzlari, Eron, Rossiya, Hindiston va Usmoniylar davlati bilan elchi almashgan. XVI–XIX asrlarda Rossiyaga ellikka yaqin elchilik yuborilgan. Muzokaralarda bojsiz savdo, o'g'irlangan mollarni qaytarish va karvonlar xavfsizligi muhokama qilingan.",
        "## Bekovich-Cherkasskiy yurishi",
        "Pyotr I Xivani o'ziga bo'ysundirib, Hindistonga yo'l ochmoqchi edi. 1717-yilda Aleksandr Bekovich-Cherkasskiy 6 ming kishilik qo'shin bilan keldi. Sherg'ozixon ochiq jangdan qochib, dushmanni mayda guruhlarga bo'lib joylashtirdi va yo'q qildi.",
        "## Eron bilan munosabat",
        "1740-yilda Nodirshoh Xorazmni bosib oldi, xon Elbars halok bo'ldi, o'lkani Eron noiblari boshqardi. Keyinroq qojarlar sulolasi davrida elchilar chegaradagi talonchilik, asirlarni ozod qilish va qul savdosini to'xtatish haqida kelishishga urindi.",
        "## Usmoniylar va qozoqlar",
        "Usmoniylar bilan aloqa do'stona edi, chunki hajga va O'rta dengizga boradigan yo'llar ularning yeridan o'tgan. Kichik juz qozoqlari Rossiya fuqaroligini qabul qilgach, Xiva bilan Rossiya o'rtasida bahs chiqdi: Xiva Sirdaryo bo'yidagi ovullardan zakot olishni davom ettirdi va ruslarga qarshi kurashgan sultonlarni qo'llab-quvvatladi.",
        "## Perovskiy yurishi",
        "Rus asirlari haqidagi muzokaralar natija bermagach, 1839-yil kuzida Orenburgdan general Perovskiy 5 ming kishilik qo'shin bilan yo'lga chiqdi. Qattiq sovuq va qalin qor yurishni barbod qildi. Shundan keyin Rossiya vaqtincha yana muzokaraga qaytdi.",
    ],
    19: [
        "## Hudud va aholi",
        "Xorazm Amudaryoning quyi oqimida, savdo yo'llari chorrahasida joylashgan. Xonlik daryo bo'yidagi Suvbo'yi va Kopetdog' etagidagi Tog'bo'yi qismlariga ajratilgan. Bu yerda o'zbeklar bilan birga qoraqalpoq va turkmanlar yashagan.",
        "## Dehqonchilik va chorvachilik",
        "Ekin yerlarining 93 foizi janubda edi. Dehqonchilik butunlay sun'iy sug'orishga tayangan, suv chig'ir bilan chiqarilgan. Tuproq unumsiz bo'lgani uchun dala bir necha marta haydalgan, almashlab ekish qo'llangan. Asosiy ekin bug'doy edi. Xorazm qovunining qoqisi Hindiston va Xitoyga ham sotilgan. Ot, qo'y va tuya boqilgan, turkman oti ayniqsa qadrlangan.",
        "## Yer egaligi",
        "Yerlar uch turli bo'lgan: davlat yerlari, xususiy yerlar va vaqf. Davlat yerlari dehqonlarga soliq evaziga ijaraga berilgan. Vorissiz qolgan, musodara qilingan va yangi o'zlashtirilgan yerlar ham davlatniki hisoblangan. Qo'ng'irotlar davrida katta ariqlar qazilib, bu yerlar ko'paydi.",
        "## Hunarmandchilik",
        "Ustalar mato, egar-jabduq, chig'ir, qayiq va kemalar yasagan. Kigiz, po'stin va qorako'l telpak — cho'girma tikish rivojlangan, turkmanlar gilam to'qigan. Mahsulotning bir qismi dasht ko'chmanchilariga sotilgan.",
        "## Ta'lim",
        "Deyarli har bir mahallada masjid qoshida maktab bo'lgan. Bolalar 5–6 yoshdan 15–16 yoshgacha o'qigan, ayrim joylarda qizlar uchun alohida sinflar ochilgan. Madrasalarning ko'pi Xivada edi. Xattotlik va musiqa san'ati ham rivojlangan.",
    ],
    20: [
        "## Vayronalik va tiklanish",
        "1740-yilgi Eron bosqini va 1768-yildagi o'lat Xivani xarobaga aylantirdi. Tarixchi Munis shaharda atigi 40 oila qolganini yozgan. Qo'ng'irotlar davrida qurilish yana jonlandi. Munisning \"Firdavs ul-iqbol\" asarini u vafot etgach, Ogahiy tugatgan.",
        "## Ichan qal'a",
        "Xiva XVII asr boshida, Arab Muhammadxon davrida poytaxt bo'lgan. Shahar ikki qismdan iborat edi: ichki — Ichan qal'a va tashqi — Dishan qal'a. Ichan qal'a 26 gektar joyni egallaydi, 1990-yildan YUNESKO merosi ro'yxatida. 1842-yilda shahar atrofida 6 kilometrlik yangi devor qurildi.",
        "## Madrasalar",
        "Arab Muhammadxon madrasasi 1616-yilda qurilgan. Sherg'ozixon madrasasi 1719–1726-yillarda bunyod etilib, \"Olimlar maskani\" nomini olgan. Olloqulixon davrida Toshhovli saroyi, madrasa, karvonsaroy va tim barpo etildi.",
        "## Kaltaminor",
        "Muhammad Aminxon musulmon olamidagi eng baland minorani qurmoqchi bo'ldi. Ish 1852-yilda boshlandi, ammo 1855-yilda xon Saraxs yaqinidagi jangda halok bo'lgach to'xtadi. Minora 29 metrda qoldi va butunlay sirli koshin bilan qoplangani uchun Ko'kminor ham deyiladi.",
        "## Anushaxon hammomi va darvozalar",
        "XVII asrda Abulg'ozi Bahodirxon jasorat ko'rsatgan o'g'li Anushaxon sharafiga hammom qurdirdi. U yerda bod kabi kasalliklar ham davolangan. Sharqiy Polvon darvoza shoir va pahlavon Pahlavon Mahmud nomi bilan atalgan. Uning maqbarasi Xivaning eng mashhur ziyoratgohidir.",
    ],
}

TOPICS = [
    topic(17, "Xiva xonligining tashkil topishi", TEXT[17], [
        tf("Xiva xonligi 1511-yilda tashkil topgan.", "T", "Taxtga Elbarsxon taklif qilingan."),
        tf("Arabshohiylarda taxt faqat otadan o'g'ilga o'tgan.", "F", "Taxt suloladagi eng yoshi ulug' sultonga o'tgan."),
        tf("Muhammad Rahimxon I davlat lavozimlarini qisqartirgan.", "T", "360 ta lavozimdan 100 tasi qolgan."),
        tf("Umar Shayx keyin Buxoroda qozi bo'lgan.", "N", "Uning keyingi hayoti haqida matnda aytilmagan."),
        mcq("Qo'ng'irotlar hokimiyatini kim o'rnatdi?", ["Muhammad Amin inoq", "Abulg'ozixon", "Elbarsxon", "Dinmuhammad sulton"], "Bu 1770-yilda bo'lgan."),
        mcq("Xiva xonligida bosh vazir qanday atalgan?", ["Mehtar", "Qushbegi", "Dodxoh", "Naqib"], "Buxoroda bosh vazir qushbegi edi, Xivada esa mehtar."),
        mcq("Aholini to'rt to'pga bo'lgan xon kim?", ["Abulg'ozixon", "Sherg'ozixon", "Olloqulixon", "Arab Muhammadxon"], "Maqsad — urug'larning boshqaruvdagi ishtirokini tartibga solish edi."),
        mcq("1511-yilgi qo'zg'olon kimga qarshi ko'tarilgan?", ["Safaviylar noiblariga", "Rus qo'shiniga", "Mang'itlarga", "Jung'orlarga"], "Xorazm 1510-yildan safaviylar qo'lida edi."),
    ], terms=[("Arabshohiylar", "1511–1770-yillarda Xorazmni boshqargan sulola"), ("Mehtar", "Xiva xonligida bosh vazir"), ("Inoq", "saroydagi yuqori mansablardan biri")],
       dates=[("1511-yil", "Xiva xonligi tuzildi"), ("1593-yil", "Abdullaxon II Xorazmni bo'ysundirdi"), ("1770-yil", "qo'ng'irotlar hokimiyatga keldi")],
       people=[("Elbarsxon", "Xiva xonligining birinchi xoni"), ("Muhammad Amin inoq", "qo'ng'irotlar sulolasi asoschisi"), ("Muhammad Rahimxon I", "ma'muriy islohot o'tkazgan xon")]),
    topic(18, "Xiva xonligining tashqi siyosati", TEXT[18], [
        tf("Sherg'ozixon Bekovich-Cherkasskiy qo'shinini bo'lib tashlab yenggan.", "T", "U ochiq jangdan qochgan."),
        tf("Perovskiy yurishi g'alaba bilan tugagan.", "F", "Qattiq qish yurishni barbod qilgan."),
        tf("Usmoniylar bilan munosabat do'stona bo'lgan.", "T", "Haj yo'llari ularning yeridan o'tgan."),
        tf("Bekovich-Cherkasskiy Xivada kasal bo'lgan.", "N", "Matnda bu haqda aytilmagan."),
        mcq("Pyotr I ning asosiy maqsadlaridan biri nima edi?", ["Hindistonga yo'l ochish", "Xivada madrasa qurish", "Eronga yordam berish", "Qozoqlarni ozod qilish"], "Buning uchun Xivani bo'ysundirmoqchi bo'lgan."),
        mcq("Perovskiy qo'shini qaysi shahardan yo'lga chiqqan?", ["Orenburgdan", "Ashtarxondan", "Moskvadan", "Qozondan"], "Yurish 1839-yil kuzida boshlangan."),
        mcq("Xiva bilan qojarlar Eroni muzokaralarida nima muhokama qilingan?", ["Asirlarni ozod qilish", "Yangi kanal qazish", "Umumiy pul chiqarish", "Birgalikda Hindistonga yurish"], "Qul savdosini to'xtatish masalasi ham ko'tarilgan."),
        mcq("Xiva va Rossiya nega qozoqlar masalasida bahslashgan?", ["Ikkalasi ham ularni o'ziniki deb bilgani uchun", "Qozoqlar Eronga ko'chgani uchun", "Qozoqlar savdoni to'xtatgani uchun", "Usmoniylar talab qilgani uchun"], "Xiva Sirdaryo bo'yidagi ovullardan zakot olgan."),
    ], terms=[("Juz", "qozoq qabilalari birlashmasi (Katta, O'rta, Kichik)"), ("Qojarlar", "XVIII asr oxiri – 1925-yilda Eronni boshqargan sulola")],
       dates=[("1717-yil", "Bekovich-Cherkasskiy yurishi"), ("1740-yil", "Nodirshoh bosqini"), ("1839-yil", "Perovskiy yurishi")],
       people=[("Sherg'ozixon", "rus qo'shinini yenggan Xiva xoni"), ("A. Bekovich-Cherkasskiy", "1717-yilgi yurish boshlig'i"), ("V. Perovskiy", "1839-yilgi yurish boshlig'i")]),
    topic(19, "Qo'ng'irotlar davrida ijtimoiy-iqtisodiy hayot", TEXT[19], [
        tf("Xorazm dehqonchiligi asosan yomg'irga tayangan.", "F", "U butunlay sun'iy sug'orishga asoslangan."),
        tf("Ekin yerlarining ko'pi janubda joylashgan.", "T", "93 foizi janubiy qismga to'g'ri kelgan."),
        tf("Vorissiz qolgan yer davlatga o'tgan.", "T", "Musodara qilingan yerlar ham davlatniki bo'lgan."),
        tf("Xivada bosmaxona ishlagan.", "N", "Matnda bosmaxona haqida so'z yo'q."),
        mcq("Xorazmning chet elda ham sotilgan mashhur mahsuloti qaysi?", ["Quritilgan qovun", "Choy", "Shakar", "Chinni"], "Qovun qoqisi Hindiston va Xitoyga borgan."),
        mcq("Suvni ekin maydoniga chiqaradigan g'ildirakli qurilma nima?", ["Chig'ir", "Juvoz", "Omoch", "Sardoba"], "Chig'irni mahalliy ustalar yasagan."),
        mcq("Cho'girma nima?", ["Qorako'l teridan telpak", "Yog'och kema", "Yer solig'i", "Paxta mato"], "Uni Xorazm ustalari tikkan."),
        mcq("Maktablar odatda qayerda joylashgan?", ["Mahalla masjidlari qoshida", "Xon saroyida", "Karvonsaroylarda", "Bozorlarda"], "Ular deyarli har mahallada bo'lgan."),
    ], terms=[("Chig'ir", "suv chiqaradigan g'ildirakli qurilma"), ("Almashlab ekish", "bir dalaga ekinlarni navbat bilan ekish"), ("Musodara", "mol-mulkni davlat foydasiga tortib olish")],
       people=[("Arminiy Vamberi", "Xorazm mevalarini maqtagan venger sayyohi")]),
    topic(20, "Qo'ng'irotlar davrida Xiva me'morchiligi", TEXT[20], [
        tf("Ichan qal'a Xivaning ichki shahri hisoblanadi.", "T", "Tashqi qism Dishan qal'a deb ataladi."),
        tf("Kaltaminor rejalashtirilgan balandlikka yetgan.", "F", "Xon halok bo'lgach, qurilish 29 metrda to'xtagan."),
        tf("\"Firdavs ul-iqbol\" asarini Ogahiy yakunlagan.", "T", "Asarni Munis boshlagan edi."),
        tf("Kaltaminorni ikki ming usta qurgan.", "N", "Ustalar soni matnda keltirilmagan."),
        mcq("Ichan qal'a YUNESKO ro'yxatiga qachon kiritilgan?", ["1990-yilda", "1842-yilda", "1997-yilda", "2001-yilda"], "U 26 gektar maydonni egallaydi."),
        mcq("Kaltaminorni kim qurdira boshlagan?", ["Muhammad Aminxon", "Olloqulixon", "Sherg'ozixon", "Anushaxon"], "Qurilish 1852–1855-yillarda davom etgan."),
        mcq("\"Olimlar maskani\" nomini olgan madrasa qaysi?", ["Sherg'ozixon madrasasi", "Arab Muhammadxon madrasasi", "Mir Arab madrasasi", "Abdulazizxon madrasasi"], "U 1719–1726-yillarda qurilgan."),
        mcq("Toshhovli saroyi qaysi xon davrida qurilgan?", ["Olloqulixon", "Arab Muhammadxon", "Elbarsxon", "Abulg'ozixon"], "U davrda madrasa, karvonsaroy va tim ham barpo etilgan."),
    ], terms=[("Ichan qal'a", "Xivaning ichki, devor bilan o'ralgan shahri"), ("Dishan qal'a", "Xivaning tashqi shahri"), ("Tim", "usti yopiq savdo rastasi")],
       dates=[("1616-yil", "Arab Muhammadxon madrasasi"), ("1842-yil", "Xivaning yangi tashqi devori"), ("1855-yil", "Kaltaminor qurilishi to'xtadi")],
       people=[("Munis Xorazmiy", "shoir va tarixchi, \"Firdavs ul-iqbol\" muallifi"), ("Ogahiy", "shoir va tarixchi, asarni yakunlagan"), ("Pahlavon Mahmud", "Xivalik shoir va pahlavon")]),
]
