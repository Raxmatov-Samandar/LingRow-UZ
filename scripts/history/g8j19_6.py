"""8-sinf «Jahon tarixi» (2019) — IV bob, 20–22-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- «Muqaddas ittifoq» 1815-yil sentabrda Parijda tuzilgan (darslikda Vena kongressida).
- Mashinalar «150 million odam mehnatini bajargan» va Hindiston aholisi «300 million» degan sonlar shubhali — kiritilmadi.
- Shimoliy Germaniya ittifoqi 1867-yilda rasman tashkil topgan (darslikda faqat 1866 aytilgan).
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. 1800–1870-yillarda Yevropa va Amerika mamlakatlari"

TEXT = {
    20: [
        "## Sanoat to'ntarishi",
        "XIX asrda Buyuk Britaniyada to'qimachilik, metallurgiya va mashinasozlik jadal rivojlandi. Bug' mashinasi asosiy kuchga, toshko'mir asosiy yoqilg'iga aylandi. 1825-yilda dunyodagi birinchi jamoat temiryo'li ochildi. 40-yillarga kelib mashinalar mashina yordamida yasala boshladi — sanoat to'ntarishi tugadi. Mamlakat \"dunyo ustaxonasi\" deb nom oldi.",
        "## 1832-yilgi islohot",
        "Sanoat burjuaziyasi parlamentda o'z o'rnini talab qildi. 1832-yilgi parlament islohoti yirik sanoat shaharlariga deputatlik o'rinlari berdi, quyi palataning roli oshdi: hukumat endi uning oldida javobgar bo'ldi. Keyinroq fabrikalarda 9 yoshgacha bo'lgan bolalar mehnati taqiqlandi.",
        "## Chartistlar",
        "Ishchilar saylov huquqini olmadi. 1836-yilda Londonda ishchi assotsiatsiyasi tuzilib, parlamentga uch marta xartiya — petitsiya topshirdi. Barcha erkaklarga saylov huquqini talab qilgan bu kurash chartistlar harakati deb ataldi. U yengilgan bo'lsa ham, 1867-yilgi ikkinchi islohot shaharlardagi uy egasi yoki ijarachi erkaklarga ovoz berish huquqini berdi.",
        "## Mustamlakalar",
        "Kuchli flot va dengiz bazalariga tayangan Britaniya XIX asr o'rtasida eng yirik mustamlakachi davlat edi; mustamlakalarining eng kattasi Hindiston bo'lgan. Yevropadan ko'chib borganlar joylashgan Kanada, Avstraliya va Yangi Zelandiya \"oq mustamlakalar\" deb atalardi.",
        "## Dominion",
        "Oq mustamlakalar o'zini o'zi boshqarish uchun kurashdi. 1867-yilda Kanada birinchi bo'lib dominion — ichki ishlarida mustaqil qaram davlat maqomini oldi. Britaniyada huquqiy davlat va fuqarolik jamiyati asoslari ham shu davrda mustahkamlandi.",
    ],
    21: [
        "## Birinchi imperiya",
        "1804-yilda Senat Napoleonni fransuzlar imperatori deb e'lon qildi. 1805-yilda u Austerlis yonida Rossiya va Avstriya qo'shinlarini yengdi. Britaniyani iqtisodiy bo'g'ish uchun \"qit'a qamali\" joriy etilib, qaram davlatlarga u bilan savdo qilish taqiqlandi. 1807-yilgi Tilzit sulhiga ko'ra bunga Rossiya ham qo'shildi.",
        "## Rossiyaga yurish va qulash",
        "1812-yilda Napoleon Rossiyaga bostirib kirdi. 7-sentabrda Borodino jangidan keyin Moskvani egalladi, biroq tartibsizlik va ta'minot yetishmasligi uni chekinishga majbur qildi; Kutuzov armiyasi uni ta'qib etdi. 1813-yilda Leypsig yonidagi \"Xalqlar jangi\"da yengilgan Napoleon 1814-yilda taxtdan tushirilib, Elba oroliga surgun qilindi.",
        "## Yuz kun va Vaterloo",
        "1815-yil martda u qaytib kelib, yuz kun hukmronlik qildi. Vaterloo jangida uzil-kesil yengilgach, Muqaddas Yelena oroliga jo'natildi va 1821-yilda o'sha yerda vafot etdi. Vena kongressi (1814–1815) Yevropa chegaralarini qayta belgiladi. 1815-yilda Rossiya, Avstriya va Prussiya inqiloblarga qarshi \"Muqaddas ittifoq\" tuzdi.",
        "## Iyul monarxiyasi",
        "1830-yil iyulida qirol Karl X parlamentni tarqatgani uchun Parijda inqilob bo'ldi. Taxtga Lui Filipp keldi, matbuot va so'z erkinligi e'lon qilindi, saylovchilar soni biroz oshdi.",
        "## 1848-yil va Ikkinchi imperiya",
        "Hosilsizlik, qimmatchilik va ishsizlik 1848-yil fevral inqilobini keltirib chiqardi, Ikkinchi Respublika e'lon qilindi. Prezident etib Napoleonning jiyani Lui Napoleon saylandi. 1852-yil 2-dekabrda u Napoleon III nomi bilan imperator bo'ldi.",
    ],
    22: [
        "## Germaniyada inqilob",
        "XIX asr o'rtasida Germaniya hamon tarqoq bo'lib, feodal tartiblar sanoatga xalaqit berardi. 1847-yilgi inqiroz ishsizlik va qimmatchilikni kuchaytirdi. 1848-yilda Fransiyadagi inqilob ta'sirida Berlinda barrikada janglari bo'ldi. Prussiya qiroli parlament va konstitutsiya va'da qildi, keyin inqilobni bostirdi, lekin konstitutsiya saqlanib qoldi.",
        "## Italiyaning birlashishi",
        "Italiya yerlarining bir qismi Avstriya qo'l ostida edi. Pyemont bosh vaziri Kamillo Kavur Fransiya yordami bilan avstriyaliklarni yengdi. 1860-yilda xalq qahramoni Juzeppe Garibaldi ko'ngillilari bilan Sitsiliya va Neapolni ozod qildi. 1861-yilda Italiya qirolligi e'lon qilindi.",
        "## Birlashishning yakuni",
        "Italiyada konstitutsion monarxiya va ikki palatali parlament o'rnatildi. 1866-yilda Venetsiya, 1870-yilda Rim qo'shib olinib, birlashish yakunlandi. Kavur, Garibaldi va \"Yosh Italiya\" jamiyati rahbari Juzeppe Madzini milliy qahramon hisoblanadi.",
        "## Bismark siyosati",
        "Germaniyani birlashtirishga eng kuchli nemis davlati — Prussiya boshchilik qildi. Uning hukumati rahbari Otto fon Bismark qat'iyatli siyosatchi edi. 1866-yilda Prussiya Avstriyani yengib, uni nemis ishlaridan chetlatdi.",
        "## Shimoliy Germaniya ittifoqi",
        "Shundan so'ng 1867-yilda Prussiya yetakchiligida Shimoliy Germaniya ittifoqi tuzildi, Bismark uning kansleri bo'ldi. Ittifoq konstitutsiyasi keyingi Germaniya imperiyasi konstitutsiyasiga asos bo'lib, 1919-yilgacha amal qildi. To'la birlashishga asosiy to'siq Fransiya edi, Prussiya u bilan urushga tayyorlana boshladi.",
    ],
}

TOPICS = [
    topic(20, "1800–1870-yillarda Buyuk Britaniya", TEXT[20], [
        tf("Buyuk Britaniyada sanoat to'ntarishi XIX asrning 40-yillarida tugadi.", "T", "Mashinalar mashina yordamida yasala boshladi."),
        tf("1832-yilgi islohot barcha ishchilarga saylov huquqi berdi.", "F", "Ishchilar bu huquqni olmadi, shuning uchun chartistlar harakati boshlandi."),
        tf("Kanada 1867-yilda to'la mustaqil respublikaga aylandi.", "F", "U dominion maqomini oldi."),
        tf("Birinchi temiryo'lda poyezd soatiga 20 kilometr tezlikda yurgan.", "N", "Matnda tezlik aytilmagan."),
        mcq("Dunyodagi birinchi jamoat temiryo'li qachon ochildi?", ["1825-yilda", "1816-yilda", "1832-yilda", "1867-yilda"], "Buyuk Britaniyada."),
        mcq("Chartistlar asosan nimani talab qildi?", ["barcha erkaklarga saylov huquqini", "qirolni almashtirishni", "temiryo'lni yopishni", "Kanadani ozod qilishni"], "Talab xartiyalarda bayon qilingan."),
        mcq("Dominion nima?", ["o'zini o'zi boshqaradigan qaram davlat", "dengiz bazasi", "parlament palatasi", "fabrika turi"], "Masalan, Kanada 1867-yildan."),
        mcq("Islohotdan keyin hukumat kimning oldida javobgar bo'ldi?", ["quyi palata", "cherkov", "banklar", "harbiy flot"], "Quyi palata hukumatga ishonchsizlik bildira olardi."),
    ], terms=[("Dominion", "o'zini o'zi boshqaradigan qaram davlat"), ("Chartistlar", "umumiy saylov huquqi uchun kurashgan ishchilar"), ("Konsentratsiya", "bir joyga to'planish")],
        dates=[("1825", "birinchi jamoat temiryo'li"), ("1832", "birinchi parlament islohoti"), ("1867", "ikkinchi islohot; Kanada dominion")]),
    topic(21, "1800–1870-yillarda Fransiya", TEXT[21], [
        tf("\"Xalqlar jangi\" 1813-yilda Leypsig yonida bo'ldi.", "T", "Unda Napoleon yengildi."),
        tf("Vaterloodan keyin Napoleon Elba oroliga jo'natildi.", "F", "U Muqaddas Yelena oroliga surgun qilindi."),
        tf("1830-yilgi inqilob Fransiyada respublika o'rnatdi.", "F", "Taxtga Lui Filipp keldi, monarxiya saqlandi."),
        tf("Borodino jangida 80 ming kishi halok bo'ldi.", "N", "Matnda qurbonlar soni yo'q."),
        mcq("\"Qit'a qamali\" qaysi davlatga qarshi qaratilgan edi?", ["Buyuk Britaniyaga", "Rossiyaga", "Avstriyaga", "Ispaniyaga"], "Maqsad Britaniyani iqtisodiy bo'ysundirish edi."),
        mcq("Napoleon III qachon imperator bo'ldi?", ["1852-yilda", "1804-yilda", "1830-yilda", "1848-yilda"], "1852-yil 2-dekabrda."),
        mcq("\"Muqaddas ittifoq\" a'zolari kimlar?", ["Rossiya, Avstriya, Prussiya", "Fransiya, Angliya, Ispaniya", "Italiya, Gollandiya, Shvetsiya", "Rossiya, Fransiya, Turkiya"], "1815-yilda uch monarx tuzgan."),
        mcq("Napoleon 1805-yilda qayerda g'alaba qozondi?", ["Austerlisda", "Borodinoda", "Vaterlooda", "Leypsigda"], "Rossiya va Avstriya ustidan."),
    ], terms=[("Qit'a qamali", "Britaniya bilan savdoni taqiqlash siyosati"), ("Senz", "saylov huquqini cheklovchi shart"), ("Kontributsiya", "mag'lub davlat to'laydigan to'lov")],
        dates=[("1804", "Birinchi imperiya"), ("1812", "Rossiyaga yurish"), ("1815", "Vaterloo jangi"), ("1830", "Iyul inqilobi"), ("1848", "Ikkinchi Respublika"), ("1852", "Ikkinchi imperiya")],
        people=[("Napoleon I", "fransuzlar imperatori"), ("Mixail Kutuzov", "rus qo'mondoni"), ("Lui Filipp", "Iyul monarxiyasi qiroli"), ("Napoleon III", "Ikkinchi imperiya hukmdori")]),
    topic(22, "1800–1870-yillarda Germaniya va Italiya", TEXT[22], [
        tf("Italiya qirolligi 1861-yilda e'lon qilindi.", "T", "Birlashish 1870-yilda yakunlandi."),
        tf("Garibaldi Avstriya qo'shiniga xizmat qilgan.", "F", "U Italiyani birlashtirish uchun kurashgan."),
        tf("1848-yilgi inqilob Germaniyani darhol birlashtirdi.", "F", "Inqilob bostirildi, birlashish keyin bo'ldi."),
        tf("Garibaldi 1860-yilda Sitsiliyaga ming nafar ko'ngilli bilan tushgan.", "N", "Matnda ko'ngillilar soni aytilmagan."),
        mcq("Prussiya 1866-yilda qaysi davlatni yengdi?", ["Avstriyani", "Fransiyani", "Rossiyani", "Italiyani"], "Shundan keyin Shimoliy Germaniya ittifoqi tuzildi."),
        mcq("Rim Italiyaga qachon qo'shildi?", ["1870-yilda", "1860-yilda", "1861-yilda", "1866-yilda"], "Shu bilan birlashish yakunlandi."),
        mcq("\"Yosh Italiya\" jamiyatiga kim rahbarlik qilgan?", ["Juzeppe Madzini", "Kamillo Kavur", "Otto fon Bismark", "Lui Filipp"], "Madzini respublikachi arbob."),
        mcq("Germaniyani birlashtirishga qaysi davlat boshchilik qildi?", ["Prussiya", "Avstriya", "Bavariya", "Saksoniya"], "Bismark rahbarligida."),
    ], terms=[("Kansler", "Germaniyada hukumat rahbari"), ("Barrikada", "ko'chani to'suvchi himoya to'sig'i")],
        dates=[("1848", "Berlindagi inqilob"), ("1861", "Italiya qirolligi"), ("1866", "Prussiyaning Avstriya ustidan g'alabasi"), ("1870", "Rimning Italiyaga qo'shilishi")],
        people=[("Kamillo Kavur", "birlashish siyosatini yuritgan bosh vazir"), ("Juzeppe Garibaldi", "xalq qahramoni"), ("Otto fon Bismark", "Prussiya hukumati rahbari")]),
]
