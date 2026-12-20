"""7-sinf «Jahon tarixi» (2017) — I bob, 6–9-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ryurik, Sineus va Truvor haqidagi gap solnomadagi rivoyat — shunday berildi.
- Kirill va Mefodiy yaratgan yozuv glagolitsa bo'lgan; kirillitsani ularning shogirdlari tuzgan.
- Vizantiyada vandallarga qarshi yurish 533-yilda boshlangan, 534-yilda tugagan.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarning ilk davri"

TEXT = {
    6: [
        "## Sharqiy Rim",
        "395-yilda Rim imperiyasi ikkiga bo'lindi. Sharqiy qism Vizantiya deb ataladi. Poytaxti Konstantinopol edi. Unga Bolqon, Kichik Osiyo, Suriya va Misr kirgan. Aholining ko'pi yunon tilida gaplashgan, lekin o'zini \"romey\", ya'ni rimlik deb atagan.",
        "## Boy mamlakat",
        "G'arbiy Rim qulagan bo'lsa ham, Vizantiya yana ming yil yashadi. Unda erkin dehqonlar ko'p, shaharlar boy edi. Konstantinopol Osiyo va Yevropa yo'llari kesishgan joyda turgan. Uning oltin tangasi hamma joyda qabul qilingan. Savdogarlar ipak, ziravor va zargarlik buyumlarini sotgan.",
        "## Hokimiyat",
        "Imperator vasilevs deb atalgan. Unga ko'p amaldor xizmat qilgan. Oddiy oiladan chiqqan bilimli odam ham yuqori lavozimga erisha olgan. Vizantiyaliklar yunon ilmi va maktablarini saqlab qolgan. Odamlar ippodromdagi poygalarni yaxshi ko'rgan.",
        "## Yustinian I",
        "Yustinian (527–565) dehqon oilasidan edi. U savdoni jonlantirdi va Rim qonunlarini tartibga soldi. Rafiqasi Feodora ham aqlli va jasur ayol bo'lgan. Yustinian eski Rim yerlarini qaytarmoqchi bo'ldi. Sarkarda Velisariy Shimoliy Afrikada vandallarni, Italiyada ostgotlarni yengdi. Ispaniyaning janubi ham olindi.",
        "## Zaiflashish",
        "Yustiniandan keyin ko'p yer qo'ldan ketdi. Slavyanlar Bolqonga ko'chib keldi. VII asrda arablar Suriya va Misrni oldi. Erkin dehqonlar qashshoqlashib, yirik yer egalariga qaram bo'ldi. IX–XI asrlarda feodallar qal'a qurib, o'z qo'shinini tuzdi. Imperator hokimiyati zaiflashdi.",
    ],
    7: [
        "## Slavyanlar kimlar?",
        "Slavyanlar Elba, Visla va Dunay daryolari oralig'ida yashagan. Keyin ular uch guruhga bo'lindi. G'arbiy slavyanlar — chexlar, polyaklar va slovaklar. Janubiy slavyanlar — serblar, xorvatlar, bolgarlar va boshqalar. Sharqiy slavyanlardan ruslar, ukrainlar va beloruslar chiqqan.",
        "## Hayoti va dini",
        "Ular arpa va tariq ekkan, mol boqqan, baliq tutgan. Muhim ishlar veche degan xalq yig'inida hal qilingan. Knyaz drujina bilan yurtni himoya qilgan. Slavyanlar tabiat kuchlari va ajdodlar ruhiga sig'ingan. Vizantiyaliklar ularni erksevar va mehmondo'st xalq deb yozgan.",
        "## Bolgariya",
        "VII asrda Volga tomondan turkiy bulg'orlar Bolqonga keldi. Ularning xoni Asparux edi. Bulg'orlar slavyanlar bilan birga Bolgariya davlatini tuzdi. U podsho Simeon (893–927) davrida eng kuchli bo'ldi. Keyin Vizantiya uni bosib oldi.",
        "## Chexiya",
        "Vltava daryosi bo'yidagi qabilalarni chexlar birlashtirdi. X asr boshida davlat tuzildi. Knyaz Vatslav xristianlikni yoydi. Bunga qarshi bo'lganlar uni o'z ukasi qo'li bilan o'ldirtirdi. Keyin xalq Vatslavni avliyo deb bildi. Chex hukmdorlari german imperatorini rasman tan olgan, lekin ichki ishlarida mustaqil edi.",
        "## Polsha",
        "X asr o'rtalarida knyaz Meshko I polyak qabilalarini birlashtirdi. U piastlar sulolasidan edi. Meshko xristianlikni qabul qildi. O'g'li Boleslav Jasur davlatni kengaytirdi va german imperatorlariga qarshi kurashdi. U Polsha mustaqilligini saqlab qoldi. Shu tariqa slavyan xalqlarining o'z davlatlari paydo bo'ldi.",
    ],
    8: [
        "## Sharqiy slavyanlar",
        "Sharqiy slavyanlar Dnepr daryosi bo'yida yashagan. Ular bug'doy va arpa ekkan, kulolchilik qilgan. Daryolar orqali Skandinaviyadan Vizantiyaga savdo yo'li o'tgan. Bu yo'lda Novgorod va Kiyev shaharlari o'sdi.",
        "## Davlat tuzilishi",
        "Solnomada yozilishicha, slavyanlar varyaglardan, ya'ni normannlardan knyaz so'ragan. Ryurik Novgorodda hukmdor bo'lgan. 882-yilda uning qarindoshi Oleg Kiyevni oldi. Shimol va janub birlashdi va Kiyev Rusi davlati paydo bo'ldi. Oleg Vizantiya bilan foydali savdo shartnomasi tuzdi.",
        "## Igor, Olga va Svyatoslav",
        "Knyaz Igor bijanaklar va Vizantiya bilan urushdi. 945-yilda drevlyanlar uni o'ldirdi. Rafiqasi Olga davlatni aql va diplomatiya bilan boshqardi. U xristian bo'ldi. O'g'li Svyatoslav esa jangchi knyaz edi. U Xazar xoqonligini yengdi va uning poytaxti Itilni oldi.",
        "## Xristianlik",
        "Knyaz Vladimir 988-yilda xristianlikni Vizantiyadan qabul qildi. Bu davlatni birlashtirdi va Yevropaga yaqinlashtirdi. Cherkovlar va maktablar qurila boshladi.",
        "## Yaroslav Donishmand",
        "Yaroslav (1019–1054) davrida Kiyev Rusi gullab-yashnadi. U bijanaklarni yengdi va Kiyevda Avliyo Sofiya ibodatxonasini qurdirdi. Birinchi yozma qonunlar — \"Rus haqiqati\" tuzildi. Keyin qipchoqlar hujumi kuchaydi. Vladimir Monomax (1113–1125) ularni yengdi. Uning o'limidan so'ng knyazlar yana bo'linib ketdi. Kiyev Rusi mayda knyazliklarga ajraldi.",
    ],
    9: [
        "## Karl maktablari",
        "Buyuk Karl cherkovlar yonida maktablar ochishni buyurdi. Saroyiga olimlarni chaqirdi. Ular orasida Alkuin va tarixchi Eyngard bor edi. Eyngard Karlning hayotini yozib qoldirgan.",
        "## Vizantiya madaniyati",
        "Vizantiya o'sha davrda Yevropadagi eng madaniyatli mamlakat edi. Unda yunon ilmi saqlangan. Konstantinopolda oliy maktablar ishlagan. Ustalar mozaika, freska va ikona yaratgan. Mozaika — mayda tosh va shisha bo'laklaridan yasalgan rasm. Yustinian davrida qurilgan Avliyo Sofiya ibodatxonasi ulkan gumbazi bilan hayratga solgan. Dengiz janglarida \"grek olovi\" ishlatilgan. Bu yonuvchi suyuqlikni suv ham o'chira olmagan.",
        "## Roman uslubi",
        "G'arbiy Yevropada cherkovlar roman uslubida qurilgan. Ularning devori qalin, derazasi kichik, eshigi yoysimon bo'lgan. Bino qal'aga o'xshagan.",
        "## Maktab va kitob",
        "Maktablar monastir va cherkovlarda bo'lgan. Dars lotin tilida o'tilgan. Bolalar \"yetti erkin san'at\"ni o'rgangan. Avval grammatika, ritorika va dialektika, keyin arifmetika, geometriya, musiqa va astronomiya o'qitilgan. Kitoblar teridan tayyorlangan pergamentga qo'lda yozilgan. Shuning uchun ular juda qimmat edi. Ko'p ritsarlar ham yozishni bilmagan.",
        "## Slavyan yozuvi",
        "IX asrda aka-uka rohiblar Kirill va Mefodiy slavyanlar uchun alifbo tuzdi. Ular diniy kitoblarni slavyan tiliga tarjima qildi. Keyin shogirdlari kirillitsa yozuvini yaratdi. U yunon harflariga asoslangan. Bu yozuv Bolgariyadan Rusga tarqaldi. Yaroslav Donishmand davrida Kiyev va Novgorodda maktablar ochildi va yilnomalar yozila boshladi.",
    ],
}

TOPICS = [
    topic(6, "Vizantiya: G'arb va Sharq orasida", TEXT[6], [
        tf("Vizantiya poytaxti Konstantinopol edi.", "T", "Hozirgi Istanbul."),
        tf("Vizantiyaliklar o'zini \"varvar\" deb atagan.", "F", "Ular o'zini romey — rimlik deb bilgan."),
        tf("Velisariy Yustinianning sarkardasi edi.", "T", "U vandal va ostgotlarni yengdi."),
        tf("VII asrda arablar Vizantiyaga yer qaytarib berdi.", "F", "Ular Suriya va Misrni tortib oldi."),
        mcq("Vizantiya imperatori qanday atalgan?", ["Vasilevs", "Konung", "Graf", "Roja"], "Yunoncha \"podsho\"."),
        mcq("Rim imperiyasi qachon ikkiga bo'lindi?", ["395-yil", "476-yil", "527-yil", "800-yil"], "Feodosiy o'g'illariga bo'lib berdi."),
        mcq("Yustinianning maqsadi nima edi?", ["Eski Rim yerlarini qaytarish", "Papani yengish", "Poytaxtni ko'chirish", "Soliqni bekor qilish"], "Afrika, Italiya, Janubiy Ispaniya olindi."),
        mcq("Vizantiyani nega \"oltin ko'prik\" deyishgan?", ["Osiyo va Yevropani savdo bilan bog'lagani uchun", "Ko'prigi oltindan bo'lgani uchun", "Koni ko'pligi uchun", "Toji uchun"], "Konstantinopol savdo yo'lida turgan."),
    ], terms=[
        ("Vasilevs", "Vizantiya imperatori"),
        ("Ippodrom", "ot poygasi o'tadigan joy"),
    ], dates=[
        ("395-yil", "Rim imperiyasi bo'lindi"),
        ("527–565-yillar", "Yustinian I hukmronligi"),
    ], people=[
        ("Yustinian I", "Vizantiya imperatori"),
        ("Feodora", "Yustinianning rafiqasi"),
        ("Velisariy", "sarkarda"),
    ]),

    topic(7, "Slavyanlar va ularda davlatlarning tashkil topishi", TEXT[7], [
        tf("Polyaklar g'arbiy slavyanlarga kiradi.", "T", "Chexlar va slovaklar ham."),
        tf("Veche — slavyan jangchisi.", "F", "Veche — xalq yig'ini."),
        tf("Bulg'orlar turkiy xalq bo'lgan.", "T", "Keyin slavyanlar bilan qo'shilgan."),
        tf("Meshko I Chexiya davlatiga asos solgan.", "F", "U Polshaga asos solgan."),
        mcq("Bolgariya kimning davrida eng kuchli bo'ldi?", ["Simeon", "Vatslav", "Boleslav", "Asparux"], "893–927-yillar."),
        mcq("Vatslav nega o'ldirildi?", ["Xristianlikni yoygani uchun", "Soliqni bekor qilgani uchun", "Qochib ketgani uchun", "Yozuv yaratgani uchun"], "Fitna uyushtirilgan."),
        mcq("Piastlar qaysi davlat sulolasi?", ["Polsha", "Bolgariya", "Vizantiya", "Angliya"], "Birinchi knyazi Meshko I."),
        mcq("Qaysi xalq janubiy slavyan?", ["Serblar", "Ruslar", "Chexlar", "Polyaklar"], "Xorvatlar ham janubiy."),
    ], terms=[
        ("Veche", "slavyanlarning xalq yig'ini"),
        ("Knyaz", "slavyan hukmdori"),
    ], dates=[
        ("VII asr oxiri", "Bolgariya davlati"),
        ("X asr", "Chexiya va Polsha davlatlari"),
    ], people=[
        ("Asparux", "bulg'orlar xoni"),
        ("Vatslav", "Chexiya knyazi"),
        ("Meshko I", "Polsha davlati asoschisi"),
        ("Boleslav Jasur", "Polsha hukmdori"),
    ]),

    topic(8, "Sharqiy slavyanlar. Kiyev Rusi", TEXT[8], [
        tf("Oleg 882-yilda Kiyevni oldi.", "T", "Kiyev Rusi shundan boshlanadi."),
        tf("Svyatoslav xristianlikni davlat dini qildi.", "F", "Buni Vladimir 988-yilda qildi."),
        tf("\"Rus haqiqati\" — qonunlar to'plami.", "T", "Yaroslav davrida tuzilgan."),
        tf("Olga davlatni faqat urush bilan boshqargan.", "F", "U diplomatiyaga tayangan."),
        mcq("Svyatoslav kimni yengdi?", ["Xazar xoqonligini", "Franklarni", "Arab xalifaligini", "Polshani"], "Poytaxti Itilni oldi."),
        mcq("Avliyo Sofiya ibodatxonasini Kiyevda kim qurdirgan?", ["Yaroslav", "Oleg", "Igor", "Monomax"], "Bijanaklar ustidan g'alabadan keyin."),
        mcq("Varyaglar kimlar?", ["Skandinaviyalik normannlar", "Yunon olimlari", "Qipchoqlar", "Arab savdogarlari"], "Slavyanlar ularni shunday atagan."),
        mcq("Monomax kimlarga qarshi kurashdi?", ["Qipchoqlarga", "Xitoyliklarga", "Angl-sakslarga", "Vandallarga"], "XII asr boshida."),
    ], terms=[
        ("Varyaglar", "ruslar normannlarga bergan nom"),
        ("Yilnoma", "yilma-yil yozilgan tarix"),
        ("Siyosiy tarqoqlik", "davlatning mayda qismlarga bo'linishi"),
    ], dates=[
        ("882-yil", "Kiyev Rusi tuzildi"),
        ("988-yil", "xristianlik qabul qilindi"),
        ("1019–1054-yillar", "Yaroslav Donishmand hukmronligi"),
    ], people=[
        ("Oleg", "Kiyev Rusi asoschisi"),
        ("Olga", "Kiyev malikasi"),
        ("Vladimir", "xristianlikni joriy etgan knyaz"),
        ("Yaroslav Donishmand", "\"Rus haqiqati\"ni tuzdirgan knyaz"),
    ]),

    topic(9, "Yevropa xalqlari madaniyati", TEXT[9], [
        tf("Pergament teridan tayyorlangan.", "T", "Unga kitob yozilgan."),
        tf("O'rta asrda hamma ritsar savodli edi.", "F", "Ko'plari yozishni bilmagan."),
        tf("Roman uslubida devor qalin, deraza kichik bo'lgan.", "T", "Bino qal'aga o'xshagan."),
        tf("\"Grek olovi\" bayram mushagi edi.", "F", "U dengiz janglarida qurol bo'lgan."),
        mcq("Mozaika nima?", ["Mayda tosh va shishadan rasm", "Yozuv turi", "Cholg'u", "Teri kitob"], "Vizantiya ustalari mashhur edi."),
        mcq("\"Yetti erkin san'at\"ga qaysi biri kiradi?", ["Grammatika", "Temirchilik", "Ovchilik", "Savdo"], "Trivium va kvadrium fanlari."),
        mcq("Slavyan alifbosini kimlar tuzgan?", ["Kirill va Mefodiy", "Alkuin va Eyngard", "Ryurik va Oleg", "Platon va Sezar"], "IX asrda."),
        mcq("Maktabda dars qaysi tilda bo'lgan?", ["Lotin tilida", "Ingliz tilida", "Arab tilida", "Frank tilida"], "G'arbiy Yevropada."),
    ], terms=[
        ("Mozaika", "mayda bo'laklardan yasalgan tasvir"),
        ("Pergament", "yozish uchun ishlov berilgan teri"),
        ("Roman uslubi", "qalin devorli, yoysimon eshikli me'morchilik"),
        ("Skriptoriy", "kitob ko'chiriladigan ustaxona"),
    ], dates=[("IX asr", "slavyan yozuvi yaratildi")], people=[
        ("Alkuin", "Karl saroyidagi olim"),
        ("Eyngard", "Buyuk Karl tarjimayi holini yozgan"),
        ("Kirill va Mefodiy", "slavyan alifbosi yaratuvchilari"),
    ]),
]
