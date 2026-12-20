"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — II bo'lim, 6–10-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Rozetta toshi Qohira yonida emas, Nil deltasidagi Rashid (Rozetta) shahri yaqinida topilgan.
- 750 ga yaqin iyeroglif «alifbo» emas: belgilar so'z, bo'g'in va tovushlarni bildirgan.
- Giksoslar Misrga mil. avv. XVIII–XVII asrlarda o'rnashgan (darslikda aniq «XVIII asr oxiri»).
"""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    6: [
        "## Nil in'omi",
        "Nil Afrikaning shimoli-sharqidan oqib, O'rtayer dengiziga quyiladi. Uzunligi 6 ming kilometrdan oshadi. Dengiz oldida u bir necha tarmoqqa bo'linadi. Bu joy uchburchakka o'xshagani uchun yunonlar uni delta deb atagan. Daryo har yili toshib, dalalarda unumdor loy qoldirgan.",
        "## Dehqonlar hayoti",
        "Misrliklar bug'doy, arpa, sabzavot va kanop ekkan. Yozda dalalarni suv bosgan, kuzda urug' sepilgan, qishda hosil yig'ilgan. Don katta sopol xumlarda saqlangan. Sigir, qo'y va echki ham boqilgan.",
        "## Hunarmandlar",
        "Misrda 30 dan ortiq kasb bor edi. Misgarlar qurol quygan, kulollar idish yasagan, duradgorlar eshik va deraza tayyorlagan. Oddiy odamlarning uyi papirus poyasidan qurilib, loy bilan suvalgan. Ibodatxonalar esa toshdan bo'lgan.",
        "## Davlatning birlashishi",
        "Avval manzilgohlar \"nom\" degan kichik davlatlarga birlashdi. Ularni nomarxlar boshqardi. Keyin Yuqori va Quyi Misr podsholiklari paydo bo'ldi. Miloddan avvalgi 3000-yillar atrofida Yuqori Misr hukmdori Menes ikkalasini birlashtirdi. U birinchi fir'avn hisoblanadi.",
        "## Poytaxtlar va davrlar",
        "Yangi davlat poytaxti Memfis shahri bo'ldi. Keyin mamlakat yana nomlarga bo'linib ketdi va qaytadan birlashdi. Endi poytaxt Fiva edi. Olimlar Misr tarixini Ilk, Qadimgi, O'rta, Yangi va So'nggi podsholik davrlariga ajratadi.",
    ],
    7: [
        "## Qo'shnilar",
        "Misrning janubida Nubiya bor edi. U yerdan oltin va fil suyagi keltirilgan. G'arbda Liviya cho'llari, shimoli-sharqda Sinay, Falastin va Suriya joylashgan. Sinaydan mis qazib olingan.",
        "## Ilk yurishlar",
        "Fir'avnlar boylik va qul izlab, qo'shnilarga hujum qilgan. Qadimgi podsholik davrida Sinay bosib olindi. O'rta podsholik fir'avnlari Nubiyaning shimolini qo'shib oldi. Bosib olingan yerlar Misrga soliq to'lagan.",
        "## Giksoslar bosqini",
        "Keyin Misrga ko'chmanchi giksoslar bostirib kirdi. Ular ot qo'shilgan jangovar aravalarda jang qilardi. Misr piyodalari ularga bas kelolmadi. Giksoslar Quyi Misrni egalladi. Faqat Fiva hukmdorlari bo'ysunmadi. Fiva fir'avni Yaxmos oxiri bosqinchilarni quvib chiqardi. Shundan Yangi podsholik davri boshlandi.",
        "## Qudratli davlat",
        "Endi Misrning o'zi katta yurishlar qildi. Fir'avn Tutmos III Falastin, Finikiya va Suriyani bo'ysundirdi. Misr o'sha davrning eng kuchli davlatiga aylandi. Lekin uzoq urushlar xazinani bo'shatdi, bo'ysungan xalqlar qo'zg'oldi. Davlat yana zaiflashdi.",
        "## Forslar hukmronligi",
        "Miloddan avvalgi VII asrda Misr yana birlashib, iqtisodi va madaniyati yuksaldi. Ammo bu uzoqqa cho'zilmadi. 525-yilda fors shohi Kambiz II katta qo'shin bilan kelib, Misrni bosib oldi. U Fors davlatining bir qismiga aylandi.",
    ],
    8: [
        "## Ko'p xudolar",
        "Misrliklar juda ko'p xudoga ishongan. Ular xudolar hayvon qiyofasida ham ko'rinadi deb o'ylagan. Shuning uchun mushuk, ho'kiz, qo'chqor va timsohlar muqaddas sanalgan. Din ularning har kungi hayotiga singib ketgan edi.",
        "## Bosh xudolar",
        "Memfisning homiysi Ptax edi. Apis degan qora ho'kiz uning yerdagi timsoli hisoblangan. Fiva xudosi Amon keyin quyosh xudosi Ra bilan birlashdi. Shunday qilib, Amon-Ra bosh xudoga aylandi. Fir'avn quyosh xudosining o'g'li deb e'lon qilingan. Nil xudosi Xapi edi.",
        "## Osiris va Isida",
        "Afsonaga ko'ra, Osiris Misrning dono podshosi bo'lib, odamlarga dehqonchilikni o'rgatgan. Hasadgo'y ukasi Set uni o'ldirgan. Xotini Isida uning tanasini mumiyolab, qayta tiriltirgan. Shundan keyin Osiris o'liklar dunyosining hokimi bo'lgan. Misrliklar shuning uchun o'liklarni mumiyolagan.",
        "## Boshqa xudolar",
        "Tot donolik va yozuv xudosi edi. Anubis marhumlarni kuzatgan. Maat haqiqat va adolat ilohasi, Xatxor esa sevgi va musiqa ilohasi sanalgan.",
        "## Kohinlar",
        "Kohinlar odamlar bilan xudolar orasida vositachi hisoblangan. Ular marosim va qurbonliklarni o'tkazgan. Yulduzlarni kuzatib, Nil qachon toshishini aytgan. Fir'avnlar ibodatxonalarga yer va boylik sovg'a qilgan. Shu sababli kohinlar juda boy va ta'sirli edi.",
    ],
    9: [
        "## Fir'avnlar maqbarasi",
        "Piramida — fir'avn dafn qilingan ulkan tosh inshoot. Eng mashhur uchta piramida Memfis yaqinida turadi. Ular fir'avnlar Xufu, Xafra va Menkaura uchun qurilgan. Piramidalar qadimgi yetti mo'jizadan hozirgacha saqlangan yagonasidir.",
        "## Xufu piramidasi",
        "Yunonlar Xufuni Xeops deb atagan. Uning piramidasi miloddan avvalgi 2600-yillar atrofida qurilgan. Balandligi dastlab 147 metr edi. Unga 2 milliondan ko'proq tosh blok ketgan. Ko'p bloklar ikki tonnadan og'ir. Ichidagi xonada toshdan yasalgan tobut — sarkofag turadi.",
        "## Sfinks",
        "Piramidalar yonida toshdan ishlangan sfinks bor. Uning tanasi sherniki, boshi odamniki. Balandligi 20 metrga yetadi. Odamlar uni \"sahro shohi\" deb atagan.",
        "## Qoyadagi maqbaralar",
        "Yangi podsholikda piramida qurilmay qo'ydi. Fir'avnlar tog'ga o'yilgan maqbaralarga dafn qilindi. Eng mashhuri — Tutanxamon maqbarasi. Uning xazinasi bizgacha deyarli to'liq yetib kelgan.",
        "## Mumiyolash",
        "Misrliklar odam o'lgandan keyin ham yashaydi deb ishongan. Buning uchun tana saqlanishi kerak edi. Kohinlar tanaga maxsus ishlov berib, matoga o'ragan. Bu ish 70 kuncha davom etgan. Afsonaga ko'ra, Osiris sudida yurak tarozida tortilgan. Yengil yurak odamning yaxshi yashaganini bildirgan. Mumiyolash qimmat turgani uchun asosan boylarga nasib etgan.",
    ],
    10: [
        "## Muqaddas yozuv",
        "Misrliklar dastlab so'zlarni rasm bilan yozgan. Yunonlar bu belgilarni iyeroglif deb atagan. Ularning soni 700 dan oshgan. Belgilar toshga o'yilgan yoki papirusga qamish qalamda yozilgan. Papirus — shu nomli o'simlik poyasidan tayyorlangan yozuv materiali. Yozishni kam odam bilgan, shuning uchun kotiblar hurmat qilingan.",
        "## Sirning ochilishi",
        "Asrlar davomida iyerogliflarni hech kim o'qiy olmadi. Nil deltasidagi Rozetta yaqinidan bir tosh topildi. Unda bir xil matn misrcha va yunoncha yozilgan edi. Fransuz olimi Jan-Fransua Shampolyon matnlarni solishtirib, 1822-yilda yozuvni o'qidi. Bu tosh hozir Londondagi Britaniya muzeyida turadi.",
        "## Taqvim",
        "Dehqonlar Nil toshishini oldindan bilishi kerak edi. Kohinlar yulduzlarni kuzatib, yilni 365 kun deb hisobladi. Yil 30 kundan 12 oyga bo'lingan. Qolgan 5 kun bayram bo'lgan.",
        "## Hisob va o'lchov",
        "Kanal va binolar qurish uchun maydonni o'lchash kerak edi. Shu tariqa geometriya rivojlandi. Misrliklar kasr sonlarni ham bilgan. Asosiy o'lchov \"podsho tirsagi\" bo'lib, 52,5 santimetrga teng edi. Vaqt suv soati bilan o'lchangan.",
        "## Madaniy meros",
        "Misr yozuvi, taqvimi va me'morchiligi boshqa xalqlarga katta ta'sir qilgan. Iyerogliflar o'qilgach, olimlar Misr tarixini misrliklarning o'z yozuvlaridan bila boshladi. Malika Nefertiti haykali ham ularning yuksak san'atini ko'rsatadi.",
    ],
}

TOPICS = [
    topic(6, "Nil vodiysi va uning aholisi", TEXT[6], [
        tf("Nil O'rtayer dengiziga quyiladi.", "T", "Quyilish joyi delta deyiladi."),
        tf("Menes birinchi birlashgan Misr hukmdori hisoblanadi.", "T", "U Yuqori Misr podshosi edi."),
        tf("Misrda hosil yozda, suv toshqini paytida yig'ilgan.", "F", "Yozda dalalarni suv bosgan, hosil qishda yig'ilgan."),
        tf("Nomarx — dengizchi degani.", "F", "Nomarx \"nom\"ni boshqargan hokim."),
        mcq("Birlashgan Misrning birinchi poytaxti qaysi?", ["Memfis", "Fiva", "Bobil", "Quddus"], "Keyingi davrda Fiva poytaxt bo'lgan."),
        mcq("Delta so'zi nimadan olingan?", ["Uchburchak yunon harfidan", "Daryo xudosi nomidan", "Fir'avn nomidan", "Baliq nomidan"], "Nil quyilish joyi uchburchakka o'xshaydi."),
        mcq("Toshqin dalalarga nima olib kelgan?", ["Unumdor loy", "Oltin", "Tuz", "Yog'och"], "Shuning uchun hosil mo'l bo'lgan."),
        mcq("Oddiy misrlik uyi nimadan qurilgan?", ["Papirus poyasi va loydan", "Marmardan", "Temirdan", "Shishadan"], "Tosh asosan ibodatxona uchun ishlatilgan."),
    ], terms=[
        ("Nom", "Qadimgi Misrdagi kichik davlat, keyin viloyat"),
        ("Fir'avn", "Qadimgi Misr podshosi"),
        ("Delta", "daryoning tarmoqlanib dengizga quyiladigan joyi"),
    ], dates=[("mil. avv. 3000-yil atrofida", "Misrning birlashishi")],
       people=[("Menes", "birlashgan Misrning birinchi hukmdori")]),

    topic(7, "Qadimgi Misr", TEXT[7], [
        tf("Nubiya Misrning janubida joylashgan.", "T", "U yerdan oltin keltirilgan."),
        tf("Giksoslar faqat piyoda jang qilgan.", "F", "Ular jangovar aravalardan foydalangan."),
        tf("Yaxmos giksoslarni Misrdan haydagan.", "T", "Shundan Yangi podsholik boshlangan."),
        tf("Misrni miloddan avvalgi 525-yilda yunonlar bosib oldi.", "F", "Forslar bosib oldi."),
        mcq("Suriya va Falastinni bo'ysundirgan fir'avn kim?", ["Tutmos III", "Menes", "Xufu", "Tutanxamon"], "Uning davrida Misr juda kuchaygan."),
        mcq("Giksoslarga qaysi shahar bo'ysunmadi?", ["Fiva", "Memfis", "Tir", "Suza"], "Kurash shu shahardan boshlandi."),
        mcq("Misrni bosib olgan fors shohi kim?", ["Kambiz II", "Doro I", "Kir II", "Kserks"], "U Kir II ning o'g'li."),
        mcq("Misrliklar Sinaydan nima olgan?", ["Mis", "Bug'doy", "Papirus", "Ipak"], "U yerda mis konlari bo'lgan."),
    ], terms=[
        ("Giksoslar", "Misrga bostirib kirgan ko'chmanchi qabilalar"),
        ("Sulola", "bir oiladan chiqqan hukmdorlar qatori"),
        ("Yangi podsholik", "Misrning eng kuchaygan davri"),
    ], dates=[("mil. avv. 525-yil", "forslar Misrni bosib oldi")],
       people=[
        ("Yaxmos", "giksoslarni yenggan fir'avn"),
        ("Tutmos III", "katta yurishlar qilgan fir'avn"),
    ]),

    topic(8, "Qadimgi Misrda din", TEXT[8], [
        tf("Misrliklar bitta xudoga ishongan.", "F", "Ular ko'p xudoga sig'ingan."),
        tf("Apis qora ho'kiz qiyofasida tasvirlangan.", "T", "U Ptaxning timsoli edi."),
        tf("Fir'avn quyosh xudosining o'g'li hisoblangan.", "T", "Bu uning hokimiyatini mustahkamlagan."),
        tf("Osirisni xotini Isida o'ldirgan.", "F", "Uni ukasi Set o'ldirgan."),
        mcq("Amon-Ra nimaning xudosi edi?", ["Quyoshning", "Nilning", "Urushning", "Dengizning"], "Amon va Ra birlashtirilgan."),
        mcq("Maat nimaning ilohasi?", ["Haqiqat va adolatning", "Dengizning", "Olovning", "Savdoning"], "Osiris sudi bilan ham bog'liq."),
        mcq("Nega kohinlar ta'sirli edi?", ["Marosim va Nil toshqini vaqtini bilgani uchun", "Savdo qilgani uchun", "Qo'shin tuzgani uchun", "Chet eldan kelgani uchun"], "Ibodatxonalar ham juda boy edi."),
        mcq("Marhumlarni kuzatuvchi xudo kim?", ["Anubis", "Tot", "Xapi", "Ptax"], "Mumiyolash bilan bog'langan."),
    ], terms=[
        ("Kohin", "ibodatxona xizmatchisi, marosim o'tkazuvchi"),
        ("Qurbonlik", "xudolarga atab berilgan narsa"),
        ("Ibodatxona", "xudolarga sig'inadigan bino"),
    ], people=[
        ("Osiris", "o'liklar dunyosi xudosi"),
        ("Isida", "Osirisning xotini"),
        ("Tot", "donolik va yozuv xudosi"),
    ]),

    topic(9, "Piramidalar va daxmalar", TEXT[9], [
        tf("Piramidalar fir'avnlar uchun maqbara bo'lgan.", "T", "Ichida sarkofag turgan."),
        tf("Sfinksning boshi sherniki, tanasi odamniki.", "F", "Aksincha: boshi odamniki, tanasi sherniki."),
        tf("Mumiyolash taxminan 70 kun davom etgan.", "T", "Uni kohinlar bajargan."),
        tf("Tutanxamon eng katta piramidaga dafn qilingan.", "F", "U tog'ga o'yilgan maqbaraga dafn qilingan."),
        mcq("Yunonlar Xufuni qanday atagan?", ["Xeops", "Menes", "Xafra", "Apis"], "Eng katta piramida uniki."),
        mcq("Xufu piramidasining dastlabki balandligi qancha?", ["147 metr", "20 metr", "52 metr", "500 metr"], "20 metr — sfinksning balandligi."),
        mcq("Osiris sudida nima tortilgan?", ["Yurak", "Oltin", "Bug'doy", "Papirus"], "Yaxshi odamning yuragi yengil bo'lgan."),
        mcq("Sarkofag nima?", ["Tosh tobut", "Yozuv qalami", "Suv soati", "Qayiq"], "Unga mumiya qo'yilgan."),
    ], terms=[
        ("Piramida", "fir'avnning ulkan tosh maqbarasi"),
        ("Mumiya", "maxsus ishlov berib saqlangan jasad"),
        ("Sfinks", "odam boshli sher haykali"),
    ], dates=[("mil. avv. 2600-yillar", "Xufu piramidasi qurildi")],
       people=[
        ("Xufu", "eng katta piramida egasi"),
        ("Tutanxamon", "xazinasi topilgan yosh fir'avn"),
    ]),

    topic(10, "Qadimgi Misr madaniyati", TEXT[10], [
        tf("Iyerogliflarni Shampolyon o'qigan.", "T", "1822-yilda."),
        tf("Misr taqvimida yil 365 kundan iborat edi.", "T", "12 oy va 5 bayram kuni."),
        tf("Papirus — loy taxtacha.", "F", "U o'simlik poyasidan tayyorlangan."),
        tf("Misrda hamma yozishni bilgan.", "F", "Savodli odamlar kam bo'lgan."),
        mcq("Rozetta toshi nega muhim?", ["Bir matn ikki tilda yozilgani uchun", "Oltindan yasalgani uchun", "Fir'avn tobuti bo'lgani uchun", "Taqvim chizilgani uchun"], "Yunoncha matn misrchani ochishga yordam berdi."),
        mcq("\"Podsho tirsagi\" nimani o'lchagan?", ["Uzunlikni", "Og'irlikni", "Vaqtni", "Issiqlikni"], "52,5 santimetrga teng."),
        mcq("Geometriya nega rivojlandi?", ["Yer va binolarni o'lchash uchun", "Urush uchun", "Musiqa uchun", "Ov uchun"], "Kanal qazish ham hisob talab qilgan."),
        mcq("Vaqt nima bilan o'lchangan?", ["Suv soati", "Qo'l soati", "Kompas", "Tarozi"], "Suv bir bo'limdan ikkinchisiga oqqan."),
    ], terms=[
        ("Iyeroglif", "Misr yozuvidagi rasm-belgi"),
        ("Papirus", "o'simlik poyasidan tayyorlangan yozuv materiali"),
        ("Astronomiya", "osmon jismlari haqidagi fan"),
    ], dates=[("1822-yil", "Misr yozuvi o'qildi")],
       people=[("Jan-Fransua Shampolyon", "iyerogliflarni o'qigan fransuz olimi")]),
]
