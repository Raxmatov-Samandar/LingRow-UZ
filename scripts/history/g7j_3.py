"""7-sinf «Jahon tarixi» (2022) — 6, 7-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi xato ("langobardlar deyarli butun Ispaniyani tortib oladi") — langobardlar Italiyani egallagan, matnda shunday berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarda Yevropa xalqlari (V–XIII asrlar)"

TEXT = {
    6: [
        "## Vizantiyaning paydo bo'lishi",
        "Vizantiya qariyb ming yil davomida Yevropaning eng qudratli davlatlaridan biri bo'lib, antik dunyo va Rim an'analarini davom ettirdi. 395-yilda imperator Feodosiyning o'g'illari Rim imperiyasini ikkiga bo'ldi: poytaxti Rim bo'lgan G'arbiy va poytaxti Konstantinopol bo'lgan Sharqiy Rim imperiyasi. Sharqiy imperiyani qadimgi yunon koloniyasi Vizantiy nomidan Vizantiya deb ham atashadi. Katta o'g'il Arkadiyga boyroq hududlar — Bolqon va Kichik Osiyo yarimorollari, Suriya, Falastin va Misr tegdi. Aholining ko'pchiligi yunonlar bo'lgani uchun vaqt o'tib lotin tili o'rnini yunon tili egalladi. Yevropada ularni yunonlar deyishgan, o'zlari esa o'zlarini romeylar — \"rimliklar\" deb atagan.",
        "## Nega Sharqiy Rim saqlanib qoldi",
        "Vizantiyada qullik saqlangan bo'lsa-da, aholining katta qismi soliq to'laydigan erkin dehqonlar edi, sug'oriladigan yerlar mo'l hosil bergan. VI asrda ham Konstantinopol, Aleksandriya, Antioxiya, Edessa kabi yirik savdo-hunarmandchilik markazlari gullab-yashnagan. Shuning uchun xalqlarning buyuk ko'chishi davrida ham iqtisod, kuchli qo'shin va Rimga tayangan davlatchilik saqlanib qoldi. Shaharlarda shishasozlik, movut va ipak to'qish, zargarlik, me'morchilik yuksalgan. Ispaniyadan Xitoygacha bo'lgan savdogarlar romeylar bozorlariga kelgan, Konstantinopolni Osiyo va Yevropani bog'lovchi \"oltin ko'prik\" deyishgan. Konstantinopol Yevropaning eng yirik shahriga, Vizantiya oltin tangasi — numisma esa asrlar davomida ishonchli xalqaro pulga aylandi.",
        "## Vasilevs hokimiyati",
        "Davlatni vasilevs (yunoncha \"podsho\") boshqargan: u amaldorlarni tayinlagan, qonun chiqargan, qo'shinga qo'mondonlik qilgan, urush e'lon qilib, sulh tuzgan. Ammo u amaldorlar va qo'shin bilan hisoblashishga majbur edi, unvonning merosiyligi to'liq kafolatlanmagan: ming yillik tarixda imperatorlar tez-tez taxtdan ag'darilgan va hatto qatl etilgan. Saroy qabullari juda dabdabali bo'lgan, to'q qizil rangli kiyimni faqat imperator kiyishi mumkin edi.",
        "## Yustinian davri",
        "Vizantiya qudrati cho'qqisiga Yustinian I (527–565) davrida erishdi. U kambag'al dehqon oilasida tug'ilgan; amakisi Yustin oddiy askarlikdan imperatorlikkacha ko'tarilib, jiyaniga yaxshi ta'lim bergan. Yustinian atrofiga iqtidorli sarkardalar, huquqshunoslar va tarixchilarni to'pladi. Uning davrida Konstantinopoldagi Ayo Sofiya va Ravennadagi San-Vitale ibodatxonalari qurildi, huquqshunoslar qadimgi Rim qonunlari majmuini yaratdi. Yustinian Rim imperiyasining 395-yilgacha bo'lgan chegaralarini tiklashni orzu qilib, Shimoliy Afrikani va uzoq urushlardan so'ng Italiyaning katta qismini egalladi. Biroq bosib olingan joylarda qullikni tiklashga urinishi qo'llab-quvvatlanmadi, g'arbdagi yurishlar va Eron bilan urushlar xazinani bo'shatib, aholini xonavayron qildi.",
        "## Dushmanlar qurshovida",
        "Yustiniandan keyin Vizantiya hududlari qisqara bordi: langobardlar Italiyaning katta qismini tortib oldi. Irakliy I Eron shohi Xusrav II qo'shinini yengsa-da, urush ikki tomonni ham holdan toydirdi va tez orada arablar Misr, Suriya va Falastinni egalladi, Bolqonda esa Bulg'or podsholigi paydo bo'ldi. Keyingi asrlarda imperiyaga slavyanlar, avarlar, pecheneglar, vengerlar, normannlar va saljuqiy turklar hujum qildi, Konstantinopol bir necha bor qamal qilindi. Shu sababli muzokara va ittifoq tuzish mahorati — diplomatiya san'ati juda muhim bo'lib, zamonaviy diplomatiyaning ko'p qoidalari Vizantiyadan kelgan.",
    ],
    7: [
        "## Qadimgi slavyanlar",
        "Slavyan qabilalarining ajdodlari Elba daryosining yuqori oqimidan Dneprning o'rta havzasigacha bo'lgan hududlarda yashagan. Keyin ularning bir qismi shimoli-g'arbga, bir qismi Sharqiy Yevropaga, yana biri janubga siljib, VI asrda Dunay bo'ylariga yetdi. Ular o'zlarini slavyan (sloven) — \"tushunarli bir tilda so'zlashuvchilar\" deb atagan. Vaqt o'tib slavyanlar uch guruhga bo'lindi: g'arbiy slavyanlar (polyaklar, chexlar, slovaklar), sharqiy slavyanlar (rus, ukrain va belarus xalqlarining ajdodlari) va janubiy slavyanlar (bolgarlar, serblar, xorvatlar, chernogorlar, slovenlar, makedoniyaliklar).",
        "Slavyanlarning asosiy mashg'uloti dehqonchilik bo'lib, chorvachilik, baliqchilik, ovchilik va yovvoyi asal yig'ish ham muhim edi; mo'yna, asal va mumni qo'shnilarga sotganlar. Ijtimoiy hayoti germanlarnikiga o'xshagan: urug'-qabila tuzumi, xalq majlisi, drujinaga tayangan knyaz hokimiyati. Avval qabila ittifoqlari, keyin VII–X asrlarda ilk davlatlar tuzildi; xristianlikning qabul qilinishi knyazlar hokimiyatini mustahkamlab, madaniyat yuksalishiga olib keldi.",
        "## Slavyan yozuvi",
        "IX asr boshida hozirgi Chexiya o'rnida Buyuk Moraviya davlati paydo bo'ldi. Uning hukmdori nemis ruhoniylari ta'siridan qutulish uchun Vizantiyadan din ustozlari so'radi va 863-yilda Moraviyaga ikki rohib — Kirill va Mefodiy keldi. Ular yunon yozuvi asosida slavyan alifbosini yaratib, Injilni slavyan tiliga tarjima qila boshladi. Bu yozuv keyinchalik \"kirill yozuvi\" nomini oldi va shogirdlari orqali Bolgariya, Serbiya, Xorvatiya va Rusga tarqaldi.",
        "## Bolgariya, Chexiya va Polsha",
        "Idil (Volga) bo'yida yashagan turkiy bulg'orlar g'arbga siljib, Dunayning janubidagi slavyanlarni bo'ysundirdi va 681-yilda podsho Asparux birinchi slavyan davlati — Bulg'or podsholigiga asos soldi. Bulg'orlar soni kam bo'lgani uchun slavyanlar bilan aralashib ketdi va Vizantiya ta'sirida xristianlikni qabul qildi. Podsho Simeon (893–927) davrida Bolgariya eng kuchaygan, XI asr boshida esa Vizantiya uni bosib olgan; mustaqillik faqat XII asr oxirida tiklangan. Buyuk Moraviya parchalangach, X asr boshida Chexiya davlati tuzildi; u XI asrda Muqaddas Rim imperiyasi tarkibiga kirsa-da, mustaqilligini ancha saqladi, 1085-yilda chex knyazi qirollik tojini oldi va XIII asrda Chexiya Yevropaning kuchli davlatlaridan biriga aylandi. Polsha X asr o'rtasida vujudga keldi: knyaz Meshko I 966-yilda xristianlikni qabul qildi, Boleslav I Jasur davrida esa qirollik tojiga erishildi.",
        "Xristianlik qayerdan qabul qilingani ko'p narsani belgilagan: Polsha, Chexiya va Xorvatiyada Rim ta'siri va lotin yozuvi, Bolgariya, Serbiya va Rusda esa Konstantinopol ta'siri va kirill alifbosi ustun keldi.",
        "## Kiyev Rusi",
        "Yilnomalarga ko'ra, IX asrning ikkinchi yarmida sharqiy slavyan qabilalari yetakchilari o'zaro raqobatni tugatish uchun Ryuriklar xonadonidan knyaz chaqirgan. Ryurik vorislari Rusni ko'p asrlar boshqardi. Uning davomchisi Oleg 882-yilda Kiyevni egallab, Kiyev Rusi davlatiga asos soldi. Igor va Svyatoslav pecheneglar, xazarlar va Vizantiyaga qarshi urushlar olib bordi. Knyaz Vladimir 988-yilda Vizantiya pravoslav cherkovi tartibida xristianlikni qabul qilib, aholini ham shu dinga o'tkazdi.",
        "## Yaroslav Donishmand",
        "Yaroslav Donishmand (1019–1054) pecheneglarni uzil-kesil yengdi, Volga bo'yida Yaroslavl shahriga asos soldi. U \"Donishmand\" nomini bunyodkorligi uchun olgan: Kiyevda Avliyo Sofiya ibodatxonasi qurildi, monastirlar qoshida maktablar ochildi, Kiyev va Novgorodda yilnomalar yozila boshladi, lotin va yunon asarlari tarjima qilindi, \"Rus haqiqati\" qonunlar to'plami tuzildi. Keyinchalik Rusning asosiy dushmani qipchoqlar (ruslar ularni \"poloveslar\" deyishgan) bo'ldi. Vladimir Monomax (1113–1125) urushni qipchoqlar yeriga ko'chirdi, uning vafotidan so'ng esa Rus siyosiy tarqoqlikka yuz tutdi.",
    ],
}

TOPICS = [
    topic(6, "Vizantiya: G'arb va Sharq orasida", TEXT[6], [
        tf("Vizantiya aholisi o'zlarini romeylar — \"rimliklar\" deb atagan.", "T", "Yevropada esa ularni yunonlar deyishgan."),
        tf("Vizantiyada vasilevs unvoni to'liq merosiy va daxlsiz bo'lgan.", "F", "Merosiylik kafolatlanmagan, imperatorlar tez-tez ag'darilgan."),
        tf("Vizantiya oltin tangasi numisma deb atalgan.", "T", "U asrlar davomida ishonchli xalqaro pul bo'lgan."),
        tf("Yustinian I Xitoyga elchilar yuborgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Yustinian I qaysi yillarda hukmronlik qilgan?", ["527–565", "395–408", "610–641", "476–527"], "527–565-yillarda."),
        mcq("Yustinian davrida Konstantinopolda qaysi ibodatxona qurilgan?", ["Ayo Sofiya", "San-Vitale", "Avliyo Pyotr", "Notr-Dam"], "Ayo Sofiya; San-Vitale esa Ravennada."),
        mcq("Konstantinopolni nima deb atashgan?", ["\"Oltin ko'prik\"", "\"Boqiy shahar\"", "\"Savdogarlar shahri\"", "\"Osmonosti poytaxti\""], "Osiyo va Yevropani bog'lagani uchun."),
        mcq("Irakliy I qaysi davlat qo'shinini yengdi?", ["Eron (Xusrav II)", "Arab xalifaligi", "Bulg'or podsholigi", "Franklar"], "Lekin urush ikki tomonni ham zaiflashtirdi."),
    ], terms=[
        ("Vasilevs", "Vizantiya imperatori (\"podsho\")"),
        ("Romeylar", "Vizantiyaliklarning o'zlariga bergan nomi"),
        ("Numisma", "Vizantiya oltin tangasi"),
        ("Diplomatiya", "muzokara va ittifoq tuzish san'ati"),
    ], dates=[
        ("395-yil", "Rim imperiyasi ikkiga bo'lindi"),
        ("527–565-yillar", "Yustinian I hukmronligi"),
    ], people=[
        ("Arkadiy", "Feodosiyning katta o'g'li, Sharqiy Rim hukmdori"),
        ("Yustinian I", "Vizantiya qudrati cho'qqisiga chiqqan davr imperatori"),
        ("Irakliy I", "Eron shohi Xusrav II ni yenggan imperator"),
    ]),

    topic(7, "Slavyan davlatlarining tashkil topishi", TEXT[7], [
        tf("Slavyan alifbosini Kirill va Mefodiy yaratgan.", "T", "863-yilda Moraviyaga kelgan rohiblar."),
        tf("Kirill yozuvi lotin yozuvi asosida yaratilgan.", "F", "U yunon yozuvi asosida yaratilgan."),
        tf("Polsha va Chexiyada lotin yozuvi ustun kelgan.", "T", "Ular xristianlikni Rimdan qabul qilgan."),
        tf("Kiyev Rusi knyazlari Xitoy bilan savdo shartnomasi tuzgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Birinchi slavyan davlati — Bulg'or podsholigiga kim asos solgan?", ["Asparux", "Simeon", "Meshko I", "Oleg"], "681-yilda podsho Asparux."),
        mcq("Kiyev Rusi davlatiga qaysi yili asos solingan?", ["882-yil", "863-yil", "988-yil", "966-yil"], "Oleg 882-yilda Kiyevni egallagan."),
        mcq("Rusda xristianlikni qaysi knyaz qabul qildi?", ["Vladimir (988)", "Yaroslav (1019)", "Svyatoslav (965)", "Igor (945)"], "Vladimir 988-yilda."),
        mcq("\"Rus haqiqati\" qonunlari kimning davrida tuzilgan?", ["Yaroslav Donishmand", "Vladimir Monomax", "Oleg", "Ryurik"], "Yaroslav Donishmand davrida."),
    ], terms=[
        ("Slavyan (sloven)", "\"tushunarli bir tilda so'zlashuvchilar\""),
        ("Kirill yozuvi", "yunon yozuvi asosidagi slavyan alifbosi"),
        ("Knyaz", "slavyanlarda hukmdor"),
        ("Poloveslar", "ruslar qipchoqlarni shunday atagan"),
    ], dates=[
        ("681-yil", "Bulg'or podsholigi tuzildi"),
        ("863-yil", "Kirill va Mefodiy Moraviyaga keldi"),
        ("882-yil", "Kiyev Rusi tashkil topdi"),
        ("966-yil", "Polsha xristianlikni qabul qildi"),
        ("988-yil", "Rus xristianlikni qabul qildi"),
        ("1019–1054-yillar", "Yaroslav Donishmand hukmronligi"),
    ], people=[
        ("Kirill va Mefodiy", "slavyan alifbosini yaratgan rohiblar"),
        ("Simeon", "Bolgariya eng kuchaygan davrdagi podsho (893–927)"),
        ("Meshko I", "xristianlikni qabul qilgan Polsha knyazi"),
        ("Oleg", "Kiyev Rusi asoschisi"),
        ("Vladimir Monomax", "1113–1125-yillarda Kiyev knyazi"),
    ]),
]
