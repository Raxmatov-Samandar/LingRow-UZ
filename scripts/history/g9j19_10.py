"""9-sinf «Jahon tarixi» (2019) — 38–41-mavzular (fan va madaniyat). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sen-Gotard tunneli 1880-yilda kovlab bo'lingan, 1882-yilda ochilgan.
- Hisoblash mashinasi (Bebbij) va Jakkard dastgohi XIX asrning birinchi yarmiga oid — bu davrga kiritilmadi.
- D. Gilbert avstriyalik emas, nemis matematigi. Dastlabki zarrachani (elektron) Tomson 1897-yilda kashf etgan.
- Rixard Shtraus Myunxenda tug'ilgan nemis bastakori. Shpengler kitobi 1918-yilda chiqqan.
- "Tom tog'aning kulbasi" 1852-yilda, "Turlarning kelib chiqishi" 1859-yilda chiqqan — oldingi davr asarlari ekani aytildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VIII bob. XIX asr oxiri – XX asr boshlarida fan va madaniyatning rivojlanishi"

TEXT = {
    38: [
        "## Elektr davri",
        "XIX asr oxirida bug' mashinasi yonida elektr va ichki yonuv dvigatellari paydo bo'ldi. Rus muhandisi Yablochkov 1876-yilda \"elektr sham\"ini, amerikalik Edison esa uzoq yonadigan cho'g'lanma lampa va elektr stansiyasini yaratdi. Shaharlarda tramvay qatnay boshladi.",
        "## Qurilish va metallurgiya",
        "Arzon po'lat, oyna, sement va temir-beton yangi inshootlarga yo'l ochdi. 1889-yilda Parijda Eyfel loyihasi bilan 300 metrlik metall minora qurildi, AQSHda osmono'par binolar, Alp tog'larida 15 kilometrlik tunnel paydo bo'ldi. Alyuminiyni elektroliz bilan olish usuli topildi, Bakeland ilk sun'iy plastmassani yaratdi.",
        "## Avtomobil va samolyot",
        "Daymler va Bens benzin dvigatelli avtomobil yaratdi, Dizel 1897-yilda yangi tejamkor dvigatel qurdi. 1903-yilda AQSHda aka-uka Uilber va Orvill Raytlar boshqariladigan samolyotda birinchi marta uchdi.",
        "## Aloqa",
        "1876-yilda Bell telefon uchun patent oldi. Gers elektromagnit to'lqinlarni tajribada isbotladi, Popov va Markoni simsiz aloqa — radioga asos soldi. Edison tovush yozadigan fonografni ixtiro qildi.",
        "## Harbiy texnika",
        "Tutunsiz porox, pulemyot, tezotar to'p, suvosti kemasi va zirhli kemalar paydo bo'ldi. Fan yutuqlari urushlarni ham dahshatliroq qildi. Samolyotlar ham tez orada razvedka va bombardimon uchun ishlatildi.",
    ],
    39: [
        "## Fizikadagi inqilob",
        "Asr oxirida olamning tuzilishi haqidagi tasavvur o'zgardi. 1895-yilda nemis olimi Vilgelm Rentgen ko'rinmas nurlarni kashf etdi; ular tibbiyotda suyak sinishini ko'rishga yordam berdi va unga fizika bo'yicha birinchi Nobel mukofoti berildi. Bekkerel radioaktivlikni ochdi, Mariya Sklodovskaya-Kyuri va Pyer Kyuri poloniy va radiy elementlarini topdi. Tomson elektronni kashf etdi, Rezerford atom yadrosini isbotladi, Bor atom modelini takomillashtirdi.",
        "## Nisbiylik nazariyasi",
        "1905-yilda Albert Eynshteyn fazo va vaqt harakatga bog'liqligini ko'rsatuvchi nisbiylik nazariyasini e'lon qildi.",
        "## Kimyo va biologiya",
        "Rus olimi Mendeleyev 1869-yilda kimyoviy elementlar davriy jadvalini tuzdi. Darvinning evolutsiya ta'limoti keng tarqaldi, Mendel kashf etgan irsiyat qonunlari genetikaga asos bo'ldi. Pavlov miya faoliyati va shartli reflekslarni o'rgandi.",
        "## Tibbiyot",
        "Lui Paster mikroblar kasallik va bijg'ish sababi ekanini isbotladi, quturishga qarshi emlashni yaratdi va mahsulotni qizdirib zararsizlantirish — pasterlash usulini topdi. Robert Kox 1882-yilda sil tayoqchasini aniqladi. Mechnikov organizmning mikroblarga qarshi himoyasini — immunitetni o'rgandi. Yangi dorilar va sterillash ko'plab hayotni saqlab qoldi. Natijada Yevropada o'lim kamayib, odamlarning o'rtacha umri uzaya boshladi.",
    ],
    40: [
        "## Ta'lim",
        "Sanoat savodli ishchilarni talab qilardi, shuning uchun rivojlangan mamlakatlarda majburiy va bepul boshlang'ich ta'lim joriy etildi. Ammo qashshoqlik ko'p bolani maktabni erta tashlashga majbur qildi. AQSHda qora tanli bolalar uchun alohida, ancha kambag'al maktablar bor edi.",
        "## Falsafa va psixologiya",
        "Fridrix Nitsshe kuchli iroda va shaxs haqida yozdi, \"Zardusht tavallosi\" asari mashhur bo'ldi. Zigmund Freyd inson ruhiyatida ong osti istaklarining rolini ko'rsatib, psixoanalizga asos soldi. Shpengler har bir madaniyatning o'ziga xosligini ta'kidladi. Shu bilan birga Kipling kabi yozuvchilar \"oq tanlining burchi\" g'oyasi bilan mustamlakachilikni oqlashga urindi.",
        "## Musiqa",
        "Nemis bastakori Rixard Shtraus operalari, Gustav Malerning simfoniyalari, rus bastakorlari Skryabin va Raxmaninov asarlari keng tanildi.",
        "## Tasviriy san'at",
        "Impressionistlar — Eduard Mane, Klod Mone, Ogyust Renuar, Kamil Pissarro ustaxonadan ochiq havoga chiqib, yorug'lik va lahzalik taassurotni tasvirladi. Pol Sezann, Pol Gogen va Vinsent van Gog o'z uslubini yaratib, rassomlikka kuchli his va yangi shakl olib kirdi. Haykaltarosh Rodenning \"Mutafakkir\" asari inson aqlining ramziga aylandi. Yangi oqimlar XX asr san'atining rivojiga yo'l ochdi.",
    ],
    41: [
        "## Tanqidiy realizm",
        "Bu davr yozuvchilari hayotni ziynatlamay, jamiyat kamchiliklarini ko'rsatib tasvirladi. Rus adabiyotida Dostoyevskiy, Lev Tolstoy va Chexov, Fransiyada Gi de Mopassan va Anatol Frans shu yo'nalishda ijod qildi. AQSHda Mark Tven o'tkir satirasi, Jek London esa kuchli irodali qahramonlari va \"Marten Iden\" romani bilan mashhur bo'ldi. Nemis adibi Genrix Mann \"Sodiq fuqaro\" romanida imperiya tartiblarini fosh qildi.",
        "## Demokratik adabiyot",
        "Viktor Gyugo xo'rlangan odamlarga hamdardlikni, ingliz dramaturgi Bernard Shou jamiyatdagi munofiqlikni yozdi. Bicher-Stouning 1852-yilda chiqqan \"Tom tog'aning kulbasi\" romani qullikka qarshi kurashga katta ta'sir ko'rsatgan edi. Hind adibi Robindranat Tagor milliy uyg'onish g'oyasini kuyladi va 1913-yilda adabiyot bo'yicha Nobel mukofotini olgan birinchi osiyolik bo'ldi. Xitoyda Lu Sin oddiy xalq taqdirini yoritdi.",
        "## Fantastika",
        "Fransuz yozuvchisi Jyul Vern \"O'n besh yoshli kapitan\", \"Kapitan Grant bolalari\" kabi sarguzasht asarlari bilan ilmiy fantastikaga yo'l ochdi.",
        "## Naturalizm va dekadentlik",
        "Emil Zolya hayotni olimdek aniq o'rganib tasvirlashga intildi. Uning \"Rugon-Makkarlar\" turkumi 20 romandan iborat, \"Jerminal\" konchilar hayotiga bag'ishlangan. Verlen va Mallarme kabi shoirlar esa umidsizlik va nafis ramzlarni ifodaladi; bu kayfiyat dekadentlik deb ataldi.",
    ],
}

TOPICS = [
    topic(38, "Moddiy ishlab chiqarishda texnika va fan taraqqiyoti", TEXT[38], [
        tf("Aka-uka Raytlar 1903-yilda samolyotda uchgan.", "T", "AQSHda."),
        tf("Eyfel minorasi Londonda qurilgan.", "F", "Parijda, 1889-yilda."),
        tf("Bell telefon uchun patent olgan.", "T", "1876-yilda."),
        tf("Dizel dvigateli bug' bilan ishlaydi.", "F", "U ichki yonuv dvigateli."),
        mcq("Fonografni kim yaratgan?", ["Edison", "Bell", "Popov", "Daymler"], "Tovushni yozib, qayta eshittirgan."),
        mcq("Eyfel minorasining balandligi qancha edi?", ["300 metr", "100 metr", "400 metr", "150 metr"], "O'sha davrda dunyodagi eng baland inshoot."),
        mcq("Radioga asos solganlardan biri kim?", ["Popov", "Monye", "Eyfel", "Bakeland"], "Markoni bilan bir davrda."),
        mcq("Gers nimani isbotlagan?", ["Elektromagnit to'lqinlarni", "Radioaktivlikni", "Evolutsiyani", "Mikroblarni"], "Radioning ilmiy asosi."),
    ], terms=[
        ("Temir-beton", "ichiga po'lat solingan beton"),
        ("Fonograf", "tovush yozadigan apparat"),
        ("Patent", "ixtiroga bo'lgan rasmiy huquq"),
    ], dates=[
        ("1876-yil", "telefon patenti"),
        ("1889-yil", "Eyfel minorasi"),
        ("1897-yil", "Dizel dvigateli"),
        ("1903-yil", "Raytlar samolyoti"),
    ], people=[
        ("Tomas Edison", "lampa, elektr stansiyasi, fonograf"),
        ("Aleksandr Bell", "telefon ixtirochisi"),
        ("Aleksandr Popov", "radio ixtirochilaridan"),
        ("Rudolf Dizel", "dizel dvigateli"),
    ]),

    topic(39, "Aniq va tabiiy fanlar rivoji", TEXT[39], [
        tf("Rentgen nurlari suyakni ko'rishga yordam bergan.", "T", "1895-yilda kashf etilgan."),
        tf("Nisbiylik nazariyasini Nyuton yaratgan.", "F", "Uni Eynshteyn yaratgan."),
        tf("Paster quturishga qarshi emlashni yaratgan.", "T", "Mikrobiologiya asoschisi."),
        tf("Mendeleyev elektronni kashf etgan.", "F", "Elektronni Tomson kashf etgan."),
        mcq("Poloniy va radiyni kimlar topgan?", ["Kyurilar", "Rentgen va Bor", "Paster va Kox", "Darvin va Mendel"], "Mariya va Pyer Kyuri."),
        mcq("Sil tayoqchasini kim aniqlagan?", ["Robert Kox", "Lui Paster", "Ilya Mechnikov", "Ivan Pavlov"], "1882-yilda."),
        mcq("Davriy jadval muallifi kim?", ["Mendeleyev", "Rezerford", "Bekkerel", "Arrenius"], "1869-yil."),
        mcq("Atom yadrosini kim isbotlagan?", ["Rezerford", "Darvin", "Gers", "Mendel"], "Ingliz fizigi."),
    ], terms=[
        ("Radioaktivlik", "atomlarning o'z-o'zidan nur chiqarishi"),
        ("Pasterlash", "mahsulotni qizdirib zararsizlantirish"),
        ("Genetika", "irsiyat haqidagi fan"),
        ("Immunitet", "organizmning kasallikka qarshi himoyasi"),
    ], dates=[
        ("1869-yil", "davriy jadval"),
        ("1895-yil", "rentgen nurlari"),
        ("1905-yil", "nisbiylik nazariyasi"),
    ], people=[
        ("Albert Eynshteyn", "nisbiylik nazariyasi"),
        ("Mariya Sklodovskaya-Kyuri", "radioaktivlik tadqiqotchisi"),
        ("Lui Paster", "mikrobiolog"),
        ("Robert Kox", "sil qo'zg'atuvchisini topgan"),
    ]),

    topic(40, "Xalq ta'limi. Gumanitar fanlar. San'at", TEXT[40], [
        tf("Impressionistlar lahzalik taassurotni tasvirlagan.", "T", "Yorug'lik va rangga e'tibor bergan."),
        tf("Freyd psixoanalizga asos solgan.", "T", "Ong osti istaklarini o'rgangan."),
        tf("AQSHda barcha bolalar bir xil maktabda o'qigan.", "F", "Qora tanlilar uchun alohida maktablar bo'lgan."),
        tf("\"Mutafakkir\" Van Gogning rasmi.", "F", "Bu Roden haykali."),
        mcq("Qaysi rassom impressionist?", ["Klod Mone", "Rembrandt", "Goyya", "Rafael"], "Renuar va Pissarro bilan birga."),
        mcq("\"Zardusht tavallosi\" muallifi kim?", ["Nitsshe", "Freyd", "Shpengler", "Kipling"], "Nemis faylasufi."),
        mcq("\"Mutafakkir\" haykali muallifi kim?", ["Roden", "Sezann", "Mane", "Maler"], "Fransuz haykaltaroshi."),
        mcq("Gustav Maler kim?", ["Bastakor", "Rassom", "Faylasuf", "Haykaltarosh"], "Simfoniyalar muallifi."),
    ], terms=[
        ("Impressionizm", "lahzalik taassurotni tasvirlovchi oqim"),
        ("Psixoanaliz", "ruhiy hayotning ong osti qismini o'rganish"),
        ("Yevrosentrizm", "Yevropa madaniyatini eng yuqori deb bilish"),
    ], people=[
        ("Zigmund Freyd", "psixoanaliz asoschisi"),
        ("Fridrix Nitsshe", "faylasuf"),
        ("Vinsent van Gog", "rassom"),
        ("Ogyust Roden", "haykaltarosh"),
    ]),

    topic(41, "Adabiyot", TEXT[41], [
        tf("Tagor Nobel mukofotini olgan birinchi osiyolik adib.", "T", "1913-yilda."),
        tf("Jyul Vern ilmiy fantastika yozgan.", "T", "Sarguzasht romanlari bilan mashhur."),
        tf("\"Tom tog'aning kulbasi\" qullikni maqtaydi.", "F", "U qullikka qarshi yozilgan."),
        tf("Naturalistlar hayotni bezab tasvirlagan.", "F", "Ular aniq va haqqoniy tasvirga intilgan."),
        mcq("\"Jerminal\" muallifi kim?", ["Emil Zolya", "Viktor Gyugo", "Mark Tven", "Bernard Shou"], "Konchilar haqida roman."),
        mcq("Mark Tven qaysi adabiyot vakili?", ["Amerika", "Ingliz", "Fransuz", "Nemis"], "O'tkir satirik."),
        mcq("\"Marten Iden\" romanini kim yozgan?", ["Jek London", "Chexov", "Mopassan", "Lu Sin"], "Qisman o'z hayoti asosida."),
        mcq("Dekadentlik nimani anglatadi?", ["Umidsizlik va tanazzul kayfiyatini", "Fantastik sarguzashtni", "Xalq ertaklarini", "Tarixiy dostonni"], "Adabiyot va san'atdagi oqim."),
    ], terms=[
        ("Tanqidiy realizm", "hayotni kamchiliklari bilan haqqoniy tasvirlash"),
        ("Naturalizm", "hayotni hujjatdek aniq tasvirlovchi oqim"),
        ("Dekadentlik", "tanazzul va umidsizlik kayfiyatidagi oqim"),
    ], dates=[
        ("1913-yil", "Tagorga Nobel mukofoti"),
    ], people=[
        ("Emil Zolya", "naturalizm vakili"),
        ("Jek London", "amerikalik yozuvchi"),
        ("Robindranat Tagor", "hind adibi"),
        ("Jyul Vern", "fransuz fantast yozuvchisi"),
    ]),
]
