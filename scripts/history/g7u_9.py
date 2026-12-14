"""7-sinf «O'zbekiston tarixi» (2022) — 38-mavzu. Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "X–XIII asr boshlari"

TEXT = {
    38: [
        "## Etnik birlik va etnik jarayon",
        "Xalqlarning kelib chiqishi — etnogenezni o'rganishda \"etnos\" (yunoncha \"xalq\") va \"etnik birlik\" tushunchalari ishlatiladi. Etnik jarayon — kelib chiqishi bir-biriga yaqin turli qabila va elatlarning asrlar davomida qo'shilib borishidir. O'zbeklar alohida etnik birlik (elat) sifatida Movarounnahr, Xorazm, Yettisuv va qisman Sharqiy Turkistonning g'arbiy mintaqalarida shakllangan; ular qadimdan o'troq yashab, sug'orma dehqonchilik va hunarmandchilik bilan shug'ullangan.",
        "## O'zbek xalqining asosi",
        "O'zbek xalqining etnogenezida sug'diylar, baqtriylar, xorazmiylar, farg'onaliklar, shoshliklar, yarim chorvador qang'lar va ko'chmanchi sak-massagetlar ishtirok etgan. Janubiy Sibir, Oltoy, Yettisuv, Sharqiy Turkiston, Volga va Ural bo'ylaridan turli davrlarda kirib kelgan guruhlar ham bu jarayonga qo'shilgan. Bu etnoslar asosan turkiy va sharqiy eroniy tillarda so'zlashgan. Amudaryo va Sirdaryo oralig'idagi qabilalarning aralashuvi natijasida o'troq hayotga moslashgan turkiy hududiy maydon va o'zbek xalqiga xos antropologik qiyofa shakllandi.",
        "## Qang' davri va keyingi bosqichlar",
        "Qang' davlati davrida turkiyzabon etnoslar ustuvor bo'lib, arxeologiyada \"Qovunchi madaniyati\" deb ataladigan uyg'un madaniyat yuzaga keldi. Antropologlar fikricha, aynan shu davrda O'rta Osiyo vodiy va vohalari aholisining hozirgi o'zbek va voha tojiklariga xos tashqi qiyofasi to'liq shakllangan. Keyin kushonlar, xioniylar, kidariylar, eftaliylar va turkiy qabilalar bu jarayonga faol ta'sir ko'rsatdi; turkiy qatlam yutuqlari mahalliy xo'jalik an'analari bilan uyg'unlashdi. VII asrdan o'lkamiz \"Turkiston\" — turkiy aholi o'rnashgan o'lka nomi bilan atala boshladi.",
        "## Shakllanishning yakuniy bosqichi",
        "Darslikka ko'ra, VIII asrdan arablar va boshqa xalqlarning kirib kelishi mintaqadagi etnik jarayonlarga katta ta'sir qilmagan. IX asrda Movarounnahrda yaxlit turkiy etnik qatlam va turkiy til muhiti vujudga kela boshladi, sug'diylar va boshqa mahalliy etnoslarda turkiylashish jadallashdi. Movarounnahr aholisi qadimdan sug'd va turk tillarida so'zlashgan. Qoraxoniylar davrida siyosiy hokimiyatning turkiy sulolalarga o'tishi o'zbek xalqi shakllanishining yakuniy bosqichi bo'ldi. Shu tariqa IX–XII asrlarda o'zbek xalqi shakllandi, uning asosini ziroatkor va chorvador tub yerli aholi tashkil etdi.",
    ],
}

TOPICS = [
    topic(38, "Etnik jarayonlar va o'zbek xalqining shakllanishi", TEXT[38], [
        tf("O'zbek xalqi IX–XII asrlarda shakllangan.", "T", "Shunday."),
        tf("Darslikka ko'ra arablarning kelishi etnik jarayonlarga hal qiluvchi ta'sir ko'rsatgan.", "F", "Darslikka ko'ra katta ta'sir qilmagan."),
        tf("\"Qovunchi madaniyati\" Qang' davlati davriga mansub.", "T", "Shunday."),
        tf("O'zbek xalqining shakllanishida 40 ta qabila qatnashgan.", "N", "Qabilalar soni aytilmagan."),
        mcq("O'lkamiz qaysi asrdan \"Turkiston\" deb atala boshlagan?", ["VII asrdan", "IV asrdan", "X asrdan", "XIII asrdan"], "VII asrdan."),
        mcq("O'zbek xalqi shakllanishining yakuniy bosqichi qaysi sulola davriga to'g'ri keladi?", ["Qoraxoniylar", "Somoniylar", "Eftaliylar", "Saljuqiylar"], "Qoraxoniylar davriga."),
        mcq("\"Etnos\" so'zi yunonchada nimani anglatadi?", ["Xalq", "Til", "Yurt", "Qabila"], "\"Xalq\"."),
        mcq("Qaysi biri o'zbek xalqi etnogenezida qatnashgan etnik guruh emas?", ["Rimliklar", "Sug'diylar", "Xorazmiylar", "Qang'lar"], "Rimliklar tilga olinmaydi."),
    ], terms=[
        ("Etnogenez", "xalqning kelib chiqishi va shakllanishi"),
        ("Etnik jarayon", "yaqin qabila va elatlarning asrlar davomida qo'shilishi"),
        ("Elat", "etnik birlik"),
        ("Turkiston", "turkiy aholi o'rnashgan o'lka"),
    ], dates=[
        ("VII asr", "o'lka \"Turkiston\" deb atala boshladi"),
        ("IX asr", "yaxlit turkiy etnik qatlam vujudga keldi"),
        ("IX–XII asrlar", "o'zbek xalqi shakllandi"),
    ]),
]
