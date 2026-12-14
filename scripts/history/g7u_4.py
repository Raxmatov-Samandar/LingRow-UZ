"""7-sinf «O'zbekiston tarixi» (2022) — 18–21-mavzular (arablar istilosi, VIII asr). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VII–X asrlar"

TEXT = {
    18: [
        "## Sosoniylarning qulashi",
        "Ichki nizolar hamda eftaliylar, Vizantiya va turkiylar bilan tinimsiz urushlar Eronni holdan toydirgan edi; mahalliy hukmdorlar ham arablarga qarshi markazga yordam bermadi. Natijada Sosoniylar saltanati Arab xalifaligi qo'shinlari tomonidan zabt etildi va istilochilarga Movarounnahr tomon yo'l ochildi.",
        "## Turondagi tarqoqlik",
        "Bu paytda O'rta Osiyodagi hokimliklar G'arbiy Turk xoqonligi vassali bo'lsa-da, ichki siyosatda mustaqil edi; kuchli markaz yo'q, o'lka mulklar konfederatsiyasidan iborat edi. Sug'd va Toxariston mulklarga, Farg'ona hokimliklarga bo'lingan, Choch va Iloq yarim mustaqil mulk edi; Ustrushona, Chag'oniyon, Kabodiyon, Xuttalon, Rasht, Darvoz, Badaxshon ham o'z hokimlariga ega edi. Bu tarqoqlik xalqlarning arablarga qarshi birlashishiga to'siq bo'ldi. Arablarga qarshi fors, turk va sug'd ittifoqi Balxni qaytarib olgan bo'lsa-da, sosoniy amaldorlar turklar bilan birlashishdan bosh tortib, arablar bilan kelishdi. G'arbiy turklar esa Tan imperiyasining hujumlari sababli ikki frontda kurashishga majbur edi.",
        "## Istilo bosqichlari",
        "651-yilda arablar Marvni, so'ng Shimoliy Afg'oniston, Shimoli-Sharqiy Eron va Janubiy Turkmanistondan Amudaryogacha bo'lgan yerlarni egalladi; bu hududni Xuroson deb atab, markazini Marv qildi. Amudaryodan shimoldagi yerlarni ular Movarounnahr — \"daryoning narigi tomoni\" deb atadi. Hujumlar 654-yilda Maymurg' va 667-yilda Chag'oniyondan boshlandi. 673-yil kuzida arablar Amudaryodan o'tib, Poykand va Romitanni egalladi, Termiz ham bosib olindi. Narshaxiy yozishicha, o'shanda Buxoroni o'g'li Tag'shoda yosh bo'lgani uchun bir xotin hukmdor boshqargan. Xuroson noibi Qutayba ibn Muslim 705–715-yillarda Chag'oniyon, Poykand, Buxoro, Naxshab, Kesh, Xorazm, Samarqand, Choch va Farg'onani bosib oldi.",
        "## Qarshilik",
        "Arablarga qarshi Sug'd ixshidlari, buxorxudotlar, Kesh va Nasaf hokimlari, Choch tudunlari, Farg'ona ixshidlari va Toxariston yabg'ulari birlashdi; Turkash xoqonligi hukmdori Suluxon ularga yordam berdi. Ammo arablar turklar va sug'diylar o'rtasiga nifoq solgan, Kesh, Nasaf va Xorazm kabi hokimliklar esa arablarni qo'llab-quvvatlagan. 720-yilda Sug'd ixshidi G'urak va Panjikent hokimi Divashtich boshchiligida qo'zg'olon boshlanib, Yettisuvdan kelgan turk lashkarlari bilan arablarga qattiq zarba berildi. Arablar Turonni deyarli yuz yil davomida katta kuch va talafot evaziga egalladi. Darslik g'alabaning asosiy sababini xalifalik qudratidan ko'ra Turon aholisining o'z vaqtida birlasha olmaganida ko'radi.",
        "## Islomlashtirish siyosati",
        "Turon ikki qismga bo'lindi: Movarounnahr va Arodi atturk — \"turklar yerlari\", ya'ni arablarga bo'ysunmagan hududlar. Ixshid, buxorxudot kabi mahalliy hukmdorlar mavqeini saqlab, arablar uchun soliq yig'ib turdi. Xalifalik ma'muriyati xristianlikdan boshqa dinlarni soxta deb e'lon qilib, ibodatxonalarni buzdi. Islomni qabul qilganlar dastlab xiroj va jiz'yadan ozod qilingan, qabul qilmaganlar jon solig'i — jiz'ya to'lagan. Ko'pchilik nomigagina musulmon bo'lgani uchun Qur'on suralarini yod olish sharti qo'yildi. Xuroson noibi Ashros musulmonlardan xiroj va jiz'ya olmaslikka qaror qildi, arab lashkarboshilari bilan mulkdor dehqonlar o'rtasida quda-andachilik aloqalari o'rnatildi. Qutayba ibn Muslim 704-yilda Xurosonga noib etib yuborilgan, unga masjid va madrasalar qurish ham yuklatilgan edi.",
    ],
    20: [
        "## Abu Muslim harakati",
        "VIII asrning 40-yillarida xalifalikda taxt uchun kurash kuchaydi. Xalifa Marvon Muhammad davrida xiroj oshirilgani va aholi majburiy hasharlarga jalb etilgani umaviylarga qarshi noroziligini avjga chiqardi. Abbosiylar viloyatlarga targ'ibotchilar yubordi, ulardan biri kufalik Abu Muslim edi. U Xurosonda aholini payg'ambar avlodlarini qo'llashga chaqirdi, uni avval arab zodagonlari, so'ng mahalliy dehqonlar qo'llab-quvvatladi. Tarafdorlari qora kiyim kiygan — bu motam ramzi va jangda o'zlarini umaviylardan ajratuvchi belgi edi. Abu Muslim Marvni, so'ng xalifalik poytaxti Damashqni egalladi va 750-yilda taxtga abbosiylardan Abul Abbos Saffoh o'tirdi.",
        "## Talas jangi va qog'oz",
        "Abu Muslimning obro'si oshib borgani abbosiylarni xavotirga soldi va u Xuroson va Movarounnahrga noib qilib yuborildi. Sharqiy Turk xoqonligi Uyg'ur xoqonligi tomonidan tugatilgach, Tan imperiyasining tahdidi kuchaydi. 750-yilda koreys millatiga mansub Gao Syanchji boshchiligidagi Xitoy qo'shini farg'onaliklar bilan birga Chochni vayron qildi; Choch hokimining o'g'li arablardan yordam so'radi. 751-yil iyulida Ziyod ibn Solih boshchiligidagi qo'shin Talas daryosi bo'yida Xitoy qo'shini bilan to'qnashdi. Jang 5 kun davom etdi; qarluqlar xitoyliklar tomonida jang qilishdan bosh tortib, ularning orqasiga zarba berdi va Xitoy qo'shini yakson qilindi. Talas jangi Tan imperiyasining O'rta Osiyoni egallash siyosatiga chek qo'ydi. Asir tushgan xitoylik hunarmandlar Samarqandga keltirilib, qog'oz ishlab chiqarish sirlarini o'rgatgan; IX asrga kelib Samarqand qog'ozi Sharq va G'arb bozorlarini egalladi.",
        "## Samarqand qog'ozi",
        "Qog'oz asosan tut daraxti po'stlog'idan, shuningdek paxta va ipakdan tayyorlangan. Oq rangli \"Samarqand sulton qog'ozi\" yupqa, silliq va yumshoq bo'lgan, \"Samarqand shoyi qog'ozi\" och sariq — novvot rangda edi. \"Miri Ibrohimiy\" yuzida dumaloq suv tomchisi izlari bo'lgan, \"Nimkanop\" ipak qoldiqlari va po'stloq tolasidan tayyorlangani uchun dolchin rangda edi. Arab tarixchisi Maqdisiy Xorazm kamonlari, Choch sopol idishlari va Samarqand qog'ozini Ipak yo'lidagi eng mashhur mollar qatorida tilga olgan.",
        "## Muqanna qo'zg'oloni",
        "Abu Muslimdan xavfsiragan xalifa uni saroyga chaqirib qatl ettirdi va Xuroson hamda Movarounnahrda abbosiylarga qarshi harakatlar avj oldi. VIII asr oxiridagi \"Oq kiyimlilar\" qo'zg'oloniga hunarmand Hoshim ibn Hakim boshchilik qilgan; u yuziga ko'k parda tutib yurgani uchun \"Muqanna\" — \"Niqobdor\" deb atalgan. Muqanna Xurosonda kichik lashkarboshilikdan vazirlikkacha ko'tarilgan va Mazdak g'oyalariga asoslangan ijtimoiy tenglik ta'limotini targ'ib qilgan. Uning qarorgohi Kesh vohasidagi Som qal'asi bo'lib, harakat ayniqsa Sug'dda avj olib, Iloq va Shoshga ham tarqaldi. 783-yilda Som qal'asi uzoq qamaldan so'ng taslim bo'ldi, Muqanna esa taslim bo'lishni istamay, o'z joniga qasd qildi.",
        "## Rofe ibn Lays va natijalar",
        "806-yilda Samarqandda Rofe ibn Lays boshchiligida qo'zg'olon ko'tarilib, Shosh, Farg'ona, Buxoro, Naxshab va Xorazmga tarqaldi. Xuroson noibi Ma'mun Somonxudotning nabiralari — Nuh, Ahmad va Yahyodan yordam so'radi va ular Rofe ibn Laysni taslim bo'lishga majbur qildi. Bu kurashlar xalifalik hukmronligini zaiflashtirdi. VIII asrdan mahkama ishlarida turkiy, xorazmiy, sug'diy va boxtariy til va yozuvlar o'rnini arab tili egallay boshladi, islomiy ismlar rasm bo'ldi va aholining ko'pchiligi asta-sekin islomni qabul qildi.",
    ],
}

TOPICS = [
    topic(18, "VII–VIII asr boshlarida Turonda siyosiy vaziyat", TEXT[18], [
        tf("Marv arablar egallagan birinchi Xuroson shahri bo'lgan.", "T", "651-yilda."),
        tf("Qutayba ibn Muslim Movarounnahrni 651-yilda to'liq bosib olgan.", "F", "U 705–715-yillarda bosib olgan."),
        tf("Kesh, Nasaf va Xorazm kabi hokimliklar arablarni qo'llab-quvvatlagan.", "T", "Bu istilo muvaffaqiyatini ta'minlagan."),
        tf("Qutayba ibn Muslim Samarqandda vafot etgan.", "N", "Uning vafot etgan joyi aytilmagan."),
        mcq("\"Movarounnahr\" so'zining ma'nosi nima?", ["Daryoning narigi tomoni", "Turklar yerlari", "Ikki daryo oralig'i", "Quyosh chiqadigan yurt"], "\"Daryoning narigi tomoni\"."),
        mcq("720-yilgi qo'zg'olonga kimlar boshchilik qilgan?", ["G'urak va Divashtich", "Abu Muslim va Saffoh", "Muqanna va Rofe", "Kidar va Bumin"], "Sug'd ixshidi G'urak va Panjikent hokimi Divashtich."),
        mcq("Islomni qabul qilmaganlardan olingan jon solig'i qanday atalgan?", ["Jiz'ya", "Xiroj", "Ushr", "Zakot"], "Jiz'ya."),
        mcq("Arablarga qarshi kurashgan Turkash xoqonligi hukmdori kim?", ["Suluxon", "To'n yabg'u", "Istami", "Bumin"], "Suluxon."),
    ], terms=[
        ("Xuroson", "arablar Marv markazli qilib atagan viloyat"),
        ("Arodi atturk", "\"turklar yerlari\" — arablarga bo'ysunmagan hududlar"),
        ("Xiroj", "yer solig'i"),
        ("Jiz'ya", "islomni qabul qilmaganlardan olingan jon solig'i"),
    ], dates=[
        ("651-yil", "arablar Marvni egalladi"),
        ("673-yil", "arablar Buxoro hududiga bostirib kirdi"),
        ("705–715-yillar", "Qutayba Movarounnahrni bosib oldi"),
        ("720-yil", "G'urak va Divashtich qo'zg'oloni"),
    ], people=[
        ("Qutayba ibn Muslim", "Xuroson noibi, sarkarda"),
        ("G'urak", "Sug'd ixshidi"),
        ("Divashtich", "Panjikent hokimi"),
        ("Suluxon", "Turkash xoqonligi hukmdori"),
    ]),

    topic(20, "VIII asrda Xuroson va Movarounnahr", TEXT[20], [
        tf("Abu Muslim tarafdorlari qora kiyim kiygan.", "T", "Shunday."),
        tf("Talas jangida xitoyliklar g'alaba qilgan.", "F", "Xitoy qo'shini yakson qilingan."),
        tf("Muqanna Mazdak g'oyalarini targ'ib qilgan.", "T", "Ijtimoiy tenglik g'oyalarini."),
        tf("Abu Muslim qatl etilgach, uning o'g'li Xuroson noibi bo'lgan.", "N", "Bu haqda ma'lumot berilmagan."),
        mcq("Abbosiylardan birinchi bo'lib taxtga kim o'tirgan?", ["Abul Abbos Saffoh", "Marvon Muhammad", "Ma'mun", "Muoviya I"], "Abul Abbos Saffoh, 750-yilda."),
        mcq("Talas jangi qachon bo'lgan?", ["751-yil iyulida", "651-yilda", "783-yilda", "806-yilda"], "751-yil iyulida."),
        mcq("Muqanna qarorgohi qaysi qal'a bo'lgan?", ["Som qal'asi", "Tuproqqal'a", "Varaxsha", "Afrosiyob"], "Kesh vohasidagi Som qal'asi."),
        mcq("Rofe ibn Laysni taslim bo'lishga kimlar majbur qilgan?", ["Somonxudotning nabiralari", "Abu Muslim", "Qutayba", "Gao Syanchji"], "Nuh, Ahmad va Yahyo."),
    ], terms=[
        ("Abbosiylar", "750-yildan xalifalikda hukmron sulola"),
        ("Muqanna", "\"Niqobdor\", Hoshim ibn Hakim laqabi"),
        ("Mazdakiylik", "mulkiy tenglik g'oyasidagi ta'limot"),
    ], dates=[
        ("750-yil", "abbosiylar hokimiyatga keldi"),
        ("751-yil", "Talas jangi"),
        ("783-yil", "Muqanna qo'zg'oloni bostirildi"),
        ("806-yil", "Rofe ibn Lays qo'zg'oloni"),
    ], people=[
        ("Abu Muslim", "abbosiylar targ'ibotchisi, Xuroson noibi"),
        ("Ziyod ibn Solih", "Talasdagi arab sarkardasi"),
        ("Gao Syanchji", "Xitoy sarkardasi"),
        ("Hoshim ibn Hakim (Muqanna)", "\"Oq kiyimlilar\" qo'zg'oloni rahbari"),
        ("Rofe ibn Lays", "806-yilgi qo'zg'olon rahbari"),
    ]),
]
