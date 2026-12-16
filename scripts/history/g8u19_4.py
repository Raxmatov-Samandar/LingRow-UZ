"""8-sinf «O'zbekiston tarixi» (2019) — 13–14-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yalangto'sh Bahodir Sherdor va Tillakorini XVII asrning birinchi yarmida qurdirgan (darslikda "XVI asr").
- Bedil Hindistonda (Azimobod/Patna) tug'ilgan, ajdodlari Movarounnahrdan — darslikdagi "asli keshlik" o'rniga shunday berildi.
- Madrasa muddati darslikda ikki xil (21 yil va 7–12 yil); ikkinchisi olindi.
- Muhammad Rahim 1756-yilda xon unvonini olgan; mang'itlar "amir" unvonini Shohmurod davridan qo'llagan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Buxoro xonligi va Buxoro amirligi"

TEXT = {
    13: [
        "## Ilm-fan",
        "Shayboniy hukmdorlarning ko'pchiligi madrasada o'qigan, o'zbek, fors va arab tillarini bilgan, she'r yozgan. Ammo ular temuriylar davridagi yuksak ilm-fanga to'liq voris bo'la olmadi. Shunga qaramay tibbiyot, matematika va astronomiya rivojlandi: tabib Muhammad Mazid, jarroh mavlono Baqo, ko'z kasalliklari bo'yicha asarlar yozgan Ubaydulloh Kahhol, astronomiyada Muhammad Husayni Buxoriy (qibla yo'nalishini aniqlash haqida) va boshqalar mashhur bo'ldi. Ashtarxoniylar davrida diniy mutaassiblik kuchayib, ilm-fanga salbiy ta'sir qildi. Shunday bo'lsa-da, Mir Arab madrasasi mudarrisi Muhammad Sharif Buxoriy 20 dan ortiq asar yozgan. Subhonqulixon Buxoroda shifoxona — \"Dor ush-shifo\" va tibbiyot madrasasini qurdirgan, o'zi ham tibbiyotga oid kitob yozgan.",
        "## Tarixnavislik",
        "Bu davrda ko'plab tarixiy asarlar yaratildi: Kamoliddin Binoiy va Muhammad Solihning \"Shayboniynoma\"lari, Muhammad Haydarning \"Tarixi Rashidiy\", Fazlulloh ibn Ro'zbehonning \"Mehmonnomayi Buxoro\", Hofiz Tanish al-Buxoriyning \"Abdullanoma\" (\"Sharafnomayi shohiy\") asarlari. Binoiy asari XV asr o'rtasidan XVI asr boshigacha bo'lgan voqealarni, Muhammad Solihning o'zbek tilidagi asari Shayboniyxon yurishlarini, \"Abdullanoma\" esa Abdullaxon II ning davlatni birlashtirish uchun kurashini yoritadi. XVII–XVIII asrlarda Muhammad Yusuf Munshiyning \"Tarixi Muqimxoniy\", Muhammad Amin Buxoriyning \"Ubaydullanoma\", Abdurahmon Tolening \"Abulfayzxon tarixi\" yozildi.",
        "## Adabiyot",
        "Shayboniyxon ham shoir bo'lgan; uning devoni Istanbulda saqlanadi, she'rlarida u Samarqand va Buxoroni madh etgan. Ubaydullaxon \"Ubaydiy\" taxallusi bilan o'zbek, fors va arab tillarida ijod qilib, uch devonini \"Kulliyot\"ga jamlagan; u Boburdan keyingi ruboiynavislikni va Yassaviy boshlagan hikmatnavislik an'anasini davom ettirgan. XVII–XVIII asrlarda Mirzo Abdulqodir Bedil (1644–1721) mashhur bo'ldi: ajdodlari Movarounnahrdan bo'lgan bu shoir Hindistonda yashab, \"To'rt unsur\" asarini yozgan va \"Abulma'oniy\" (\"Ma'nolar otasi\") nomini olgan. Sayido Nasafiy \"Hayvonotnoma\"da hayvonlar timsolida amaldorlarning zulmi va poraxo'rligini fosh etgan: asarda sher hammani yengsa-da, mehnatkash xalq timsoli chumolidan yengiladi. Turdi Farog'iy Subhonqulixonning og'ir soliqlarini tanqid qilgan va \"To'qson ikki bovli o'zbek\" urug'larini birlikka chaqirgan.",
        "## Me'morchilik va ta'lim",
        "Buxoroda Mir Arab, Abdullaxon, Qulbobo Ko'kaldosh, Nodir devonbegi madrasalari, Samarqandda Shayboniyxon, Toshkentda Baroqxon va Ko'kaldosh madrasalari qurildi; Baroqxon madrasasi gumbazining balandligi 22 metr. XVII asrning birinchi yarmida Samarqand hokimi Yalangto'sh Bahodir Registonda Ulug'bek madrasasi qarshisida Sherdor, yonida esa zarhal bezakli Tillakori madrasa-masjidini qurdirib, ansamblning bugungi qiyofasini yaratdi. Bolalar 6–7 yoshdan maktabga borib, harflar, \"Haftiyak\", hisobning to'rt amali, Navoiy, Fuzuliy, Bedil, So'fi Olloyor asarlarini o'qigan; qizlarni otinoyilar o'qitgan. Madrasa ta'limi 7–12 yil davom etgan, xonlik shaharlarida 150 dan ortiq madrasa bo'lgan, xarajatlar vaqf daromadidan qoplangan. Biroq tabiiy va texnika fanlari o'qitilmagani, Yevropa bilan aloqalar yo'qligi mamlakatning orqada qolishiga olib keldi.",
    ],
    14: [
        "## Nodirshoh yurishi",
        "Buxoro xonligidagi parokandalik Eronga qulay vaziyat yaratdi. 1736-yilda Nodirshohning o'g'li Rizoquli Amudaryodan o'tib, ko'p hududlarni egalladi; Xiva xoni Elbarsxon yordamga kelayotgani uchun u orqaga qaytdi. 1740-yilda Nodirshohning o'zi Buxoroga yurdi. Muntazam qo'shin yo'q edi, Xiva yordam bera olmadi, Muhammad Hakimbiyning o'g'li Muhammad Rahim esa Nodirshoh tomoniga o'tib ketdi. Abulfayzxon Hakimbiyni elchi qilib yubordi va taslim bo'lish shartnomasi imzolandi: Buxoro Eronga qaram deb tan olindi, katta o'lpon to'ladi va Muhammad Rahim boshchiligida 10 ming kishilik qo'shin Nodirshoh ixtiyoriga yuborildi. Abulfayzxon qo'g'irchoq hukmdorga aylandi, butun hokimiyat qo'shbegi bo'lgan Hakimbiy qo'liga o'tdi.",
        "## Mang'itlar hokimiyat tepasida",
        "Mang'itlar avval ashtarxoniylarga sadoqat bilan xizmat qilgan, keyin alohida mavqe uchun kurashgan. 1743-yilda Hakimbiy vafot etgach, o'g'li Muhammad Rahim qo'shini bilan Buxoroga qaytib, otasining o'rnini egalladi. 1747-yilda Nodirshoh o'ldirilgach, Eronda boshlangan kurashdan foydalanib, Muhammad Rahim Abulfayzxonni o'ldirtirdi, taxtga uning o'g'li Abdulmo'minni o'tqazib, unga qizini berdi. Keyin bu \"soxta xonlar\"ni ham yo'q qilib, 1756-yilda hokimiyatni to'la egalladi. Shu tariqa 1920-yilgacha hukmronlik qilgan mang'itlar sulolasi boshlandi. Mang'itlar chingiziy bo'lmagani uchun keyinchalik \"xon\" emas, \"amir\" unvonini qo'llay boshladi va davlat Buxoro amirligi deb ataldi.",
        "## Muhammad Rahim va Doniyolbiy",
        "Muhammad Rahim mutlaq hokimiyat o'rnatib, davlatni markazlashtirishga kirishdi: Miyonqol, Nurota, Qo'bodiyon, Boysun, Shahrisabz va Urgutni to'rt yilda bo'ysundirdi, itoatsiz qabilalarni boshqa joyga ko'chirtirdi. 1758-yilda u vafot etgach, hokimiyatni amakisi Doniyolbiy otaliq (1758–1785) oldi. U mang'it beklariga katta tanholar berib, soliqlarni ko'paytirdi; xalq qo'zg'olonlari ko'paydi, Balx, Hisor, Ko'lob, O'ratepa mustaqillikka intildi.",
        "## Amir Shohmurodning islohotlari",
        "Doniyolbiy taxtni o'g'li Shohmurodga (1785–1800) topshirdi. Shohmurod darveshona hayot kechirgan, bozorda hammollik, pichoq qini yasash bilan kun ko'rgan, adolati uchun xalq uni \"amiri ma'sum\" (begunoh amir) deb atagan. U Buxoro aholisiga tarxon yorlig'i berib, savdo bojini bekor qildi, hunarmandlardan pul yig'ish va majburiy mehnatni taqiqladi, xirojni kamaytirdi, urush xarajati uchun jul solig'ini joriy etdi. Zarafshon, Amudaryo va Qashqadaryo vohalarida sug'orish tizimlari tiklandi, rais va qozi askar mansablari mustahkamlandi. Pul islohoti bilan sof kumush tanga muomalaga chiqarildi, kumushi bor kishi zarbxonada undan pul zarb ettirishi mumkin bo'ldi — bu chayqovchilikning oldini oldi. Mol-mulkka xiyonat qilganlar martabasidan qat'i nazar qattiq jazolangan. Ahmad Donish Shohmurodni adolat nihollarini o'tqazgan hukmdor sifatida ulug'lagan.",
    ],
}

TOPICS = [
    topic(13, "Buxoro xonligida madaniy hayot", TEXT[13], [
        tf("Subhonqulixon Buxoroda \"Dor ush-shifo\" shifoxonasini qurdirgan.", "T", "Tibbiyot madrasasi ham qurilgan."),
        tf("Muhammad Solihning \"Shayboniynoma\"si o'zbek tilida yozilgan.", "T", "U Shayboniyxon yurishlariga bag'ishlangan."),
        tf("Sherdor madrasasini Abdullaxon II qurdirgan.", "F", "Uni Samarqand hokimi Yalangto'sh Bahodir qurdirgan."),
        tf("Xonlik maktablarida tabiiy va texnika fanlari keng o'qitilgan.", "F", "Bu fanlar o'qitilmagan, bu orqada qolishga sabab bo'lgan."),
        mcq("\"Hayvonotnoma\" asarining muallifi kim?", ["Sayido Nasafiy", "Turdi Farog'iy", "Bedil", "Ubaydullaxon"], "Majoziy munozara asari."),
        mcq("\"Abdullanoma\" asarini kim yozgan?", ["Hofiz Tanish al-Buxoriy", "Kamoliddin Binoiy", "Muhammad Haydar", "Muhammad Solih"], "U \"Sharafnomayi shohiy\" deb ham ataladi."),
        mcq("\"Abulma'oniy\" nomi bilan shuhrat qozongan shoir kim?", ["Bedil", "Sayido Nasafiy", "Turdi", "Mashrab"], "Mirzo Abdulqodir Bedil."),
        mcq("Ubaydullaxonning uch devoni jamlangan to'plam qanday nomlangan?", ["Kulliyot", "Devon", "Xazoyin ul-maoniy", "Haftiyak"], "\"Kulliyot\"."),
    ], terms=[
        ("Mudarris", "madrasa o'qituvchisi"),
        ("Otinoyi", "qizlarni o'qituvchi ayol"),
        ("Hikmat", "Yassaviy an'anasidagi diniy-axloqiy she'r"),
    ], dates=[
        ("1644–1721-yillar", "Bedil yashagan"),
        ("XVII asr 1-yarmi", "Sherdor va Tillakori qurildi"),
    ], people=[
        ("Kamoliddin Binoiy", "\"Shayboniynoma\" muallifi"),
        ("Ubaydullaxon", "shoir hukmdor"),
        ("Turdi Farog'iy", "shoir, zulm tanqidchisi"),
        ("Yalangto'sh Bahodir", "Samarqand hokimi"),
    ]),

    topic(14, "Buxoro amirligining tashkil topishi", TEXT[14], [
        tf("1740-yilda Buxoro xonligi Eronga qaram bo'lgan.", "T", "Nodirshoh bilan shartnoma imzolangan."),
        tf("Mang'itlar sulolasi Buxoroni 1920-yilgacha boshqargan.", "T", "1756-yildan 1920-yilgacha."),
        tf("Mang'itlar chingiziylar nasliga mansub bo'lgan.", "F", "Shu sababli ular \"amir\" unvonini qo'llagan."),
        tf("Doniyolbiy soliqlarni kamaytirib, xalq qo'llab-quvvatlashiga erishgan.", "F", "U soliqlarni ko'paytirgan, qo'zg'olonlar ko'paygan."),
        mcq("Mang'itlar sulolasi hokimiyatni qaysi yili to'la egallagan?", ["1756", "1740", "1747", "1785"], "Muhammad Rahim davrida."),
        mcq("Xalq qaysi amirni \"amiri ma'sum\" deb atagan?", ["Shohmurod", "Doniyolbiy", "Muhammad Rahim", "Haydar"], "Begunoh amir."),
        mcq("Shohmurod urush xarajati uchun qaysi soliqni joriy etgan?", ["Jul", "Xiroj", "Zakot", "Jizya"], "Jul."),
        mcq("1736-yilda Amudaryodan o'tgan Eron qo'shiniga kim boshchilik qilgan?", ["Rizoquli", "Nodirshoh", "Shoh Abbos", "Elbarsxon"], "Nodirshohning o'g'li."),
    ], terms=[
        ("Amirlik", "amir boshqaradigan davlat"),
        ("Qo'shbegi", "bosh vazir"),
        ("Tarxon yorlig'i", "soliq va bojdan ozod qiluvchi hujjat"),
    ], dates=[
        ("1740-yil", "Nodirshoh yurishi"),
        ("1747-yil", "Abulfayzxon o'ldirildi"),
        ("1756-yil", "mang'itlar sulolasi hokimiyatga keldi"),
        ("1785–1800-yillar", "Shohmurod hukmronligi"),
    ], people=[
        ("Nodirshoh", "Eron hukmdori"),
        ("Muhammad Rahim", "mang'itlar sulolasi asoschisi"),
        ("Doniyolbiy otaliq", "Buxoro hukmdori"),
        ("Amir Shohmurod", "islohotchi amir"),
    ]),
]
