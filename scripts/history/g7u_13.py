"""7-sinf «O'zbekiston tarixi» (2022) — 51–56-mavzular (Forobiy, Beruniy, Ibn Sino). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "Ma'naviyat va ilm-fan"

TEXT = {
    51: [
        "## Hayoti va unvonlari",
        "Abu Nasr Muhammad ibn Muhammad ibn Uzlug' Tarxon Forobiy (873–950) turkiy qabiladan bo'lgan harbiy xizmatchi oilasida, Sirdaryoning o'ng qirg'og'idagi Forob (O'tror) shahrida tug'ilgan. U o'z zamonasining barcha ilmlarini egallagani uchun Sharqda \"Al-muallim as-Soniy\" — \"Ikkinchi muallim\" (Aristoteldan keyin) va \"Sharq Arastusi\" unvonlarini olgan. Ayrim ma'lumotlarga ko'ra u 70 dan ortiq tilni bilgan va 160 dan ortiq asar yaratgan.",
        "## Jamiyat va davlat haqida",
        "Forobiyning ijtimoiy-siyosiy hayot, davlat boshqaruvi, axloq, huquq va pedagogikaga oid asarlari bor: \"Baxt-saodatga erishuv yo'llari\", \"Shaharni boshqarish\", \"Urush va tinch turmush haqida kitob\", \"Fazilatli xulqlar\" shular jumlasidan. U yevropalik olimlardan bir necha asr oldin adolatli jamiyat nazariyasini yaratishga hissa qo'shgan. \"Fozil odamlar shahri\" risolasida jamiyatning kelib chiqishi, maqsadi, davlat boshqaruvi, ta'lim-tarbiya va axloq masalalari yoritilgan. Forobiy fikricha, baxtga erishish uchun o'zaro yordam qiluvchi kishilar shahri fazilatli shahardir; rahbar tabiatan rahbarlik qobiliyatiga ega bo'lishi va xalq orasida hurmat qozongan bo'lishi kerak. Asarda rahbarda bo'lishi lozim bo'lgan 12 ta fazilat sanab o'tiladi.",
        "## Musiqa",
        "Forobiy musiqani inson tarbiyasiga ta'sir qiluvchi, unga nafosat va estetik zavq bag'ishlovchi, his-tuyg'u va axloqni tarbiyalovchi vosita deb bilgan. Ko'p jildli \"Musiqa haqida katta kitob\"ida musiqa nazariyasi va tarixi, cholg'ular, kuylar, tovushlar va ritmlar haqida yozgan; kitobida shohrud cholg'usining chizmasi ham bor.",
        "## Yunon falsafasi sharhlovchisi",
        "Forobiy Platon, Aristotel, Yevklid, Ptolemey, Porfiriy asarlariga sharhlar yozgan, ayniqsa Aristotelning \"Metafizika\", \"Etika\", \"Ritorika\" asarlarini batafsil izohlagan. Bu sharhlar Sharqni ham, o'rta asr Yevropasini ham yunon ilmi bilan tanishtirdi. U asarlarini o'sha davr ilmiy tili — arab tilida yozgan. Ibn Sino Aristotelning \"Metafizika\"sini qirq marta o'qib ham tushunolmagan, ammo bozordan Forobiyning bu kitob maqsadi haqidagi risolasini arzon narxda sotib olgach, xursandligidan ro'za tutib, faqirlarga sadaqa ulashgan. Ibn Sino, Umar Xayyom va Beruniy Forobiy ta'limotini o'rganib, uni boyitgan.",
    ],
    53: [
        "## Hayoti",
        "Abu Rayhon Muhammad ibn Ahmad Beruniy 973-yilda qadimgi Kot shahrida tug'ilib, 1048-yilda G'aznada vafot etgan. U Kot shahrining tashqarisida tug'ilgani uchun \"Beruniy\" — \"tashqarilik\" taxallusini olgan. Ilk ustozi Abu Nasr ibn Iroqdan astronomiya, algebra va geometriyani o'rgangan; ustozi unga 12 ta asarini bag'ishlagan. Ikkinchi ustozi Abu Sahl Iso al-Masihiydan Jurjonda tibbiyot, astronomiya va falsafani o'rgangan. Beruniy birinchi astronomik tajribalarini 16 yoshida Katda boshlagan. 22 yoshida Xorazmdagi notinchlik sabab yurtini tark etib, Jurjon va Rayda faqirlikda yashagan.",
        "## Ilmiy kashfiyotlari",
        "Beruniy astronomiya, fizika, matematika, ilohiyot va mineralogiyani puxta egallagan va 150 dan ortiq asar yaratgan. U Yerning dumaloqligini asoslagan, 1029 ta yulduz koordinatalari va kattaliklari qayd etilgan jadval hamda dunyo xaritasini tuzgan. Darslikka ko'ra, u Yerning Quyosh atrofida aylanishi haqidagi fikrni birinchi bo'lib ilgari surgan va g'arbiy yarim sharda katta quruqlik borligini taxmin qilgan — bu XV–XVI asrlarda tasdiqlangan. Amerikalik tarixchi Jorj Sarton XI asrni \"Beruniy asri\" deb atagan. Akademik H. Abdullayev Beruniyni geologiya va mineralogiya fanlarining asoschisi deb hisoblagan.",
        "## Asarlari",
        "\"Qadimgi xalqlardan qolgan yodgorliklar\" asari 1000-yilda tugallangan va muallifning ko'p qirrali olim ekanini ko'rsatgan. \"Hindiston\" asari hind madaniyatini chuqur ilmiy o'rgangan klassik namuna sifatida baholanadi. \"Mineralogiya\"da minerallarning narxi, shifobaxsh xususiyatlari va qiziqarli etnografik ma'lumotlar bor; olim unda mehnatsiz martabaga erishgan odam ulug'lik libosidan mahrum ekanini yozgan. Tibbiyotga oid \"Saydana\" asarida mingdan ortiq dorivor modda nomi 30 tilda berilgan. \"Kitob al-tafhim\" astronomiya, matematika va geografiyaga bag'ishlangan.",
        "## G'aznada",
        "1017-yilda Xorazm zabt etilgach, Beruniy G'aznaga olib ketildi. Mahmud G'aznaviy avval unga yaxshi munosabatda bo'lmagan, keyinchalik esa Hindistonga yurishlarida munajjim sifatida yonida olib yurgan; olim shu yurishlarda to'plangan ma'lumotlar asosida \"Hindiston\"ni yozgan. Sulton Mas'ud (1030–1041) davrida Beruniy faoliyati yanada yuksalib, unga bag'ishlab \"Qonuni Mas'udiy\" asarini yaratdi. 1957-yilda olim yashagan shahar Beruniy nomini oldi, 1973-yilda tavalludining 1000 yilligi nishonlandi; Toshkentdagi metro bekati, Fanlar akademiyasi Sharqshunoslik instituti, Oydagi krater va asteroid uning nomi bilan ataladi.",
    ],
    55: [
        "## Hayoti va unvonlari",
        "Abu Ali al-Husayn ibn Abdulloh ibn Sino 980-yilda Buxoro yaqinidagi Afshona qishlog'ida tug'ilib, 1037-yilda Erondagi Hamadon shahrida vafot etgan. U 10 yoshida Qur'onni to'liq yod olgan, 13 yoshidan matematika, mantiq, fiqh va falsafani o'rgangan, 16–17 yoshida mashhur tabib sifatida tanilgan. Sharqda u \"Shayx ar-rais\" (allomalar boshlig'i), \"Sharaf al-mulk\" (mamlakat sharafi), \"Hakim al-vazir\" deb atalgan, G'arbda esa Avitsenna nomi bilan mashhur. Rivoyatga ko'ra, buyuk hakimlar to'rtta: G'arbda Arastu va Iskandar, Sharqda Forobiy va Ibn Sino; Forobiy vafoti bilan Ibn Sino tug'ilishi orasida o'ttiz yil o'tgan va Ibn Sino Forobiy kitoblari orqali uning shogirdi sanalgan.",
        "## \"Tib qonunlari\"",
        "Ibn Sino o'z davridagi deyarli barcha fanlar bilan shug'ullangani uchun qomusiy olim sifatida tan olingan. Uning tibbiy asarlarida kasalliklarning sabablari, tashxis va davolash usullari, dorivor o'simliklar, parhez va jismoniy tarbiyaning ahamiyati yoritilgan. \"Al-qonun fit-tib\" (\"Tib qonunlari\") XII asrda lotin tiliga tarjima qilinib, XVII asrgacha Yevropa tabobatida asosiy qo'llanma bo'lgan; lotincha tarjimasi to'liq holda 40 marta nashr etilgan.",
        "## Tibbiyotdagi yangiliklar",
        "Ibn Sino tibbiyot tarixida birinchi bo'lib vaboni boshqa ofatlardan farqlagan va yuqumli kasallikka chalingan bemorlarni alohida saqlashni tavsiya qilgan. Davolashda u uch narsaga — parhez, dori-darmon va turli tibbiy muolajalarga e'tibor berishni uqtirgan, shaxsiy gigiyena, uyqu va jismoniy mashqlar muhimligini ta'kidlagan. U \"aql tarozisida o'lchanmagan bilim haqiqiy bilim emas\" degan fikrni ilgari surgan.",
        "## Xotira",
        "XIII asrdan Ibn Sino merosini o'rganish jadallashib, sinoshunoslik degan ilmiy yo'nalish vujudga keldi. XVIII asrda shved botanigi Karl Linney doim yashil tropik daraxtni uning sharafiga Avitsenniya deb atagan. Buxoro va Afshonada, shuningdek Belgiyaning Kortreyk shahrida (2000) allomaga haykal o'rnatilgan, Afshonada muzeyi ochilgan. 1999-yilda O'zbekistonda Ibn Sino xalqaro jamg'armasi tuzildi, Oydagi kraterlardan biri ham uning nomi bilan ataladi.",
    ],
}

TOPICS = [
    topic(51, "Abu Nasr Forobiy", TEXT[51], [
        tf("Forobiy \"Ikkinchi muallim\" deb atalgan.", "T", "Aristoteldan keyingi muallim."),
        tf("Forobiy Buxoroda tug'ilgan.", "F", "U Forob (O'tror) shahrida tug'ilgan."),
        tf("Forobiy musiqani tarbiya vositasi deb bilgan.", "T", "Shunday."),
        tf("Forobiy 20 yil Bag'dodda dars bergan.", "N", "Bu haqda ma'lumot berilmagan."),
        mcq("Forobiy qachon yashagan?", ["873–950", "783–850", "973–1048", "980–1037"], "873–950-yillarda."),
        mcq("Forobiyning adolatli jamiyat haqidagi risolasi qaysi?", ["Fozil odamlar shahri", "Siyosatnoma", "Qutadg'u bilig", "Qobusnoma"], "\"Fozil odamlar shahri\"."),
        mcq("\"Fozil odamlar shahri\"da rahbarning nechta fazilati sanalgan?", ["12", "7", "40", "160"], "12 ta."),
        mcq("Ibn Sino qaysi asarni qirq marta o'qib tushunolmagan?", ["Aristotelning \"Metafizika\"si", "Ptolemeyning \"Almagest\"i", "Yevklidning \"Negizlar\"i", "Platonning \"Davlat\"i"], "Aristotelning \"Metafizika\"si."),
    ], terms=[
        ("Al-muallim as-Soniy", "\"Ikkinchi muallim\""),
        ("Qomusiy olim", "ko'p fanlarni egallagan ensiklopedik olim"),
        ("Metafizika", "\"fizikadan so'ng\" — tabiatdan tashqari narsalar haqidagi ta'limot"),
    ], dates=[
        ("873–950", "Abu Nasr Forobiy"),
    ], people=[
        ("Abu Nasr Forobiy", "faylasuf, \"Sharq Arastusi\""),
        ("Aristotel", "yunon faylasufi, \"Birinchi muallim\""),
    ]),

    topic(53, "Abu Rayhon Beruniy", TEXT[53], [
        tf("Beruniy 973-yilda Kot shahrida tug'ilgan.", "T", "Shunday."),
        tf("Beruniy 50 ta asar yozgan.", "F", "U 150 dan ortiq asar yaratgan."),
        tf("\"Hindiston\" asari Mahmud G'aznaviy yurishlarida to'plangan ma'lumotlar asosida yozilgan.", "T", "Shunday."),
        tf("Beruniy 10 ta tilni bilgan.", "N", "U biladigan tillar soni aytilmagan."),
        mcq("\"Beruniy\" taxallusi nimani anglatadi?", ["Tashqarilik", "Donishmand", "Ikkinchi muallim", "Allomalar boshlig'i"], "\"Tashqarilik\"."),
        mcq("Beruniy yulduzlar jadvalida nechta yulduz koordinatasini bergan?", ["1029", "600", "7275", "4000"], "1029 ta."),
        mcq("Beruniy Sulton Mas'udga bag'ishlab qaysi asarni yozgan?", ["Qonuni Mas'udiy", "Saydana", "Mineralogiya", "Hindiston"], "\"Qonuni Mas'udiy\"."),
        mcq("XI asrni \"Beruniy asri\" deb kim atagan?", ["Jorj Sarton", "Zaxau", "Hamid Rizo", "Krachkovskiy"], "Amerikalik tarixchi Jorj Sarton."),
    ], terms=[
        ("Saydana", "Beruniyning dorivor moddalar haqidagi asari"),
        ("Munajjim", "astronom, yulduzshunos"),
    ], dates=[
        ("973-yil", "Beruniy tug'ildi"),
        ("1000-yil", "\"Qadimgi xalqlardan qolgan yodgorliklar\" tugallandi"),
        ("1048-yil", "Beruniy G'aznada vafot etdi"),
        ("1973-yil", "1000 yillik tavallud nishonlandi"),
    ], people=[
        ("Abu Rayhon Beruniy", "qomusiy olim"),
        ("Abu Nasr ibn Iroq", "Beruniyning ilk ustozi"),
        ("Abu Sahl Masihiy", "Beruniyning ustozi"),
        ("Mas'ud G'aznaviy", "sulton (1030–1041)"),
    ]),

    topic(55, "Abu Ali ibn Sino", TEXT[55], [
        tf("Ibn Sino G'arbda Avitsenna nomi bilan mashhur.", "T", "Shunday."),
        tf("Ibn Sino Samarqandda vafot etgan.", "F", "U 1037-yilda Hamadonda vafot etgan."),
        tf("\"Tib qonunlari\" XVII asrgacha Yevropada asosiy qo'llanma bo'lgan.", "T", "Shunday."),
        tf("Ibn Sino 450 ta asar yozgan.", "N", "Asarlari soni aytilmagan."),
        mcq("Ibn Sino qayerda tug'ilgan?", ["Afshona qishlog'ida", "Kot shahrida", "Forobda", "Quvada"], "Afshona qishlog'ida, 980-yilda."),
        mcq("Ibn Sinoning \"Shayx ar-rais\" unvoni nimani anglatadi?", ["Allomalar boshlig'i", "Mamlakat sharafi", "Vazirlar donishmandi", "Ikkinchi muallim"], "Donishmandlar sardori, allomalar boshlig'i."),
        mcq("Daraxtni Ibn Sino sharafiga Avitsenniya deb kim atagan?", ["Karl Linney", "Jorj Sarton", "Yan Geveliy", "Regiomontan"], "Shved botanigi Karl Linney."),
        mcq("Ibn Sino xalqaro jamg'armasi qachon tuzilgan?", ["1999-yilda", "1973-yilda", "2000-yilda", "2007-yilda"], "1999-yilda."),
    ], terms=[
        ("Avitsenna", "Ibn Sinoning G'arbdagi nomi"),
        ("Sinoshunoslik", "Ibn Sino merosini o'rganuvchi ilmiy yo'nalish"),
        ("Parhez", "ovqatlanish tartibi"),
    ], dates=[
        ("980-yil", "Ibn Sino tug'ildi"),
        ("1037-yil", "Ibn Sino Hamadonda vafot etdi"),
        ("XII asr", "\"Tib qonunlari\" lotin tiliga tarjima qilindi"),
    ], people=[
        ("Abu Ali ibn Sino", "qomusiy olim, tabib"),
        ("Karl Linney", "shved botanigi"),
    ]),
]
