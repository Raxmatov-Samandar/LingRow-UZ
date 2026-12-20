"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 9–14-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Avstriya-Vengriya imperatori 1914-yilda Frans Iosif I edi (darslikda Vilgelm II deb yozilgan).
- Gitler natsistlar partiyasiga 1921-yildan rahbarlik qilgan (darslikda 1919-yildan).
- Afrika milliy kongressi 1912-yilda Janubiy Afrikada tuzilgan (darslikda 1920-yil).
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Jahon urushlari oralig'ida: liberal demokratiya va diktaturalar"

TEXT = {
    9: [
        "## Ziddiyatlar",
        "AQSH va Germaniya tez kuchaygach, dunyo mustamlakalarini qayta bo'lish uchun raqobat keskinlashdi. 1882-yilda Germaniya, Avstriya-Vengriya va Italiya Uchlar ittifoqini tuzdi. 1904–1907-yillarda unga qarshi Buyuk Britaniya, Fransiya va Rossiya Antantani shakllantirdi. Har ikki tomon qurollanishni tezlashtirdi.",
        "## Urush boshlanishi",
        "1914-yil 28-iyunda Sarayevoda Avstriya-Vengriya taxti vorisi Frans Ferdinandni Gavrilo Prinsip otib o'ldirdi. 28-iyulda Avstriya-Vengriya Serbiyaga urush e'lon qildi, bir hafta ichida Yevropaning yirik davlatlari urushga kirdi. Yaponiya Antanta, Turkiya Germaniya tomonida qatnashdi.",
        "## Janglar",
        "Urush tez orada cho'zilib, askarlar xandaqlarda qoldi. 1916-yildagi Verden jangi o'n oy davom etib, yuz minglab odamni yo'q qildi va ma'nosiz qirg'in ramziga aylandi. 1917-yilda AQSH Antantaga qo'shildi, Rossiya esa inqilob sabab urushdan chiqdi. Urushda ilk bor tank, samolyot va zaharli gaz keng qo'llandi.",
        "## Yakun",
        "1918-yil 11-noyabrda Germaniya sulhga imzo chekdi. Urushda 38 davlat qatnashdi, 74 million kishi safarbar qilindi, taxminan 10 million askar halok bo'ldi, 20 milliondan ortig'i yaralandi.",
        "## Saboq",
        "To'rtta imperiya quladi. G'oliblar Germaniyani xo'rladi, bu qasos kayfiyatini uyg'otdi va yangi, yanada dahshatli urushga yo'l ochdi.",
    ],
    10: [
        "## Versal–Vashington tizimi",
        "1919-yil 28-iyunda Germaniya Versal shartnomasini imzoladi: u urush aybdori deb topildi, mustamlakalaridan ayrildi va tovon to'laydigan bo'ldi. Tinchlikni saqlash uchun Millatlar Ligasi tuzildi. 1921–1922-yillardagi Vashington konferensiyasi dengiz qurollarini cheklab, Tinch okeandagi masalalarni hal qildi.",
        "## Buyuk inqiroz",
        "1929-yil 24-oktabrda Nyu-York birjasida aksiyalar narxi quladi. Banklar yopildi, AQSHda sanoat ishlab chiqarishi deyarli ikki barobar kamaydi, 13 millionga yaqin kishi ishsiz qoldi. Inqiroz butun kapitalistik dunyoga tarqaldi. Minglab fermer xonavayron bo'ldi.",
        "## \"Yangi kurs\"",
        "1932-yilda saylangan Franklin Ruzvelt davlat yordamida iqtisodni tikladi: banklarni tartibga soldi, jamoat ishlari va ijtimoiy yordamni yo'lga qo'ydi. Tashqi siyosatda AQSH Yevropa ishlaridan chetda turishga — izolyatsionizmga amal qildi.",
        "## Buyuk Britaniya",
        "G'olib bo'lsa ham, Britaniya AQSHdan qarzdor bo'lib qoldi. Bosh vazir Chemberlen 1938-yilda Gitlerga yon berdi. 1940-yilda hukumatga Uinston Cherchill keldi. Iqtisod 1934-yildan tiklana boshladi, lekin avvalgi yetakchilik qaytmadi.",
        "## Fransiya",
        "Fransiya Elzas va Lotaringiyani qaytardi, ammo hududining bir qismi vayron bo'lgan edi. Inqirozdan sekin chiqdi, tajovuzkorlarga qarshi qat'iy turolmadi. Bu 1940-yilda Uchinchi respublika qulashiga olib keldi. Mamlakatni marshal Peten boshqargan qo'g'irchoq tuzum egalladi.",
    ],
    11: [
        "## Totalitarizm",
        "Totalitar davlat jamiyatning barcha sohasini nazorat qiladi: yagona partiya, yagona mafkura, ommaviy qatag'on. XX asrda bunday tuzumlar fashizm, natsizm va bolshevizm asosida paydo bo'ldi.",
        "## SSSR",
        "1917-yilda bolsheviklar hokimiyatni egalladi. Fuqarolar urushi va \"harbiy kommunizm\"dan so'ng 1921-yilda yangi iqtisodiy siyosat joriy etildi. 1922-yil 30-dekabrda SSSR tuzildi. Stalin davrida sanoat tez o'sdi, lekin majburiy kollektivlashtirish 1932–1933-yillarda millionlab odamni ochlikdan o'ldirdi. 1930-yillarda minglab begunoh odam qatag'on qilindi.",
        "## Italiya",
        "Benito Mussolini 1919-yilda fashistlar harakatini tuzdi. 1922-yil oktabrda \"Rimga yurish\"dan keyin qirol uni hukumat boshlig'i qildi. Italiya 1935–1936-yillarda Efiopiyani bosib oldi. Matbuot va parlament erkinligi yo'q qilindi.",
        "## Germaniya",
        "Veymar respublikasi inqiroz va Versal shartlari tufayli zaif edi. 1933-yil 30-yanvarda natsistlar yetakchisi Adolf Gitler reyxskansler bo'ldi va bir yildan keyin cheksiz hokimiyatga ega bo'ldi. U irqchilikni davlat siyosatiga aylantirib, mamlakatni urushga tayyorladi. Boshqa partiyalar taqiqlandi, muxoliflar konsentratsion lagerlarga tashlandi.",
        "## Yaponiya va ittifoq",
        "Yaponiyada hokimiyatni militaristlar egallab, Xitoyga hujum qildi. 1936–1937-yillarda Germaniya, Yaponiya va Italiya \"Antikomintern pakti\"da birlashdi. \"Berlin–Rim–Tokio\" ittifoqi yangi urush o'chog'i edi. Shu tarzda tajovuzkor davlatlar bloki shakllandi.",
    ],
    12: [
        "## Osiyoda milliy uyg'onish",
        "Birinchi jahon urushidan keyin Turkiya, Eron, Afg'oniston, Xitoy va Hindistonda milliy-ozodlik harakatlari kuchaydi.",
        "## Turkiya",
        "Yengilgan Usmoniylar imperiyasi yerlarini Antanta bo'lib olmoqchi edi. General Mustafo Kamol xalqni kurashga boshladi va 1922-yilda mamlakatni ozod qildi. Sulton taxtdan tushirildi, 1923-yilgi Lozanna shartnomasi Turkiya mustaqilligini tan oldi, 29-oktabrda respublika e'lon qilindi. Kamol prezident sifatida xalifalikni tugatdi, dunyoviy sud va maktabni joriy qildi, 1928-yilda lotin alifbosiga o'tdi. Xalq unga Otaturk — \"turklar otasi\" familiyasini berdi.",
        "## Xitoy",
        "1919-yil 4-mayda Pekin talabalari chet davlatlarga yon berishga qarshi namoyishga chiqdi. Sun Yatsen mamlakatni birlashtirishga urindi. 1928-yilda Gomindan hukumati Xitoyni rasman birlashtirdi, lekin kommunistlar bilan uzoq fuqarolar urushi boshlandi. Kommunistlarga Mao Szedun yetakchilik qildi. 1931-yilda Yaponiya Manjuriyani bosib olib, u yerda qo'g'irchoq davlat tuzdi.",
        "## Hindiston",
        "Inglizlar va'da qilgan o'zini o'zi boshqarishni bermadi. Maxatma Gandi zo'ravonliksiz qarshilik yo'lini taklif etdi: ingliz mollari va idoralarini boykot qilish, adolatsiz qonunga bo'ysunmaslik. 1930-yilda u tuz yakkahokimligiga qarshi \"Tuz yurishi\"ni o'tkazdi. Millionlab odam bu harakatga qo'shildi. Mustaqillik esa faqat 1947-yilda qo'lga kiritildi.",
    ],
    13: [
        "## Shimoliy Afrika",
        "Buyuk Britaniya 1922-yilda Misr mustaqilligini tan oldi, 1923-yilgi konstitutsiya uni monarxiya deb belgiladi. Jazoir, Tunis va Marokash Fransiyaga qaram bo'lib qoldi. U yerda Farhod Abbos, Habib Burg'iba va Abdul Karim ozodlik harakatlarini boshqardi. Liviyada qarshilik rahbari Umar Muxtor 1931-yilda italyanlar tomonidan qatl etildi.",
        "## Tropik Afrika",
        "Yevropaliklar temiryo'l, port, kasalxona va maktab qurdi, ammo ular avvalo mustamlaka ehtiyojlariga xizmat qilardi. Aholining ko'pi avvalgidek jamoa bo'lib, qadimiy usulda dehqonchilik va chorvachilik bilan yashadi. Qabila boshliqlarining ta'siri kuchli edi. Bir hosilga asoslangan xo'jalik qit'ani tashqi bozorga qaram qildi.",
        "## Panafrikanizm",
        "Dunyodagi barcha afrikaliklarning birligi g'oyasi panafrikanizm deb ataladi. Birinchi konferensiya 1900-yilda Londonda, kongress 1919-yilda Parijda o'tdi. 1926-yilda Millatlar Ligasi qullikka qarshi konvensiya qabul qildi.",
        "## Janubiy Afrika",
        "1910-yilda Janubiy Afrika Ittifoqi tuzildi. Uning qonunlari qora tanlilarni saylov va yerdan mahrum qildi. Shunga javoban 1912-yilda Afrika milliy kongressi tuzildi. Keyinchalik u irqchilikka qarshi kurashning asosiy kuchiga aylandi.",
        "## Ikkinchi jahon urushi ta'siri",
        "Yuz minglab afrikalik mustamlakachilar armiyasida jang qildi. Ular ozodlik haqidagi so'zlarni eshitib qaytdi va mustaqillik kurashining faol ishtirokchisiga aylandi.",
    ],
    14: [
        "## Urushga yo'l",
        "Germaniya 1938-yilda Avstriyani qo'shib oldi. O'sha yili Myunxenda Britaniya va Fransiya Chexoslovakiyaning Sudet viloyatini Gitlerga berishga rozi bo'ldi. 1939-yil 23-avgustda SSSR va Germaniya o'zaro hujum qilmaslik shartnomasini imzoladi.",
        "## Boshlanishi",
        "1939-yil 1-sentabrda Germaniya Polshaga hujum qildi. 1940-yilda Fransiya taslim bo'ldi, 1941-yil 22-iyunda SSSRga, 7-dekabrda Yaponiya AQSHning Pyorl-Harbor bazasiga hujum qildi. AQSH, SSSR va Buyuk Britaniya antigitler koalitsiyasini tuzdi. Ikki kundan keyin Buyuk Britaniya va Fransiya urush e'lon qildi.",
        "## Burilish va g'alaba",
        "Stalingrad va Kursk janglari burilish yasadi. 1944-yil 6-iyunda ittifoqchilar Normandiyaga tushib, ikkinchi frontni ochdi. 1945-yil may boshida Berlin olindi, Germaniya so'zsiz taslim bo'ldi. Avgustda AQSH Xirosima va Nagasakiga atom bombasi tashladi. 2-sentabrda Yaponiya ham taslim bo'lib, urush tugadi.",
        "## Oqibatlar",
        "Urushda 60 milliondan ortiq odam halok bo'ldi. Natsistlar 6 millionga yaqin yahudiyni qirdi, bu fojia Holokost deyiladi. Nyurnberg va Tokio sudlari urush jinoyatchilarini jazoladi. Yevropaning yuzlab shahri vayronaga aylandi.",
        "## BMT",
        "1945-yilda San-Fransiskoda Birlashgan Millatlar Tashkiloti ustavi imzolandi, u 24-oktabrda kuchga kirdi. O'zbekiston tashkilotga 1992-yilda a'zo bo'ldi. Tashkilotning bosh vazifasi tinchlikni saqlashdir.",
    ],
}

TOPICS = [
    topic(9, "Birinchi jahon urushining kelib chiqish sabablari va oqibatlari", TEXT[9], [
        tf("Antantaga Buyuk Britaniya, Fransiya va Rossiya kirgan.", "T", "1904–1907-yillarda shakllangan."),
        tf("Urushga Sarayevodagi suiqasd bahona bo'lgan.", "T", "Frans Ferdinand o'ldirilgan."),
        tf("Turkiya Antanta tomonida jang qilgan.", "F", "Germaniya tomonida."),
        tf("Verden jangi bir hafta davom etgan.", "F", "O'n oyga yaqin."),
        mcq("Urush qachon tugadi?", ["1918-yil 11-noyabr", "1917-yil 7-noyabr", "1919-yil 28-iyun", "1914-yil 28-iyul"], "Germaniya sulhga imzo chekdi."),
        mcq("Uchlar ittifoqiga qaysi davlat kirgan?", ["Germaniya", "Rossiya", "Fransiya", "Yaponiya"], "Avstriya-Vengriya va Italiya bilan."),
        mcq("AQSH urushga qachon qo'shildi?", ["1917-yil", "1914-yil", "1915-yil", "1918-yil"], "Antanta tomonida."),
        mcq("Frans Ferdinandni kim o'ldirgan?", ["Gavrilo Prinsip", "Vilgelm II", "Frans Iosif", "Vudro Vilson"], "\"Mlada Bosna\" a'zosi."),
    ], terms=[
        ("Antanta", "Buyuk Britaniya, Fransiya va Rossiya ittifoqi"),
        ("Ultimatum", "rad etilsa jazo tahdidi bilan qo'yilgan talab"),
        ("Revanshizm", "mag'lubiyat uchun qasos olishga intilish"),
    ], dates=[
        ("1914-yil 28-iyul", "urush boshlandi"),
        ("1916-yil", "Verden jangi"),
        ("1918-yil 11-noyabr", "urush tugadi"),
    ], people=[("Frans Ferdinand", "Avstriya-Vengriya taxti vorisi")]),

    topic(10, "Liberal-demokratik mamlakatlarda taraqqiyotning yangi muammolari", TEXT[10], [
        tf("Millatlar Ligasi tinchlikni saqlash uchun tuzilgan.", "T", "1919-yilda."),
        tf("Buyuk inqiroz Nyu-York birjasidan boshlangan.", "T", "1929-yil 24-oktabr."),
        tf("\"Yangi kurs\" Gitlerning dasturi edi.", "F", "Franklin Ruzveltniki."),
        tf("Urushdan so'ng Buyuk Britaniya hech kimdan qarz bo'lmagan.", "F", "AQSHdan qarzdor bo'lgan."),
        mcq("Versal shartnomasi qachon imzolandi?", ["1919-yil 28-iyun", "1918-yil 11-noyabr", "1922-yil 6-fevral", "1929-yil 24-oktabr"], "Germaniya bilan sulh."),
        mcq("1940-yilda Britaniya bosh vaziri kim bo'ldi?", ["Cherchill", "Chemberlen", "Tetcher", "Ruzvelt"], "Chemberlen iste'fo bergan."),
        mcq("Izolyatsionizm nima?", ["Boshqa davlatlar ishiga aralashmaslik", "Yangi yer bosib olish", "Savdoni kengaytirish", "Armiya ko'paytirish"], "AQSH siyosati."),
        mcq("Fransiya Versal bo'yicha nimani qaytardi?", ["Elzas va Lotaringiyani", "Saarni butunlay", "Sileziyani", "Sudetni"], "1871-yilda yo'qotgan edi."),
    ], terms=[
        ("Mandat", "Millatlar Ligasi nomidan hududni boshqarish huquqi"),
        ("Birja", "qimmatli qog'oz va mollar savdo joyi"),
        ("Reparatsiya", "urush zarari uchun to'lov"),
    ], dates=[
        ("1919-yil 28-iyun", "Versal shartnomasi"),
        ("1929-yil 24-oktabr", "birja inqirozi"),
        ("1932-yil", "Ruzvelt saylandi"),
    ], people=[
        ("Franklin Ruzvelt", "\"Yangi kurs\" muallifi"),
        ("Nevill Chemberlen", "tajovuzkorga yon bergan bosh vazir"),
        ("Uinston Cherchill", "Britaniya bosh vaziri"),
    ]),

    topic(11, "Totalitar va avtoritar diktatura mamlakatlari: yangi urush o'chog'ining paydo bo'lishi", TEXT[11], [
        tf("Gitler 1933-yilda hukumat boshlig'i bo'lgan.", "T", "30-yanvarda."),
        tf("Mussolini Germaniya kansleri bo'lgan.", "F", "Italiya diktatori."),
        tf("SSSR 1922-yilda tuzilgan.", "T", "30-dekabrda."),
        tf("Totalitar tuzumda ko'p partiya erkin ishlaydi.", "F", "Yagona partiya hukmron."),
        mcq("\"Rimga yurish\" kimni hokimiyatga keltirdi?", ["Mussolinini", "Gitlerni", "Leninni", "Frankoni"], "1922-yil oktabr."),
        mcq("\"Berlin–Rim–Tokio\" ittifoqiga qaysi davlat kirgan?", ["Yaponiya", "Fransiya", "SSSR", "AQSH"], "Germaniya va Italiya bilan."),
        mcq("Gitlerdan oldin Germaniya qanday davlat edi?", ["Veymar respublikasi", "Uchinchi respublika", "Reyn ittifoqi", "Dominion"], "1919–1933-yillar."),
        mcq("SSSRda 1921-yilda nima joriy etildi?", ["Yangi iqtisodiy siyosat", "Kollektivlashtirish", "Besh yillik", "Qayta qurish"], "Xususiy savdoga qisman ruxsat."),
    ], terms=[
        ("Totalitarizm", "davlat hamma narsani nazorat qiladigan tuzum"),
        ("Fashizm", "tajovuzkor millatchilik va diktatura mafkurasi"),
        ("Militarizm", "davlatni urush manfaatiga bo'ysundirish"),
    ], dates=[
        ("1922-yil", "Mussolini hokimiyatda; SSSR tuzildi"),
        ("1933-yil 30-yanvar", "Gitler reyxskansler"),
        ("1936–1937-yillar", "Antikomintern pakti"),
    ], people=[
        ("Benito Mussolini", "Italiya diktatori"),
        ("Adolf Gitler", "Germaniya diktatori"),
        ("Iosif Stalin", "SSSR diktatori"),
    ]),

    topic(12, "Osiyo mamlakatlarida mustaqillik va taraqqiyot muammolari", TEXT[12], [
        tf("Turkiya respublikasi 1923-yilda e'lon qilingan.", "T", "29-oktabrda."),
        tf("Otaturk xalifalikni tiklagan.", "F", "1924-yilda tugatgan."),
        tf("Gandi zo'ravonliksiz kurash tarafdori edi.", "T", "Boykot va itoatsizlik yo'li."),
        tf("Gomindan va kommunistlar doim ittifoqchi bo'lgan.", "F", "Ular o'rtasida uzoq urush bo'lgan."),
        mcq("Turkiyaning birinchi prezidenti kim?", ["Mustafo Kamol Otaturk", "Mehmed VI", "Anvar posho", "Midhat posho"], "Ozodlik urushi rahbari."),
        mcq("Turkiya mustaqilligini qaysi shartnoma tan oldi?", ["Lozanna", "Versal", "Sevr", "Myunxen"], "1923-yil."),
        mcq("\"4-may harakati\" qaysi mamlakatda bo'lgan?", ["Xitoyda", "Hindistonda", "Turkiyada", "Yaponiyada"], "1919-yil, talabalar."),
        mcq("Xitoy kommunistlarining yetakchisi kim?", ["Mao Szedun", "Sun Yatsen", "Gandi", "U Peyfu"], "1931-yilda Sovet respublikasi raisi."),
    ], terms=[
        ("Boykot", "norozilik uchun mol yoki idoradan voz kechish"),
        ("Dunyoviy davlat", "dindan ajratilgan davlat"),
        ("Okkupatsiya", "hududni vaqtincha bosib olish"),
    ], dates=[
        ("1919-yil 4-may", "Pekin talabalari namoyishi"),
        ("1923-yil 29-oktabr", "Turkiya Respublikasi"),
        ("1930-yil", "Tuz yurishi"),
    ], people=[
        ("Mustafo Kamol Otaturk", "Turkiya asoschisi"),
        ("Maxatma Gandi", "hind ozodlik harakati yetakchisi"),
        ("Mao Szedun", "Xitoy kommunistlari rahbari"),
    ]),

    topic(13, "Afrikada milliy uyg'onish va mustaqillik g'oyalarining paydo bo'lishi", TEXT[13], [
        tf("Misr mustaqilligi 1922-yilda tan olingan.", "T", "Buyuk Britaniya tomonidan."),
        tf("Panafrikanizm afrikaliklar birligini targ'ib qilgan.", "T", "1919-yilda kongress o'tgan."),
        tf("Janubiy Afrikada barcha irqlar teng edi.", "F", "Qora tanlilar huquqsiz edi."),
        tf("Liviya Fransiya mustamlakasi bo'lgan.", "F", "Italiyaniki."),
        mcq("Habib Burg'iba qaysi mamlakat yetakchisi?", ["Tunis", "Misr", "Liviya", "Efiopiya"], "Ozodlik harakati rahbari."),
        mcq("Afrika milliy kongressi qayerda tuzilgan?", ["Janubiy Afrikada", "Misrda", "Jazoirda", "Ganada"], "1912-yilda."),
        mcq("Janubiy Afrika Ittifoqi qachon tuzildi?", ["1910-yil", "1900-yil", "1922-yil", "1960-yil"], "Britaniya dominioni."),
        mcq("Birinchi Panafrika konferensiyasi qayerda o'tgan?", ["Londonda", "Qohirada", "Nyu-Yorkda", "Lagosda"], "1900-yilda."),
    ], terms=[
        ("Panafrikanizm", "afrikaliklar birligi g'oyasi"),
        ("Protektorat", "kuchli davlat himoyasidagi qaram hudud"),
        ("Missioner", "din targ'ibotchisi"),
    ], dates=[
        ("1912-yil", "Afrika milliy kongressi"),
        ("1922-yil", "Misr mustaqilligi"),
        ("1926-yil", "qullikka qarshi konvensiya"),
    ], people=[
        ("Umar Muxtor", "Liviya qarshilik harakati rahbari"),
        ("Farhod Abbos", "Jazoir milliy harakati yetakchisi"),
    ]),

    topic(14, "Ikkinchi jahon urushining kelib chiqish sabablari va oqibatlari", TEXT[14], [
        tf("Urush Germaniyaning Polshaga hujumi bilan boshlangan.", "T", "1939-yil 1-sentabr."),
        tf("Myunxenda Sudet Germaniyaga berilgan.", "T", "1938-yilda."),
        tf("BMT ustavi Parijda imzolangan.", "F", "San-Fransiskoda."),
        tf("Atom bombasi Tokioga tashlangan.", "F", "Xirosima va Nagasakiga."),
        mcq("Ikkinchi jahon urushi qachon tugadi?", ["1945-yil 2-sentabr", "1945-yil 9-may", "1944-yil 6-iyun", "1945-yil 24-oktabr"], "Yaponiya taslim bo'lgan kun."),
        mcq("Pyorl-Harborga kim hujum qildi?", ["Yaponiya", "Germaniya", "Italiya", "SSSR"], "AQSH urushga kirdi."),
        mcq("Natsistlar rahbarlari qayerda sud qilindi?", ["Nyurnbergda", "Berlinda", "Tokioda", "Gaagada"], "1945–1946-yillar."),
        mcq("Holokost nima?", ["Yahudiylarning ommaviy qirg'ini", "Harbiy reja", "Tinchlik shartnomasi", "Atom loyihasi"], "6 millionga yaqin qurbon."),
    ], terms=[
        ("Anshlyus", "Avstriyaning Germaniyaga qo'shib olinishi"),
        ("Koalitsiya", "davlatlar ittifoqi"),
        ("Kapitulyatsiya", "taslim bo'lish"),
    ], dates=[
        ("1939-yil 1-sentabr", "urush boshlandi"),
        ("1944-yil 6-iyun", "ikkinchi front"),
        ("1945-yil 24-oktabr", "BMT kuni"),
    ], people=[
        ("Sharl de Goll", "\"Ozod Fransiya\" yetakchisi"),
        ("Uinston Cherchill", "Britaniya bosh vaziri"),
        ("Franklin Ruzvelt", "AQSH prezidenti"),
    ]),
]
