"""8-sinf «Jahon tarixi» (2019) — III bob, 13–16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- «G'arbga sayohat» romani minlar davrida (XVI asr) yozilgan (darslikda chinlar davri).
- Rossiya–Xitoy munosabatlari «XVIII asrning 70-yillari»da boshlangan degan da'vo xato (aloqalar XVII asrda boshlangan) — sana kiritilmadi.
- Xokku uch qatorli she'r (darslikda besh qatorli — bu tanka); shoirning ismi Matsuo Basyo (darslikda «Masuo»).
- Koreya qiroli Yongjo 1724-yildan hukmronlik qilgan (darslikda 1725).
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XVI–XVIII asrlarda Osiyo va Afrika mamlakatlari"

TEXT = {
    13: [
        "## Sharqning ustunligi",
        "O'rta asrlarda Osiyo mamlakatlari madaniyat, texnika va hunarmandchilikda Yevropadan oldinda edi. Sharqdagi ko'plab yangiliklar Yevropada oradan bir necha asr o'tibgina paydo bo'ldi. XVII asr o'rtalarigacha ham Sharq ishlab chiqarish va harbiy ishda kuchli bo'lib qoldi.",
        "## Orqada qolish sabablari",
        "Yangi davrga kelib vaziyat o'zgardi. Sharq davlatlari harbiy xarajatlarga juda ko'p mablag' sarfladi, kemasozlik, yo'l qurilishi va kitob bosish sekin rivojlandi. Ko'p davlatlar \"yopiq eshiklar\" siyosatini yuritib, tashqi dunyodan ajralib qoldi. Xo'jalik ekstensiv yo'l bilan, ya'ni faqat son jihatidan o'sardi.",
        "## Xitoy va Yaponiya",
        "Xitoy-konfutsiylik sivilizatsiyasi dunyodagi eng ko'p aholili va boy jamiyat bo'lib, hayotni davlat qat'iy tartibga solardi. Yaponiya Xitoydan yozuv va moddiy madaniyatni o'zlashtirgan bo'lsa ham, shaxsning o'z yo'lini tanlash huquqini tan olardi. Unda samuraylar va knyazlar qatlami mavjud edi.",
        "## Hind va islom sivilizatsiyalari",
        "Hind jamiyatida insonning o'rni tug'ilgan kastasi bilan belgilanardi. Islom sivilizatsiyasida din musulmonlarning dunyoqarashinigina emas, turmush tarzini ham belgilaydi. Islom barcha musulmonlarning tengligiga asoslangani uchun turli xalqlar orasida keng tarqaldi.",
        "## An'analar va mustamlakachilik",
        "Sharq xalqlari eski, sinalgan tartiblarni qadrlardi. Bu bosqinlar davrida sivilizatsiyani saqlab qolishga yordam berdi, ammo yangi texnika va boshqaruv usullarini joriy etishga to'sqinlik qildi. Natijada ko'p mamlakatlar yevropaliklarning talonchilik va mustamlakachilik siyosati qurboniga aylandi.",
    ],
    14: [
        "## Min sulolasining inqirozi",
        "XVI asr oxirida Xitoyda min sulolasi siyosatidan norozilik kuchaydi. Islohotchilar soliqlarni tartibga solish va dehqonlar yerini tortib olishni to'xtatishni talab qildi, ammo saroy zodagonlari ularni hokimiyatdan chetlatdi. Mamlakatni dehqonlar qo'zg'olonlari qamrab oldi.",
        "## Manjurlar istilosi",
        "XVI asr oxirida shimoli-sharqda manjur qabilalari birlashdi. 1636-yilda ularning hukmdori Abaxay davlatini \"Chin\" — \"toza, sof\" deb atadi. 1644-yilda manjurlar Pekinga kirib, Shunchji imperator deb e'lon qilindi. Chin sulolasi Xitoyni 1911-yilgacha boshqardi, Mo'g'uliston, Qashqar va boshqa yerlarni ham bo'ysundirdi.",
        "## Xo'jalik",
        "Xitoy dehqonlari sholi va paxtadan yuqori hosil olardi. Biroq yerlar asta-sekin imperator, amaldor va sudxo'rlar qo'liga o'tdi; ijara haqi hosilning yarmiga yetardi. Shaharlarda to'qimachilik, kemasozlik va qurilish rivojlangan edi. XVIII asr oxirigacha Xitoy dunyoning eng boy davlatlaridan biri bo'lib qoldi.",
        "## Yevropaliklar",
        "XVII asrda gollandlar Tayvanning bir qismini egalladi, inglizlar esa Guanchjouda savdo qilish uchun ruxsat oldi. Yevropaliklar Xitoydan ipak va chinni olib ketar, tamaki va o'qotar qurol keltirardi. Rossiya bilan ham chegarada to'qnashuvlar bo'ldi.",
        "## Madaniyat",
        "Minlar davrida faylasuf Van Yanmin konfutsiylikni yangicha talqin qildi, \"G'arbga sayohat\" romani yaratildi. Kunsyuy teatri butun mamlakatga tarqaldi, keyinroq uning asosida Pekin operasi shakllandi. Xitoy chinnisi va ipagi Yevropada juda qadrlanardi.",
    ],
    15: [
        "## Boburiylar davlati",
        "XVI asr boshida Hindiston siyosiy tarqoq edi. Kobul hukmdori Zahiriddin Muhammad Bobur 1526-yil 21-aprelda Panipat jangida Dehli sultoni Ibrohim Lo'diyni yengib, boburiylar sulolasiga asos soldi. Uning o'g'li Humoyun 1540-yilda Sherxondan yengilib, Eronga ketdi va faqat 1555-yilda Dehlini qaytarib oldi.",
        "## Akbarshoh",
        "1556–1605-yillarda taxtda o'tirgan Akbar imperiyani viloyatlarga bo'lib, noiblar tayinladi. Soliqlar tartibga solindi, yagona o'lchov birliklari va Ulug'bek jadvaliga tayangan taqvim joriy etildi. Akbar musulmon bo'lmaganlardan olinadigan jizyani bekor qilib, hindlarni davlat xizmatiga jalb etdi. Diniy bag'rikengligi uchun u \"Buyuk Akbar\" deb ulug'landi.",
        "## Inqiroz",
        "Akbarning vorislari uning ko'plab islohotlaridan voz kechdi. Avrangzeb (1658–1707) jizyani qayta tikladi, hindlarning soliqlarini oshirdi va ibodatxonalarini buzdirdi. Qo'zg'olonlar boshlanib, XVIII asrda imperiya parchalandi; eronliklar va afg'onlar mamlakatni taladi.",
        "## Inglizlarning kirib kelishi",
        "Tarqoqlikdan Yevropa davlatlari foydalandi. 1757-yilda inglizlar Bengaliyani egalladi. Ularning Ost-Indiya kompaniyasi raqiblarini yengib, Hindistonni birin-ketin bo'ysundira boshladi.",
        "## Madaniyat",
        "Boburiylar davrida matematika va tibbiyot rivojlandi, hind dostonlari \"Mahabharata\" va \"Ramayana\" tarjima qilindi. Mirzo Abdulqodir Bedil, Tulsidas va Surdas kabi shoirlar ijod qildi. Me'morchilik durdonasi — Tojmahalni Shoh Jahon sevimli xotini Mumtoz Mahal xotirasiga qurdirgan.",
    ],
    16: [
        "## Yaponiyaning birlashishi",
        "Yaponiyada rasman imperator hukmronlik qilsa-da, haqiqiy hokimiyat harbiy hukmdor — syogun qo'lida edi. Viloyatlarni yirik yer egalari — daymyolar boshqarar, ularga samuraylar xizmat qilardi. Mamlakatni Oda Nobunaga, Toyotomi Xideyosi va Tokugava Ieyasu birlashtirdi. 1603-yilda Ieyasu syogun bo'lib, poytaxtni Edoga (hozirgi Tokio) ko'chirdi.",
        "## Yopiq mamlakat",
        "Yevropalik missionerlar orqali xristianlik tarqalishi syogunlarni xavotirga soldi. 1614-yilda bu din taqiqlandi, yevropaliklar quvib chiqarildi. Yaponiya o'zini tashqi dunyodan ajratib, mustamlakaga aylanish xavfidan saqlandi. Syogun Yosimune (1716–1745) sug'orishni yaxshiladi va \"100 moddali farmon\" chiqardi.",
        "## Koreyaga bosqinlar",
        "1592-yilda yaponlar Koreyaga bostirib kirib, Seul va Pxenyanni egalladi. Xalq partizan guruhlari tuzdi, admiral Li Sun Sin yapon flotini tor-mor etdi. 1593-yilda Xitoy yordami bilan shaharlar ozod qilindi. Keyin manjurlar bosqini boshlandi va 1637-yilda Koreya ularga vassal bo'ldi.",
        "## Koreyadagi islohotlar",
        "XVIII asrda qirol Yongjo to'g'on va don omborlari qurdirdi, ba'zi soliqlarni kamaytirdi, og'ir qiynoqlarni taqiqladi. Ammo bu qisman choralar feodal tuzum inqirozini to'xtata olmadi.",
        "## Madaniyat",
        "XVII asrda Yaponiyada kabuki teatri paydo bo'ldi: unda qo'shiq, raqs va drama birlashgan, ayollar rolini ham erkaklar ijro etgan. Matsuo Basyo qisqa uch qatorli she'r — xokku ustasi sifatida tanildi. Koreyada esa \"tog' va suv\" manzaralari janri rivojlandi.",
    ],
}

TOPICS = [
    topic(13, "XVI–XVIII asrlarda Osiyo mamlakatlari rivojlanishining asosiy xususiyatlari", TEXT[13], [
        tf("O'rta asrlarda Osiyo mamlakatlari ko'p sohada Yevropadan oldinda edi.", "T", "Ko'plab yangiliklar Yevropaga Sharqdan kelgan."),
        tf("\"Yopiq eshiklar\" siyosati tashqi savdoni kengaytirish degani.", "F", "Bu tashqi dunyodan ajralib qolish siyosati."),
        tf("Hind jamiyatida insonning mavqeyi asosan boyligiga bog'liq edi.", "F", "U tug'ilgan kastasiga bog'liq edi."),
        tf("XVI asrda Xitoy aholisi 150 million kishi edi.", "N", "Matnda aniq son berilmagan."),
        mcq("Ekstensiv o'sish nima?", ["faqat son jihatidan ko'payishga asoslangan o'sish", "yangi texnika hisobiga o'sish", "tashqi savdo cheklovi", "shaharlar ko'payishi"], "Sifat o'zgarishi bo'lmagan, miqdoriy o'sish."),
        mcq("Yaponiya Xitoydan nimani o'zlashtirgan?", ["yozuv tizimini", "kasta tartibini", "islom dinini", "parlamentni"], "Yozuv va moddiy madaniyatning bir qismini."),
        mcq("Samuraylar qaysi jamiyatda bo'lgan?", ["Yaponiyada", "Hindistonda", "Xitoyda", "Eronda"], "Ular yapon harbiy qatlami."),
        mcq("Islomning keng tarqalishiga nima yordam berdi?", ["barcha musulmonlarning tengligi", "kasta tartibi", "tashqi dunyodan ajralish", "syogun hokimiyati"], "Tenglik g'oyasi turli xalqlarni jalb etdi."),
    ], terms=[("Ekstensiv", "sifat emas, faqat son jihatidan o'sish"), ("Kasta", "hind jamiyatidagi yopiq tabaqa"), ("An'anaviy jamiyat", "urf-odat va an'analarga tayangan jamiyat")],
        dates=[("XVI–XVII asrlar", "Sharq taraqqiyoti sekinlasha boshladi")]),
    topic(14, "XVI–XVIII asrlarda Xitoy", TEXT[14], [
        tf("Manjurlar 1644-yilda Pekinga kirib keldi.", "T", "Shundan chin sulolasi hukmronligi boshlandi."),
        tf("Chin sulolasini xitoylik dehqonlar tuzgan.", "F", "Uni manjurlar tuzgan."),
        tf("Dehqonlar ijara haqi sifatida hosilning o'ndan birini berardi.", "F", "Ijara haqi hosilning yarmiga yetardi."),
        tf("Gollandlar Tayvanda 38 yil turgan.", "N", "Matnda muddat aytilmagan."),
        mcq("\"Chin\" so'zi qanday ma'noni bildiradi?", ["toza, sof", "buyuk devor", "osmon", "ajdaho"], "Abaxay davlatini shunday atagan."),
        mcq("Inglizlar qaysi shaharda savdo qilish huquqini oldi?", ["Guanchjouda", "Pekinda", "Nankinda", "Tayvanda"], "Guanchjou port shahar."),
        mcq("Yevropaliklar Xitoydan asosan nima olib ketgan?", ["ipak va chinni", "tamaki", "o'qotar qurol", "afyun"], "Ipak va chinni Yevropada qadrlanardi."),
        mcq("Chinlar sulolasi qachongacha hukmronlik qildi?", ["1911-yilgacha", "1644-yilgacha", "1800-yilgacha", "1757-yilgacha"], "1911-yilgi inqilobgacha."),
    ], terms=[("Chin (sin) sulolasi", "manjurlar sulolasi (1644–1911)"), ("Peyzaj", "tabiat manzarasini tasvirlash janri")],
        dates=[("1636", "Abaxay davlatini Chin deb atadi"), ("1644", "manjurlar Pekinni egalladi")],
        people=[("Abaxay", "manjurlar hukmdori"), ("Shunchji", "Pekindagi birinchi chin imperatori"), ("Van Yanmin", "minlar davri faylasufi")]),
    topic(15, "XVI–XVIII asrlarda Hindiston", TEXT[15], [
        tf("Bobur 1526-yilda Panipat jangida g'alaba qozondi.", "T", "U Ibrohim Lo'diyni yengdi."),
        tf("Akbarshoh jizya solig'ini joriy qildi.", "F", "U jizyani bekor qildi."),
        tf("Avrangzeb siyosati hindlar va musulmonlarni yarashtirdi.", "F", "U qo'zg'olonlarga sabab bo'ldi."),
        tf("Tojmahal qurilishida 20 ming usta ishlagan.", "N", "Matnda ustalar soni aytilmagan."),
        mcq("Tojmahalni kim qurdirgan?", ["Shoh Jahon", "Akbar", "Avrangzeb", "Humoyun"], "Xotini Mumtoz Mahal xotirasiga."),
        mcq("Inglizlar Bengaliyani qachon egalladi?", ["1757-yilda", "1526-yilda", "1605-yilda", "1707-yilda"], "Shundan mustamlakaga aylantirish boshlandi."),
        mcq("Humoyunni taxtdan kim siqib chiqardi?", ["Sherxon", "Ibrohim Lo'diy", "Jahongir", "Nodirshoh"], "Afg'on sardori Sherxon."),
        mcq("Akbarshoh taqvimi nimaga asoslangan edi?", ["Ulug'bek jadvaliga", "Yevropa taqvimiga", "Xitoy taqvimiga", "Kopernik kitobiga"], "Mirzo Ulug'bek tizimiga."),
    ], terms=[("Jizya", "musulmon bo'lmaganlardan olinadigan jon solig'i"), ("Ost-Indiya kompaniyasi", "Hindistonni bosib olgan ingliz savdo kompaniyasi")],
        dates=[("1526", "Panipat jangi"), ("1556–1605", "Akbarshoh hukmronligi"), ("1658–1707", "Avrangzeb hukmronligi"), ("1757", "inglizlar Bengaliyani egalladi")],
        people=[("Bobur", "boburiylar sulolasi asoschisi"), ("Akbarshoh", "islohotchi hukmdor"), ("Avrangzeb", "davrida inqiroz kuchaygan hukmdor"), ("Bedil", "mutafakkir shoir")]),
    topic(16, "XVI–XVIII asrlarda Yaponiya va Koreya", TEXT[16], [
        tf("Tokugava Ieyasu 1603-yilda syogun bo'ldi.", "T", "U tokugava syogunligiga asos soldi."),
        tf("Yaponiyada haqiqiy hokimiyat imperator qo'lida edi.", "F", "Amalda syogun boshqarardi."),
        tf("Koreyaga yapon bosqinida Xitoy yaponlarni qo'lladi.", "F", "Xitoy Koreyaga yordam berdi."),
        tf("Li Sun Sin floti 300 ta yapon kemasini cho'ktirgan.", "N", "Matnda kemalar soni yo'q."),
        mcq("Yaponiyada xristianlik qachon taqiqlandi?", ["1614-yilda", "1592-yilda", "1603-yilda", "1716-yilda"], "Syogun qonuni bilan."),
        mcq("Daymyolar kimlar edi?", ["yirik yer egalari", "budda ruhoniylari", "savdogarlar", "teatr aktyorlari"], "Ular viloyatlarni boshqargan."),
        mcq("Matsuo Basyo nima bilan mashhur?", ["xokku she'rlari bilan", "harbiy yurishlari bilan", "soliq islohoti bilan", "qal'a qurilishi bilan"], "U yapon she'riyati ustasi."),
        mcq("Koreya 1637-yilda kimga vassal bo'ldi?", ["manjurlarga", "yaponlarga", "gollandlarga", "ruslarga"], "Manjurlar bosqinidan keyin."),
    ], terms=[("Syogun", "Yaponiyaning amaldagi harbiy hukmdori"), ("Samuray", "yapon harbiy qatlami vakili"), ("Kabuki", "qo'shiq, raqs va dramani birlashtirgan yapon teatri")],
        dates=[("1592", "yaponlarning Koreyaga bosqini"), ("1603", "Tokugava syogunligi"), ("1614", "xristianlik taqiqlandi"), ("1637", "Koreya manjurlarga vassal bo'ldi")],
        people=[("Tokugava Ieyasu", "syogunlik asoschisi"), ("Li Sun Sin", "koreys admirali"), ("Yosimune", "islohotchi syogun"), ("Matsuo Basyo", "yapon shoiri")]),
]
