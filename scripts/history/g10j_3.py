"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 15–19-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- To'rtinchi respublikada Sh. de Goll prezident bo'lmagan: u 1946-yil yanvarda hukumatdan ketgan, 1958-yilda qaytgan.
- J. Meyjor bosh vazirlikka 1990-yil noyabrda M. Tetcher iste'fosidan keyin partiya saylovi orqali kelgan.
- GFR 1949-yil 23-mayda Asosiy qonun bilan tuzilgan (darslikda 7-sentabr — bundestagning birinchi majlisi).
- J. Pompidu 1969-yil iyunda saylangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. 1945–1991-yillarda Yevropa va Shimoliy Amerika"

TEXT = {
    15: [
        "## Yevroatlantik sivilizatsiya",
        "G'arbiy Yevropa va Shimoliy Amerikani demokratiya, bozor iqtisodiyoti va inson huquqlari birlashtirdi. Urushdan keyin erkin saylov va parlament tiklandi. 1950-yillarda Germaniya Federativ Respublikasi va Italiyada tez o'sish \"iqtisodiy mo'jiza\" deb ataldi.",
        "## Umumiy farovonlik jamiyati",
        "1960-yillarda davlat aholiga pensiya, ishsizlik nafaqasi, bepul maktab va tibbiy yordamni kafolatladi. Shvetsiya, Norvegiya va Daniyada soliq hisobiga keng ijtimoiy yordam ko'rsatildi, bu \"skandinav modeli\" deyiladi.",
        "## 1960-yillar noroziliklari",
        "AQSHda qora tanlilar teng huquq uchun kurashdi. 1968-yil mayda Parij talabalari namoyishga chiqdi, ularga ishchilar qo'shildi. Yoshlar urush va adolatsizlikka qarshi edi. Fransiya hukumati ish haqini oshirishga majbur bo'ldi, keyingi yili prezident de Goll iste'foga chiqdi.",
        "## Neokonservativ burilish",
        "1970-yillardagi inqirozdan keyin ko'p mamlakatda konservatorlar g'alaba qozondi. AQSHda Reygan, Britaniyada Tetcher soliqni kamaytirib, davlatning iqtisodga aralashuvini qisqartirdi.",
        "## Ilmiy-texnik inqilob",
        "1940–1950-yillarda atom energetikasi, raketa va televideniye, 1970-yillardan esa kompyuter va aloqa tez rivojlandi. Sotsiolog Daniel Bell axborot va xizmatlar sanoatdan muhimroq bo'lgan yangi jamiyatni postindustrial jamiyat deb atadi. Robot va elektronika mehnat unumini oshirdi, odamlarning kasbi va turmushi ham o'zgardi.",
    ],
    16: [
        "## Sharqiy Yevropada yangi tuzum",
        "Urushdan keyin Sharqiy Yevropada avval turli partiyalardan iborat hukumatlar tuzildi. 1947–1948-yillarda sovet qo'shinlari va Moskva yordamida hokimiyat kommunistlar qo'liga o'tdi. Korxonalar davlatlashtirildi, boshqa partiyalar siqib chiqarildi. Iqtisod sovet namunasi bo'yicha qayta qurildi.",
        "## Sovuq urush",
        "SSSR va AQSH o'rtasidagi ochiq jangsiz, ammo keskin raqobat \"sovuq urush\" deb ataladi. Yevropa ikki lagerga bo'lindi. 1947-yilda AQSH Yevropani tiklash uchun Marshall rejasini taklif qildi, SSSR esa ittifoqchilariga unda qatnashishni taqiqladi.",
        "## Ikki blok",
        "1949-yil yanvarda sotsialistik davlatlar O'zaro iqtisodiy yordam kengashini tuzdi. O'sha yil aprelda G'arb davlatlari NATO harbiy ittifoqini tashkil etdi. 1955-yilda SSSR va ittifoqchilari Varshava Shartnomasi Tashkilotini tuzdi. Ikki tomon yadro qurolini ko'paytirdi. Butun dunyo yangi urush xavfi ostida yashadi.",
        "## Stalinizmning qoralanishi",
        "1956-yil fevralda KPSS XX syezdida Nikita Xrushchyov Stalin shaxsiga sig'inishni va qatag'onlarni fosh qildi. Bu Polsha va Vengriyada erkinlik talablarini kuchaytirdi.",
        "## Inqiroz",
        "Rejali iqtisodiyot va bir partiya hokimiyati rivojlanishga to'sqinlik qildi. 1985-yildan boshlangan oshkoralik tuzumning jinoyatlarini ochdi. 1989-yilda Sharqiy Yevropada kommunistik rejimlar birin-ketin qulab, sotsialistik tizim tugadi. 1991-yilda Varshava Shartnomasi ham bekor qilindi.",
    ],
    17: [
        "## Urushdan keyingi yuksalish",
        "Urush AQSH hududini vayron qilmadi, aksincha, sanoatini kuchaytirdi. Mamlakat iqtisodiy va harbiy jihatdan dunyoning eng qudratli davlatiga aylandi. 1950-yillarda ko'pchilik oila avtomobil va televizorli bo'ldi.",
        "## Eyzenhauer va Kennedi",
        "1952-yilda prezident bo'lgan general Duayt Eyzenhauer ijtimoiy dasturlarni saqlab qoldi. 1960-yilda saylangan Jon Kennedi \"Yangi marralar\" dasturini ilgari surdi, 1962-yilgi Karib inqirozini tinch hal qildi. U 1963-yil 22-noyabrda Dallasda o'ldirildi. Uning o'rnini Lindon Jonson egallab, qashshoqlikka qarshi kurash dasturini boshladi.",
        "## Fuqarolik huquqlari",
        "Qora tanlilar maktab, transport va saylovda kamsitilardi. Martin Lyuter King zo'ravonliksiz kurashga boshchilik qildi. 1964-yilda kamsitishni taqiqlovchi qonun qabul qilindi, King Nobel mukofotini oldi, ammo 1968-yil 4-aprelda Memfisda o'ldirildi.",
        "## Niksondan Reygangacha",
        "Richard Nikson Vyetnamdan qo'shinni olib chiqdi, lekin Uotergeyt mojarosi sabab 1974-yilda iste'fo berdi. Jimmi Karter davrida Eron inqilobi AQSH obro'siga zarba bo'ldi. 1980-yilda saylangan Ronald Reygan soliqlarni kamaytirdi, uning siyosati \"reyganomika\" deb ataldi.",
        "## Tashqi siyosat",
        "AQSH SSSR bilan raqobatda Koreya va Vyetnam urushlarida qatnashdi. 1973-yilda Parijda Vyetnam bo'yicha kelishuv imzolandi. 1991-yilda SSSR tarqalgach, AQSH yagona super davlatga aylandi.",
    ],
    18: [
        "## Britaniya: imperiyadan millatlar hamdo'stligiga",
        "Buyuk Britaniya urushdan g'olib chiqdi, ammo kuchi pasaydi. 1945-yilda saylovda leyboristlar g'alaba qozonib, temiryo'l va ko'mir sanoatini davlatlashtirdi, bepul sog'liqni saqlash tizimini yaratdi. Mustamlakalar birin-ketin mustaqil bo'ldi. Sanoat boshqa yirik davlatlardan sekinroq o'sdi. 1947-yilda Hindiston ham ozod bo'ldi.",
        "## \"Temir xonim\"",
        "1979-yilda Margaret Tetcher Britaniyaning birinchi ayol bosh vaziri bo'ldi. U inflyatsiyaga qarshi kurashdi, davlat korxonalarini xususiylashtirdi, kasaba uyushmalari ta'sirini cheklab, xususiy tashabbusni qo'lladi. 1982-yilda Folklend orollari uchun urushda Argentina yengildi. 1990-yilda uning o'rnini Jon Meyjor egalladi.",
        "## Fransiya: To'rtinchi respublika",
        "1946-yilda Fransiyada To'rtinchi respublika tuzildi. Hukumatlar tez-tez almashdi, Vyetnam va Jazoirdagi urushlar mamlakatni holdan toydirdi. 1954-yilda qo'shinlar Vyetnamdan chiqib ketdi.",
        "## Beshinchi respublika",
        "1958-yilda Sharl de Goll hokimiyatga qaytib, prezident vakolati kuchli bo'lgan yangi konstitutsiyani qabul qildirdi. 1962-yilda Jazoir mustaqil bo'ldi. De Goll mustaqil tashqi siyosat yuritdi, biroq 1968-yilgi talabalar noroziligidan keyin, 1969-yilda iste'foga chiqdi.",
        "## Mitteran davri",
        "1981-yilda birinchi sotsialist prezident Fransua Mitteran saylandi. U banklarni davlatlashtirdi, lekin keyinroq tejamkorlik siyosatiga o'tdi. 1988-yilda ikkinchi muddatga saylanib, Yevropa birligini mustahkamlash uchun Germaniya bilan yaqin hamkorlik qildi.",
    ],
    19: [
        "## Bo'lingan Germaniya",
        "Taslim bo'lgan Germaniya va Berlin to'rt okkupatsiya zonasiga bo'lindi. Millionlab odam uysiz va och edi. 1949-yilda g'arbiy zonalarda Germaniya Federativ Respublikasi (GFR), oktabrda sharqda Germaniya Demokratik Respublikasi (GDR) tuzildi.",
        "## \"Nemis mo'jizasi\"",
        "GFR kansleri Konrad Adenauer G'arb bilan yaqinlashdi, 1955-yilda mamlakat NATOga kirdi. Marshall rejasi yordami, yangi texnika va Lyudvig Erhard islohotlari iqtisodni tez tikladi. GDR esa SSSRga qaram edi, ko'p odam g'arbga qochdi. 1961-yilda Berlin devori qurildi. U ikki Germaniyani qariyb o'ttiz yil ajratib turdi.",
        "## Birlashish",
        "1989-yil 9-noyabrda Berlin devori ochildi. Kansler Gelmut Kol muzokaralarni muvaffaqiyatli olib bordi va 1990-yil 3-oktabrda Germaniya birlashdi.",
        "## Italiya",
        "1946-yilgi referendumda Italiya monarxiyadan voz kechib, respublika bo'ldi. Bosh vazir Alchide de Gasperi mamlakatni Marshall rejasi va NATOga olib kirdi. 1957-yilda Rimda Yevropa iqtisodiy hamjamiyati shartnomasi imzolandi. 1950-yillar oxirida sanoat tez o'sdi, lekin janub kambag'al bo'lib qoldi. \"Fiat\" kabi kompaniyalar mahsuloti butun dunyoga sotildi.",
        "## Italiya muammolari",
        "1970–1980-yillarda iqtisodiy inqiroz, terrorizm va mafiya mamlakatni qiynadi, hukumatlar tez-tez almashdi. 1980–1990-yillarda mafiyaga qarshi keng kurash boshlandi.",
    ],
}

TOPICS = [
    topic(15, "G'arbiy Yevropa va Shimoliy Amerika mamlakatlari rivojlanishining asosiy yo'nalishlari", TEXT[15], [
        tf("\"Skandinav modeli\" keng ijtimoiy yordamga asoslangan.", "T", "Shvetsiya, Norvegiya, Daniya."),
        tf("Neokonservatorlar davlat aralashuvini kuchaytirgan.", "F", "Uni qisqartirgan."),
        tf("\"Postindustrial jamiyat\" atamasini Daniel Bell qo'llagan.", "T", "Axborot jamiyati haqida."),
        tf("1968-yilgi Parij namoyishlarini fermerlar boshlagan.", "F", "Talabalar boshlagan."),
        mcq("Qaysi mamlakat \"iqtisodiy mo'jiza\"ni boshdan kechirgan?", ["GFR", "GDR", "Polsha", "SSSR"], "Italiya ham."),
        mcq("Neokonservatizm vakili kim?", ["Reygan", "Mitteran", "Xrushchyov", "Martin Lyuter King"], "Tetcher ham."),
        mcq("Postindustrial jamiyatda nima ustuvor?", ["Axborot va xizmatlar", "Qo'l mehnati", "Dehqonchilik", "Ovchilik"], "Sanoat ikkinchi o'ringa tushadi."),
        mcq("Umumiy farovonlik jamiyatining belgisi qaysi?", ["Pensiya va nafaqalar", "Harbiy diktatura", "Yagona partiya", "Krepostnoylik"], "Davlat kafolati."),
    ], terms=[
        ("Postindustrial jamiyat", "axborotga asoslangan jamiyat"),
        ("Liberal demokratiya", "erkin saylov va huquqlar kafolatlangan tuzum"),
        ("Referendum", "umumxalq ovoz berishi"),
    ], dates=[("1968-yil may", "Parij talabalari namoyishlari")], people=[
        ("Daniel Bell", "amerikalik sotsiolog"),
        ("Ronald Reygan", "AQSH prezidenti"),
        ("Margaret Tetcher", "Britaniya bosh vaziri"),
    ]),

    topic(16, "SSSR va Sharqiy Yevropa mamlakatlari rivojlanishining asosiy yo'nalishlari", TEXT[16], [
        tf("NATO 1949-yilda tuzilgan.", "T", "Aprel oyida."),
        tf("Varshava Shartnomasi Tashkiloti AQSH boshchiligida edi.", "F", "SSSR boshchiligida."),
        tf("Xrushchyov Stalin shaxsiga sig'inishni qoralagan.", "T", "XX syezdda, 1956-yil."),
        tf("Sharqiy Yevropa davlatlari Marshall rejasidan to'liq foydalangan.", "F", "SSSR ruxsat bermagan."),
        mcq("Varshava Shartnomasi Tashkiloti qachon tuzildi?", ["1955-yil", "1949-yil", "1947-yil", "1961-yil"], "NATOga javoban."),
        mcq("Sovuq urush nima?", ["Ochiq jangsiz qarama-qarshilik", "Qishki janglar", "Savdo shartnomasi", "Fuqarolar urushi"], "AQSH va SSSR o'rtasida."),
        mcq("Marshall rejasini qaysi davlat taklif qildi?", ["AQSH", "SSSR", "Polsha", "Fransiya"], "1947-yilda."),
        mcq("Sharqiy Yevropada kommunistik rejimlar qachon quladi?", ["1989-yil", "1956-yil", "1968-yil", "1975-yil"], "Birin-ketin."),
    ], terms=[
        ("Sovuq urush", "AQSH va SSSR bloklari raqobati"),
        ("NATO", "Shimoliy Atlantika shartnomasi tashkiloti"),
        ("Shaxsga sig'inish", "rahbarni haddan tashqari ulug'lash"),
    ], dates=[
        ("1947-yil", "Marshall rejasi"),
        ("1949-yil", "NATO tuzildi"),
        ("1956-yil", "KPSS XX syezdi"),
    ], people=[("Nikita Xrushchyov", "SSSR rahbari, 1953–1964")]),

    topic(17, "AQSH: yangi liderning paydo bo'lishi", TEXT[17], [
        tf("Martin Lyuter King zo'ravonliksiz kurash tarafdori edi.", "T", "Nobel mukofoti sohibi."),
        tf("Kennedi ikki muddat to'liq prezident bo'lgan.", "F", "1963-yilda o'ldirilgan."),
        tf("\"Reyganomika\" soliqlarni kamaytirishni ko'zda tutgan.", "T", "1980-yillar siyosati."),
        tf("Nikson Uotergeyt sababli iste'fo bergan.", "T", "1974-yil avgustda."),
        mcq("Kennedi qayerda o'ldirildi?", ["Dallasda", "Memfisda", "Vashingtonda", "Bostonda"], "1963-yil 22-noyabr."),
        mcq("Vyetnam bo'yicha kelishuv qachon imzolandi?", ["1973-yil", "1963-yil", "1953-yil", "1989-yil"], "Parijda."),
        mcq("\"Yangi marralar\" kimning dasturi?", ["Kennedi", "Karter", "Nikson", "Eyzenhauer"], "1960-yil saylovi."),
        mcq("1979-yilda AQSH obro'siga nima zarba berdi?", ["Eron inqilobi", "Suvaysh inqirozi", "Koreya urushi", "Berlin devori"], "Karter davrida."),
    ], terms=[
        ("Uotergeyt", "Niksonning iste'fosiga sabab bo'lgan mojaro"),
        ("Afroamerikalik", "kelib chiqishi Afrikadan bo'lgan amerikalik"),
        ("Super davlat", "dunyo siyosatiga hal qiluvchi ta'sir etuvchi davlat"),
    ], dates=[
        ("1963-yil 22-noyabr", "Kennedi o'ldirildi"),
        ("1964-yil", "Fuqarolik huquqlari qonuni"),
        ("1968-yil 4-aprel", "King o'ldirildi"),
    ], people=[
        ("Jon Kennedi", "AQSH prezidenti, 1961–1963"),
        ("Martin Lyuter King", "tenglik harakati yetakchisi"),
        ("Richard Nikson", "AQSH prezidenti, 1969–1974"),
        ("Jimmi Karter", "AQSH prezidenti, 1977–1981"),
    ]),

    topic(18, "Buyuk Britaniya va Fransiya: yangi Yevropani qurish", TEXT[18], [
        tf("Margaret Tetcher Britaniyaning birinchi ayol bosh vaziri.", "T", "1979-yildan."),
        tf("Folklend urushida Argentina g'olib chiqqan.", "F", "Britaniya yutgan."),
        tf("Jazoir 1962-yilda mustaqil bo'lgan.", "T", "De Goll davrida."),
        tf("Beshinchi respublikada prezident vakolati kuchsiz.", "F", "Kuchaytirilgan."),
        mcq("Beshinchi respublika qachon tuzildi?", ["1958-yil", "1946-yil", "1968-yil", "1981-yil"], "De Goll konstitutsiyasi."),
        mcq("Fransiyaning birinchi sotsialist prezidenti kim?", ["Mitteran", "Pompidu", "Shirak", "De Goll"], "1981-yilda saylangan."),
        mcq("Tetcher nimaga qarshi birinchi navbatda kurashdi?", ["Inflyatsiyaga", "Xususiy mulkka", "Savdoga", "Monarxiyaga"], "\"Tetcherizm\" asosi."),
        mcq("Leyboristlar 1945-yildan keyin nima qildi?", ["Sanoatning bir qismini davlatlashtirdi", "Monarxiyani tugatdi", "NATOdan chiqdi", "Yangi mustamlaka oldi"], "Bepul tibbiyot ham joriy etildi."),
    ], terms=[
        ("Tetcherizm", "xususiylashtirish va erkin bozor siyosati"),
        ("Natsionalizatsiya", "mulkni davlatga o'tkazish"),
        ("Inflyatsiya", "pul qadrsizlanishi"),
    ], dates=[
        ("1958-yil", "Beshinchi respublika"),
        ("1979-yil", "Tetcher bosh vazir"),
        ("1982-yil", "Folklend urushi"),
    ], people=[
        ("Margaret Tetcher", "\"Temir xonim\", bosh vazir"),
        ("Sharl de Goll", "Beshinchi respublika asoschisi"),
        ("Fransua Mitteran", "Fransiya prezidenti, 1981–1995"),
    ]),

    topic(19, "Germaniya va Italiya: mag'lubiyatdan keyingi taraqqiyot", TEXT[19], [
        tf("Germaniya 1990-yil 3-oktabrda birlashgan.", "T", "Gelmut Kol davrida."),
        tf("GDR g'arbiy zonalarda tuzilgan.", "F", "Sovet zonasida, sharqda."),
        tf("Italiya 1946-yilda respublika bo'lgan.", "T", "Referendum natijasida."),
        tf("\"Italiya mo'jizasi\"dan avvalo janub foyda ko'rgan.", "F", "Sanoatli shimol."),
        mcq("GFRning birinchi kansleri kim?", ["Adenauer", "Erhard", "Kol", "De Gasperi"], "1949–1963-yillar."),
        mcq("Berlin devori qachon qurildi?", ["1961-yil", "1949-yil", "1955-yil", "1989-yil"], "Sovuq urush ramzi."),
        mcq("\"Nemis mo'jizasi\" otasi deb kim tan olinadi?", ["Lyudvig Erhard", "Vilgelm II", "Robert Shuman", "Mussolini"], "Iqtisod vaziri, keyin kansler."),
        mcq("1957-yilda Rimda nima imzolandi?", ["Yevropa iqtisodiy hamjamiyati shartnomasi", "NATO shartnomasi", "Varshava shartnomasi", "Versal shartnomasi"], "Oltita davlat."),
    ], terms=[
        ("Okkupatsiya zonasi", "g'olib davlat boshqargan hudud"),
        ("Mafiya", "yashirin jinoiy tashkilot"),
        ("Kansler", "Germaniya hukumati rahbari"),
    ], dates=[
        ("1949-yil", "GFR va GDR tuzildi"),
        ("1989-yil 9-noyabr", "Berlin devori ochildi"),
        ("1990-yil 3-oktabr", "Germaniya birlashdi"),
    ], people=[
        ("Konrad Adenauer", "GFR kansleri"),
        ("Gelmut Kol", "birlashtiruvchi kansler"),
        ("Alchide de Gasperi", "Italiya bosh vaziri"),
    ]),
]
