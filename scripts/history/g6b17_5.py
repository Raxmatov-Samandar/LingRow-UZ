"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — III bo'lim, 21–25-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Solon to'liq demokratiya o'rnatmagan: u qarz qulligini bekor qilib, unga yo'l ochgan. Beshyuzlar kengashini mil. avv. 508/507-yilda Klisfen tuzgan; strateglar esa qo'shinga boshchilik qilgan.
- Drakont xalq boshqaruvini bekor qilmagan: u odat huquqini birinchi bo'lib yozma qonunga aylantirgan.
- Salaminda fors floti ko'proq edi; yunonlar tor bo'g'oz va chaqqon kemalar tufayli yutgan (darslikda «yunon floti kuchliroq bo'lgan»).
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Qadimgi Yunoniston"

TEXT = {
    21: [
        "## Tog'lar va dengiz yurti",
        "Qadimgi Yunoniston Bolqon yarimorolining janubida va yaqin orollarda joylashgan. Yerning katta qismi tog'. Eng baland tog'i — Olimp. Unumdor yer kam bo'lgani uchun odamlar vodiylarda dehqonchilik qilgan, tog'larda echki va qo'y boqqan.",
        "## Krit sivilizatsiyasi",
        "Miloddan avvalgi II ming yillikda Krit orolida ilk shaharlar paydo bo'ldi. Eng mashhuri Knoss edi. Afsonaviy podsho Minos nomidan bu madaniyat Minoy sivilizatsiyasi deyiladi. Kuchli zilzila va vulqon unga katta zarar yetkazdi. Keyin orolni materikdan kelgan axeylar egalladi.",
        "## Miken davlati",
        "Axeylar janubiy Yunonistonda Miken kabi qal'a-shaharlar qurgan. Ular jangovar xalq edi. Miloddan avvalgi 1200-yillar atrofida bu davlatlar quladi. Shundan keyin janubga doriy qabilalari keldi. Ular Sparta davlatiga asos soldi.",
        "## Dengizchilar",
        "Orollar ko'p, qirg'oqlar qulay edi. Shu tufayli yunonlar yaxshi dengizchiga aylandi. Avval ular adashmaslik uchun qirg'oqni ko'zdan qochirmay suzgan. Keyin yelkanli kemada Misr va Qora dengizgacha bordi.",
        "## Nega muhim?",
        "Dengiz yunonlarni Sharqning qadimgi xalqlari bilan bog'ladi. Ular u yerdan ko'p bilim va hunar o'rgandi. Yunonlar odamlar yashaydigan butun dunyoni Oykumena deb atagan. Yunoniston va Rim tarixi birgalikda antik tarix deyiladi.",
    ],
    22: [
        "## Polis nima?",
        "Yunonlar yagona davlat tuzmagan. Har bir shahar atrofidagi yerlari bilan mustaqil edi. Bunday shahar-davlat polis deyiladi. Har bir polisning o'z qo'shini va qonuni bor edi. Og'ir qurolli piyoda askar goplit deb atalgan. Goplitlar zich qatorda turib jang qilgan. Bu saf falanga deyiladi.",
        "## Afina",
        "Afina Attika viloyatida joylashgan. Shahar Akropol qal'asi atrofida o'sgan. Aholi fuqarolar, meteklar va qullarga bo'lingan. Meteklar boshqa joydan ko'chib kelgan ozod odamlar edi. Faqat ota-onasi afinalik bo'lgan erkak fuqaro sanalgan. Kumush konlari va Pirey porti shaharga katta daromad bergan.",
        "## Afinada ta'lim",
        "O'g'il bolalar yetti yoshdan yozish va hisobni o'rgangan. Ular mumli taxtachaga tayoqcha bilan yozgan. Boylarning bolalari palestrada gimnastika, she'r va musiqa bilan ham shug'ullangan. Haykaltarosh Mironning \"Disk uloqtiruvchi\" asari kuchli va chiroyli yigitni ko'rsatadi.",
        "## Sparta",
        "Sparta harbiy lagerga o'xshardi. Yerda ilotlar — qaram qilingan mahalliy aholi ishlagan. Spartaliklar faqat jangchi bo'lgan. Savdo va san'at kam rivojlangan. Perieklar ozod edi, lekin siyosiy huquqi yo'q edi.",
        "## Sparta tarbiyasi",
        "O'g'il bolalar oiladan alohida, qattiq sharoitda tarbiyalangan. Ular och va sovuqqa chidashni, jang qilishni o'rgangan. Yigirma yoshda yigitlar qo'shinga olingan.",
    ],
    23: [
        "## Nega odamlar ketdi?",
        "Yunonistonda yer kam, aholi esa ko'payib borardi. Ko'p dehqon qarzga botib, yeridan ayrilgan. Ular baxtini boshqa yurtlardan izlashga majbur bo'ldi. Savdogarlar ham yangi bozor va don qidirgan.",
        "## Yo'lga chiqish",
        "Ketishdan oldin odamlar xudolarga qurbonlik qilgan. Ular o'zi bilan ona shahrining muqaddas olovini olgan. Bu olov vatan ramzi edi. Yangi joyda shu olovdan o'choq yoqilgan.",
        "## Yangi shaharlar",
        "Miloddan avvalgi VIII–VI asrlar Buyuk yunon koloniyalashtirishi davri deyiladi. Yunonlar Sitsiliya, janubiy Italiya va Qora dengiz sohillariga joylashdi. Olviya, Xersones va Pantikapey shunday paydo bo'ldi. Koloniya — boshqa yurtdagi ko'chib borganlar shahri. Uning o'z qonuni, qo'shini va tangasi bo'lgan. Lekin ona shahar bilan aloqa uzilmagan.",
        "## Ellinlar",
        "Uzoqda yashasa ham, yunonlar o'zini bitta xalq deb bilgan. Ular o'zini ellin, vatanini Ellada deb atagan. Tili boshqa xalqlarni esa \"varvar\" degan.",
        "## Foydasi",
        "Koloniyalardan Yunonistonga don, metall va qullar keltirilgan. Yunon shaharlaridan vino, zaytun moyi va idishlar olib borilgan. Savdo va hunarmandchilik gullagan. Yunonlar boshqa xalqlardan ham ko'p narsa o'rgandi. Masalan, Finikiya alifbosini olib, unga unli harflarni qo'shdi. Shunday qilib 24 harfli yunon alifbosi yaratildi. Bugungi ko'p alifbolar shundan kelib chiqqan.",
    ],
    24: [
        "## Agora",
        "Afinaning markaziy maydoni agora deyilgan. Bu yerda savdo qilingan, yangiliklar aytilgan, fuqarolar yig'ilgan. Avval shaharni zodagonlar boshqargan. Oddiy xalq — demos esa norozi edi.",
        "## Drakont qonunlari",
        "Miloddan avvalgi 621-yilda Drakont Afinaning ilk yozma qonunlarini tuzdi. Ular juda qattiq bo'lgan: kichik o'g'irlik uchun ham o'lim jazosi berilgan. Odamlar bu qonunlar qon bilan yozilgan deb aytishgan.",
        "## Solon islohotlari",
        "594-yilda donishmand Solon hokimiyatga saylandi. U dehqonlarning qarzini kechdi va qarz uchun qul qilishni taqiqladi. Oddiy odamlar ham Xalq majlisida qatnasha boshladi. Bu demokratiyaga yo'l ochdi. Demokratiya \"xalq hokimiyati\" degani.",
        "## Davlat qanday boshqarilgan?",
        "Asosiy qarorlarni Xalq majlisi ovoz berib qabul qilgan. Unda katta yoshli erkak fuqarolar qatnashgan. Kundalik ishlarni keyinroq tuzilgan Beshyuzlar kengashi bajargan. Xalq sudi nizolarni ko'rgan. Qo'shinga strateglar boshchilik qilgan. Ammo ayollar, meteklar va qullar ovoz bera olmagan.",
        "## Perikl davri",
        "Perikl miloddan avvalgi 443–429-yillarda har yili strateg etib saylangan. U davlat lavozimlari uchun maosh joriy qildi. Shunda kambag'allar ham davlat ishida qatnasha oldi. Akropolda Parfenon ibodatxonasi qurildi. Afina eng boy va kuchli polisga aylandi.",
    ],
    25: [
        "## \"Yer va suv\" talabi",
        "Miloddan avvalgi V asr boshida forslar Kichik Osiyodagi yunon shaharlarini bo'ysundirgan edi. Shoh Doro I Yunonistonga elchilar yuborib, \"yer va suv\", ya'ni itoat talab qildi. Afina va Sparta rad etdi.",
        "## Marafon jangi",
        "490-yilda fors qo'shini Marafon tekisligiga tushdi. Afinaliklar kam edi, lekin zich falanga bilan hujum qilib, yengdi. Rivoyatga ko'ra, bir chopar Afinaga yugurib borib, g'alabani aytgan va yiqilib o'lgan. Hozirgi marafon yugurishi shundan olingan.",
        "## Fermopil",
        "480-yilda Doroning o'g'li Kserks ulkan qo'shin bilan keldi. Sparta podshosi Leonid tor Fermopil darasini to'sdi. Bir sotqin forslarga aylanma yo'lni ko'rsatdi. Leonid ko'pchilik yunonlarni qaytarib yubordi. O'zi 300 spartalik va boshqa fidoyilar bilan oxirigacha jang qilib halok bo'ldi.",
        "## Salamin va Plateya",
        "Forslar Afinani egallab, yoqib yubordi. Shu yili tor Salamin bo'g'ozida dengiz jangi bo'ldi. Yunonlarning triyera degan kemalari yengil va chaqqon edi. Forslarning katta floti tor joyda burila olmay, yengildi. 479-yilda yunonlar Plateya yonida ham g'alaba qozondi.",
        "## G'alaba sababi",
        "Yunonlar o'z yurtini himoya qilgan va birlashgan edi. Urushdan keyin Afina kuchli dengiz davlatiga aylandi va fan hamda san'at gullab-yashnadi.",
    ],
}

TOPICS = [
    topic(21, "Antik tarixning boshlanishi", TEXT[21], [
        tf("Knoss shahri Krit orolida bo'lgan.", "T", "U Minoy sivilizatsiyasi markazi."),
        tf("Yunonistonda unumdor tekisliklar juda ko'p.", "F", "Yerning katta qismi tog'."),
        tf("Doriylar Sparta davlatiga asos solgan.", "T", "Ular shimoldan kelgan."),
        tf("Oykumena — yunonlarning bosh xudosi.", "F", "Bu odamlar yashaydigan dunyo degani."),
        mcq("Yunonistonning eng baland tog'i qaysi?", ["Olimp", "Himolay", "Vezuviy", "Boysun"], "Xudolar shu yerda yashaydi deb ishonilgan."),
        mcq("Minoy sivilizatsiyasi kimning nomidan olingan?", ["Podsho Minos", "Shoir Gomer", "Xudo Zevs", "Haykaltarosh Miron"], "U afsonaviy podsho."),
        mcq("Krit orolini kimlar egalladi?", ["Axeylar", "Forslar", "Rimliklar", "Misrliklar"], "Ular Mikenni ham qurgan."),
        mcq("Nega yunonlar dengizchi bo'ldi?", ["Orol va qulay qirg'oqlar ko'p edi", "Tog'lar yo'q edi", "Podsho majbur qildi", "Daryolar katta edi"], "Ular Misrgacha suzib borgan."),
    ], terms=[
        ("Antik", "Qadimgi Yunoniston va Rimga oid"),
        ("Axeylar", "Miken davlatini qurgan yunon qabilalari"),
        ("Oykumena", "odamlar yashaydigan dunyo"),
    ], dates=[
        ("mil. avv. II ming yillik", "Krit va Miken davlatlari"),
        ("mil. avv. 1200-yillar", "Miken davlatlarining qulashi"),
    ]),

    topic(22, "Qadimgi Yunonistonning yuksalishi", TEXT[22], [
        tf("Polis — mustaqil shahar-davlat.", "T", "Uning o'z qo'shini va qonuni bo'lgan."),
        tf("Afinadagi meteklar to'liq fuqaro edi.", "F", "Ular ozod, lekin fuqarolik huquqi yo'q ko'chib kelganlar."),
        tf("Spartaliklar asosan savdogar bo'lgan.", "F", "Ular faqat jangchi edi."),
        tf("Falanga — zich jangovar saf.", "T", "Unda goplitlar turgan."),
        mcq("Spartada yerda kimlar ishlagan?", ["Ilotlar", "Goplitlar", "Pedagoglar", "Strateglar"], "Ular davlatga qaram edi."),
        mcq("\"Disk uloqtiruvchi\" haykalini kim yasagan?", ["Miron", "Fidiy", "Solon", "Perikl"], "U chiroyli sportchi yigitni tasvirlagan."),
        mcq("Afinaning asosiy porti qaysi?", ["Pirey", "Knoss", "Miken", "Olviya"], "U yerga tovar va qullar kelgan."),
        mcq("Akropol so'zi nimani bildiradi?", ["Yuqori shahar", "Katta bozor", "Dengiz bo'yi", "Harbiy maktab"], "Bu tepalikdagi qal'a."),
    ], terms=[
        ("Polis", "yunon shahar-davlati"),
        ("Goplit", "og'ir qurolli piyoda askar"),
        ("Palestra", "yunonlarning gimnastika maktabi"),
        ("Ilot", "Spartadagi qaram dehqon"),
    ], people=[("Miron", "yunon haykaltaroshi")]),

    topic(23, "Yunon koloniyalari", TEXT[23], [
        tf("Yer yetishmasligi odamlarni ko'chishga majbur qilgan.", "T", "Ko'plar qarzga ham botgan."),
        tf("Yunonlar o'zini varvar deb atagan.", "F", "Ular o'zini ellin degan, boshqalarni varvar."),
        tf("Xersones Qora dengiz sohilida bo'lgan.", "T", "Olviya va Pantikapey ham."),
        tf("Koloniyalar ona shahar bilan aloqani darhol uzgan.", "F", "Savdo va aloqa davom etgan."),
        mcq("Ko'chuvchilar vatan ramzi sifatida nima olgan?", ["Olov", "Tosh", "Suv", "Bayroq"], "Yangi joyda o'choq yoqishgan."),
        mcq("Yunonlar vatanini qanday atagan?", ["Ellada", "Attika", "Oykumena", "Pirey"], "O'zlarini esa ellinlar deyishgan."),
        mcq("Yunon alifbosi qaysi alifboga asoslangan?", ["Finikiya", "Xitoy", "Misr", "Hind"], "Unli harflar qo'shilgan."),
        mcq("Koloniyalardan Yunonistonga nima keltirilgan?", ["Don", "Zaytun moyi", "Vino", "Marmar haykal"], "Metall va qullar ham."),
    ], terms=[
        ("Koloniya", "boshqa yurtda ko'chib borganlar qurgan shahar"),
        ("Ellin", "yunonlarning o'ziga bergan nomi"),
        ("Varvar", "yunonlar boshqa tilli xalqlarni shunday atagan"),
    ], dates=[("mil. avv. VIII–VI asrlar", "Buyuk yunon koloniyalashtirishi")]),

    topic(24, "Afinada demokratiya", TEXT[24], [
        tf("Demokratiya \"xalq hokimiyati\" degani.", "T", "\"Demos\" — xalq, \"kratos\" — hokimiyat."),
        tf("Afinada ayollar ham ovoz bergan.", "F", "Faqat erkak fuqarolar ovoz bergan."),
        tf("Solon qarz uchun qul qilishni taqiqlagan.", "T", "Dehqonlarning qarzi ham kechilgan."),
        tf("Drakont qonunlari juda yumshoq edi.", "F", "Kichik ayb uchun ham o'lim jazosi berilgan."),
        mcq("Parfenon kimning davrida qurildi?", ["Periklning", "Drakontning", "Solonning", "Leonidning"], "U Akropolda joylashgan."),
        mcq("Qo'shinga kim boshchilik qilgan?", ["Strateg", "Metek", "Pedagog", "Kohin"], "Perikl ko'p marta strateg bo'lgan."),
        mcq("Agora nima?", ["Markaziy maydon", "Qal'a", "Port", "Kema"], "Savdo va yig'ilishlar joyi."),
        mcq("Perikl lavozimlarga nimani joriy qildi?", ["Maosh", "Soliq", "Harbiy xizmat", "Jarima"], "Kambag'allar ham qatnasha oldi."),
    ], terms=[
        ("Demos", "oddiy xalq"),
        ("Aristokratiya", "zodagonlar hokimiyati"),
        ("Strateg", "Afinada harbiy boshliq"),
    ], dates=[
        ("mil. avv. 621-yil", "Drakont qonunlari"),
        ("mil. avv. 594-yil", "Solon islohotlari"),
        ("mil. avv. 443–429-yillar", "Perikl davri"),
    ], people=[
        ("Solon", "Afinadagi islohotchi"),
        ("Perikl", "Afina strategi"),
        ("Drakont", "ilk yozma qonunlar muallifi"),
    ]),

    topic(25, "Yunon-fors urushlari", TEXT[25], [
        tf("Marafon jangida yunonlar yengdi.", "T", "Miloddan avvalgi 490-yilda."),
        tf("Leonid Afina podshosi edi.", "F", "U Sparta podshosi edi."),
        tf("Salamin jangi dengizda bo'lgan.", "T", "Tor bo'g'ozda."),
        tf("Afina va Sparta forslarning talabini qabul qilgan.", "F", "Ular rad etgan."),
        mcq("480-yilda fors qo'shinini kim boshlab kelgan?", ["Kserks", "Doro I", "Kir II", "Kambiz II"], "U Doro I ning o'g'li."),
        mcq("Triyera nima?", ["Chaqqon harbiy kema", "Uzun nayza", "Tog' darasi", "Zich saf"], "Salaminda g'alaba keltirgan."),
        mcq("Elchilar so'ragan \"yer va suv\" nimani bildirgan?", ["Itoat etishni", "Savdoni", "Yordamni", "Sovg'ani"], "Doro I bo'ysunishni talab qilgan."),
        mcq("479-yilgi g'alaba qayerda bo'ldi?", ["Plateyada", "Marafonda", "Fermopilda", "Troyada"], "Bu quruqlikdagi jang edi."),
    ], terms=[
        ("Triyera", "uch qator eshkakli harbiy kema"),
        ("Dara", "tog'lar orasidagi tor yo'l"),
        ("Marafon", "jang bo'lgan joy; undan uzoq masofaga yugurish nomi olingan"),
    ], dates=[
        ("mil. avv. 490-yil", "Marafon jangi"),
        ("mil. avv. 480-yil", "Fermopil va Salamin janglari"),
        ("mil. avv. 479-yil", "Plateya jangi"),
    ], people=[
        ("Leonid", "Sparta podshosi"),
        ("Kserks", "fors shohi"),
    ]),
]
