"""9-sinf «Jahon tarixi» (2019) — 1–2-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- "Imperializm kapitalizmning oxirgi davri" degan ta'rif mafkuraviy — neytral ta'rif berildi.
- II Internatsional amalda 1914-yilda, jahon urushi boshlanganda parchalangan (darslikda sana yo'q).
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. Dunyoning ijtimoiy-iqtisodiy va siyosiy manzarasi"

TEXT = {
    1: [
        "## Monopoliyalar davri",
        "XIX asr oxirida erkin raqobatga asoslangan kapitalizm o'rnini monopolistik kapitalizm egalladi. Kichik korxonalar raqobatda sinib, yiriklari birlashdi: kartel, sindikat, trest va konsernlar paydo bo'ldi. Masalan, Germaniyada Reyn-Vestfaliya sindikati ko'mirning asosiy qismini nazorat qilardi.",
        "## Moliya oligarxiyasi",
        "Banklar ham yiriklashib, ularning kapitali sanoat kapitali bilan qo'shildi va moliya kapitali vujudga keldi. AQSHda neft \"qiroli\" Rokfeller, moliyachi Morgan va po'lat \"qiroli\" Karnegi ulkan boylik to'pladi. Ular hukumat siyosatiga ham ta'sir o'tkazardi.",
        "## Chetga kapital chiqarish",
        "Monopoliyalar endi tovar bilan birga kapital ham chiqara boshladi: boshqa mamlakatlarga foizli qarz berdi, arzon xomashyo va ishchi kuchi bor joylarda korxona qurdi. 1910-yilga kelib xalqaro monopoliyalar soni 100 taga yetdi va ular jahon bozorini o'zaro bo'lishdi.",
        "## Dunyoni bo'lib olish",
        "XIX asr oxirida yer yuzi sanoati rivojlangan davlatlar o'rtasida deyarli bo'lib olindi. Iqtisodiy qudrati oshgan, ammo mustamlakasi kam Germaniya yerlarni qayta taqsimlashni talab qildi. Raqobat qurollanish poygasini boshlab berdi. Bosqinchilikka asoslangan bunday siyosat \"imperializm\" deb ataldi.",
        "## Oqibatlari",
        "Monopoliyalar yangi texnikani joriy etib, mehnat unumdorligini oshirdi. Ammo ulkan hokimiyat ozchilik qo'lida to'plandi, mustamlaka urushlari kuchaydi.",
    ],
    2: [
        "## Industrial jamiyat",
        "XIX asrning 50–60-yillarida G'arbiy Yevropa va AQSHda sanoat to'ntarishi yakunlanib, texnika taraqqiyotini asosiy qadriyat deb biluvchi industrial sivilizatsiya qaror topdi.",
        "## Shaharlarning o'sishi",
        "Qishloqqa texnika kirgach, ortib qolgan ishchi kuchi shaharga ko'chdi. Zavodlar va temiryo'l markazlari atrofida shaharlar tez kengaydi, bu jarayon urbanizatsiya deyiladi. Parij aholisi 1850-yildagi 1 milliondan 1880-yilda 2 millionga yetdi. U 1853-yildan boshlab qayta qurilib, keng ko'chalar, bog'lar, suv tarmog'i va keyinroq metroga ega bo'ldi. Ko'plab odamlar boshqa mamlakatlarga ham ko'chib ketdi.",
        "## Aristokratiya va burjuaziya",
        "Yer egasi bo'lgan aristokratlar avvalgi hukmronligini yo'qota bordi: ular bank va kompaniyalarda ishlay boshladi, boy burjuaziya bilan qarindoshlashdi. Iqtisod va siyosatda burjuaziyaning o'rni oshdi.",
        "## O'rta qatlam",
        "Muhandis, shifokor, o'qituvchi, ofitser va huquqshunoslar o'rta qatlamni tashkil etdi. Ular inqilobdan ko'ra islohotni afzal ko'rgani uchun jamiyatga barqarorlik berdi.",
        "## Ishchilar va ayollar",
        "Malakali ishchilar yaxshi haq olardi, ammo ko'pchilik qashshoqlikda yashardi. Ish kuni 10–16 soat davom etar, ayol va bolalarga kam haq to'lanardi. Xotin-qizlar teng huquq uchun kurash boshladi. 1889-yilda ishchi partiyalarini birlashtirgan II Internatsional tuzildi, biroq ichki bo'linish tufayli 1914-yilda parchalandi.",
    ],
}

TOPICS = [
    topic(1, "XIX asr oxiri – XX asr boshlarida kapitalizm taraqqiyotidagi tub o'zgarishlar", TEXT[1], [
        tf("Moliya kapitali bank va sanoat kapitalining qo'shilishidan paydo bo'lgan.", "T", "Shu asosda moliya oligarxiyasi shakllandi."),
        tf("Monopoliyalar faqat Germaniyada bo'lgan.", "F", "Ular barcha sanoatlashgan davlatlarda paydo bo'lgan."),
        tf("Germaniya mustamlakalar taqsimotidan mamnun edi.", "F", "U qayta taqsimlashni talab qilgan."),
        tf("Monopoliyalar chetga kapital ham chiqargan.", "T", "Qarz berib, korxonalar qurgan."),
        mcq("AQSHda neft \"qiroli\" deb kim atalgan?", ["Rokfeller", "Morgan", "Karnegi", "Ford"], "Uning tresti neft bozorini nazorat qilgan."),
        mcq("Qaysi biri monopoliya shakli emas?", ["Manufaktura", "Kartel", "Trest", "Sindikat"], "Manufaktura — qo'l mehnatiga asoslangan korxona."),
        mcq("Karnegi qaysi sohada boyigan?", ["Po'lat", "Neft", "Avtomobil", "Kema qurilishi"], "U \"po'lat qiroli\" edi."),
        mcq("Anneksiya nima?", ["Boshqa davlat hududini egallab olish", "Savdo bitimi", "Qarz berish", "Korxonalar birlashuvi"], "Hududni zo'rlik bilan qo'shib olish."),
    ], terms=[
        ("Monopoliya", "iqtisodning bir sohasidagi yakka hukmronlik"),
        ("Kartel", "narx va bozor bo'yicha kelishgan mustaqil firmalar"),
        ("Trest", "yagona boshqaruvga birlashgan korxonalar"),
        ("Imperializm", "boshqa yerlarni bo'ysundirishga intilish siyosati"),
    ], dates=[
        ("1907-yil", "AQSH va Germaniya kompaniyalari elektr bozorini bo'lishdi"),
        ("1910-yil", "xalqaro monopoliyalar soni 100 taga yetdi"),
    ], people=[
        ("Rokfeller", "neft magnati"),
        ("Morgan", "moliyachi"),
        ("Karnegi", "po'lat magnati"),
    ]),

    topic(2, "Industrial sivilizatsiya", TEXT[2], [
        tf("Urbanizatsiya — shahar aholisi va shaharlar rolining ortishi.", "T", "Sanoat o'sishi bilan bog'liq."),
        tf("O'rta qatlam inqiloblarni islohotdan afzal ko'rgan.", "F", "Aksincha, islohotni afzal ko'rgan."),
        tf("Ayollar erkaklar bilan teng haq olgan.", "F", "Ularga kam haq to'langan."),
        tf("Parij XIX asr o'rtasidan boshlab qayta qurilgan.", "T", "1853-yildan keyin."),
        mcq("II Internatsional qachon tuzilgan?", ["1889-yil", "1871-yil", "1900-yil", "1914-yil"], "Ishchi partiyalari xalqaro uyushmasi."),
        mcq("1880-yilda Parij aholisi qancha edi?", ["2 million", "500 ming", "5 million", "10 million"], "30 yilda ikki baravar oshgan."),
        mcq("O'rta qatlamga kimlar kirgan?", ["Shifokor va huquqshunoslar", "Yirik bankirlar", "Krepostnoy dehqonlar", "Qirol xonadoni"], "\"Erkin kasb\" egalari."),
        mcq("Migratsiya nima?", ["Aholining ko'chishi", "Shaharning o'sishi", "Savdo boji", "Ish tashlash"], "Mamlakat ichida yoki tashqariga."),
    ], terms=[
        ("Urbanizatsiya", "shaharlar rolining ortishi"),
        ("Immigrant", "boshqa davlatdan ko'chib kelgan kishi"),
        ("Migratsiya", "aholining ko'chishi"),
    ], dates=[
        ("1853-yil", "Parijni qayta qurish boshlandi"),
        ("1889-yil", "II Internatsional tuzildi"),
    ]),
]
