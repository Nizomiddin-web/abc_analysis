# -*- coding: utf-8 -*-
"""3D ABC matrix reference data (27 combinations).

Source: internal handbook "ABC TAHLIL — 3D KOMBINATSIYA QO'LLANMASI".

Position order of the 3-letter code:
  1 — Sotuv summasi (Revenue)
  2 — Marja (Profit)
  3 — Miqdor (Quantity)

Each entry provides:
  code       — stable short id used by the recommendation_code Selection field
  short      — one-line English recommendation (used in the Action column)
  label      — short Uzbek name of the combination
  meaning    — "Ma'no" — what the code means
  department — "Mas'ul bo'lim" — responsible team
  actions    — list of "Aniq tavsiyalar" (specific action items)
"""

MATRIX_DATA = {
    'AAA': {
        'code': 'star',
        'short': "Star product. Keep high stock, premium placement, never out of stock.",
        'label': "Qahramon (Champion)",
        'meaning': "Sotuv summasi, marja va miqdor — uchta o'lchov bo'yicha ham yuqori. "
                   "Bu biznesning eng yulduzli mahsuloti: ko'p sotiladi, yaxshi foyda beradi va katta aylanma hosil qiladi.",
        'department': "Direktor + Kategoriya menejeri + Sotib olish bo'limi",
        'actions': [
            "Hech qachon tugamasligi 1-darajali ustuvorlik — real-time zaxira monitoringi o'rnatilsin",
            "Kamida 2-3 ta alternativ yetkazib beruvchi bilan shartnoma (riskni taqsimlash)",
            "Do'konda ko'z darajasidagi javon, kassa yaqini, vitrina oldida joylashtirish",
            "Talab prognozi (demand forecasting) va xavfsizlik zaxirasi (safety stock) yuqori darajada",
            "Marketing kampaniyalari va aktsiyalarning birinchi nomzodi",
            "Yetkazib beruvchi bilan yiliga qayta muzokara — hajmga qarab pastroq tannarx talab qilish",
            "Mahsulot yo'qolishi yoki buzilishiga bog'liq xavfsizlik choralari (videokamera, maxsus saqlash)",
        ],
    },
    'AAB': {
        'code': 'premium',
        'short': "Top revenue & profit. Premium product, maintain availability.",
        'label': "Premium Ijrochi",
        'meaning': "Daromad va marja yuqori, lekin miqdor o'rtacha. Demak, mahsulot nisbatan qimmat va foydali, "
                   "lekin har kungi ommaviy talabda emas.",
        'department': "Marketing bo'limi + Kategoriya menejeri",
        'actions': [
            "Asosiy maqsad — sotuv chastotasini oshirish (B → A ko'tarish)",
            "Mahsulot ko'rinishini kuchaytirish: vitrina, e-commerce'da yuqori o'rin, POS materiallari",
            "Bundle qilish — mashhur AAA tovarlar bilan birga paket taklif etish",
            "CRM orqali targeted reklama (avval shu turdagi mahsulot sotib olganlarga)",
            "Sotuvchilarga upsell bo'yicha maxsus trening berish",
            "Zaxira A toifa darajasida emas, lekin tugab qolmasligi uchun safety stock ushlash",
        ],
    },
    'AAC': {
        'code': 'high_value',
        'short': "High value, low volume. Luxury/B2B item - ensure availability.",
        'label': "Lyuks / Premium Niche",
        'meaning': "Sotuv summasi va marja yuqori, miqdor past. Klassik premium/lyuks tovar: har bitta mahsulot qimmat, "
                   "kam sotiladi, lekin har biridan katta foyda keladi.",
        'department': "Kategoriya menejeri + Marketing bo'limi (VIP segment)",
        'actions': [
            "Hajmni majburlab oshirmaslik — ekskluzivlik qiymatning bir qismi",
            "Minimal, lekin ishonchli zaxira (odatda 1-3 dona)",
            "VIP mijozlar bazasini yuritish va shaxsiy taklif yuborish",
            "Premium qadoqlash, premium taqdimot, maxsus zona ajratish",
            "Chegirma BERMASLIK — aksiya brendni pasaytiradi",
            "Pre-order yoki buyurtma asosida ishlash — zaxirani kamaytirish uchun",
            "Consultative selling — sotuvchi ekspert sifatida maslahat berishi kerak",
        ],
    },
    'ABA': {
        'code': 'popular_low_margin',
        'short': "Popular seller, low margin. Renegotiate cost or raise price.",
        'label': "Hajm Yetakchi",
        'meaning': "Sotuv va miqdor yuqori, marja o'rtacha. Ko'p sotiladigan, katta aylanma keltiradigan, "
                   "lekin foydaliligi mukammal emas.",
        'department': "Sotib olish bo'limi (asosiy) + Kategoriya menejeri",
        'actions': [
            "BIRINCHI ustuvorlik — marjani ko'tarish (hajm katta bo'lgani uchun har 1% katta ta'sir beradi)",
            "Yetkazib beruvchi bilan hajmga qarab chegirma muzokarasi",
            "To'g'ridan-to'g'ri ishlab chiqaruvchidan olish imkoniyatini o'rganish",
            "Private label (o'z brendi) muqobili yaratish bo'yicha tahlil",
            "Logistika xarajatini optimallashtirish (konsolidatsiya, to'laqonli yuk)",
            "Narxni ehtiyotkorlik bilan 2-5% ko'tarib A/B test o'tkazish",
        ],
    },
    'ABB': {
        'code': 'solid',
        'short': "Solid performer. Monitor pricing and supply.",
        'label': "Mustahkam Ijrochi",
        'meaning': "Daromad yuqori, marja va miqdor o'rtacha. Barqaror, ishonchli tovar — kutilmagan tomoni yo'q.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Status quo'ni saqlash, ohista optimallashtirish",
            "Bir o'lchovni A ga ko'tarish bo'yicha eksperiment (narx yoki ko'rinish)",
            "Doimiy zaxira monitoringi — haftalik tekshirish",
            "Qo'shimcha aksessuar yoki komplekt sifatida cross-sell",
            "Sourcing'ni yiliga bir marta qayta ko'rish",
        ],
    },
    'ABC': {
        'code': 'slow_high_value',
        'short': "High value but slow. Review pricing or bundle.",
        'label': "Anomaliya (Bir martalik yirik sotuv)",
        'meaning': "Daromad yuqori, marja o'rtacha, miqdor juda past. Bu shubhali signal — ehtimol bitta yirik mijoz "
                   "katta hajmda bir marta sotib olgan, doimiy talab emas.",
        'department': "Sotuv bo'limi + Moliya bo'limi",
        'actions': [
            "ALOHIDA tahlil — sotuv tarixini chuqur o'rganish: bir necha mijozmi yoki bitta?",
            "Concentration risk bahosi (bitta mijozga bog'liqlik xavfli)",
            "B2B sotuv bo'lsa — shartnoma sharti va to'lov shartlarini tekshirish",
            "Forecast'ga bir martalik katta sotuvni kiritmaslik (aldamasligi uchun)",
            "Doimiy talab yo'qligi tasdiqlansa — zaxira saqlamaslik, buyurtma asosida ishlash",
        ],
    },
    'ACA': {
        'code': 'commodity',
        'short': "Commodity item, high volume, thin margin. Check profitability.",
        'label': "Trafik Haydovchi (Major Loss Leader)",
        'meaning': "Daromad va miqdor yuqori, marja past. Juda ko'p sotiladi, katta aylanma, lekin har bittadan foyda kam. "
                   "Odatda raqobat kuchli bo'lgan commodity tovarlar.",
        'department': "Sotib olish bo'limi + Marketing bo'limi",
        'actions': [
            "Bu tovarlar mijozni do'konga olib keladi — SAQLASH zarur",
            "Marjani ko'tarish yo'li: yetkazib beruvchi bilan muzokara, hajm chegirmasi, direct import",
            "Yoniga yuqori marjali (AAB, BAB) tovarlarni joylashtirish — cross-sell",
            "Narxni raqobatchidan past tutish, lekin minimal foyda chizig'ini saqlash",
            "Logistika optimizatsiyasi — truck load planning, kamroq etkazib berish chastotasi",
            "Aktsiya bilan mijoz jalb qilish, keyin asosiy foyda boshqa mahsulotlardan",
        ],
    },
    'ACB': {
        'code': 'volume_driver',
        'short': "Volume driver. Good for traffic, margin improvement needed.",
        'label': "Past Marja, O'rta Hajm",
        'meaning': "Daromad yuqori, marja past, miqdor o'rtacha. Mahsulot qimmat, lekin foydaliligi yomon — "
                   "katta narx bilan kichik foyda.",
        'department': "Sotib olish bo'limi + Kategoriya menejeri",
        'actions': [
            "Sourcing audit — alternativ yetkazib beruvchilarni qidirish",
            "Tannarx xarajatlarini batafsil tahlil qilish (logistika, import, saqlash)",
            "Bundle qilish — effektiv marjani ko'tarish uchun",
            "Narxni qayta belgilash bo'yicha hisob-kitob",
            "Agar 6 oyda marja ko'tarilmasa — assortimentdan chiqarish bo'yicha qaror",
        ],
    },
    'ACC': {
        'code': 'cash_cow_risk',
        'short': "Revenue without profit. Re-evaluate cost structure.",
        'label': "Shubhali Yirik Sotuv",
        'meaning': "Daromad yuqori, lekin marja va miqdor past. Anomal holat — katta narxda, kam sotiladi va foydasiz.",
        'department': "Moliya bo'limi + Direktor",
        'actions': [
            "DARHOL tahlil — bu sotuvning iqtisodiy mohiyatini tushunish",
            "Ehtimol: bir martalik korporativ buyurtma past marja bilan",
            "Yashirin xarajatlarni tekshirish (kreditlash, qaytarib olish, kafolat)",
            "Agar doimiy bo'lsa — assortimentdan chiqarish eng kuchli kandidat",
            "Bu tovar saqlash xarajati va kapital qotishiga arzimaydi",
        ],
    },
    'BAA': {
        'code': 'profit_leader',
        'short': "Profit & volume leader. Scale marketing to grow revenue.",
        'label': "Yulduz Nomzodi",
        'meaning': "Marja va miqdor yuqori, sotuv summasi o'rtacha. Arzon-foydali-mashhur — juda perspektivli tovar, "
                   "AAA ga aylanish potentsiali katta.",
        'department': "Marketing + Sotib olish bo'limi",
        'actions': [
            "O'SISH potentsiali katta — AAA ga aylantirish strategik maqsad",
            "Agressiv marketing va ko'rinishni oshirish",
            "Narxni biroz ko'tarib test qilish (marja yuqori, kichik narx ko'tarilishi talabni juda kamaytirmaydi)",
            "Yangi geografiya, yangi kanallarga chiqarish (online, boshqa filiallar)",
            "Yetkazib beruvchi bilan yanada yaxshi hajm shartlari",
            "Sotuvchilar uchun motivatsiya — bu tovarni faol taklif qilish",
        ],
    },
    'BAB': {
        'code': 'hidden_gem',
        'short': "Hidden gem - high profit. Promote more aggressively.",
        'label': "Foydali Balansli",
        'meaning': "Marja yuqori, sotuv summasi va miqdor o'rtacha. Foydali, lekin keng tarqalmagan.",
        'department': "Marketing + Kategoriya menejeri",
        'actions': [
            "Daromad va miqdorni ko'tarish bo'yicha ishlash",
            "Maqsadli mijozlar profilini aniqlash va targeting",
            "Demo, sinov namunasi yoki kichik aksiya orqali birinchi sotib olishga undash",
            "Sotuvchilar diqqatini jalb qilish — bu foydali tovar ekani",
            "Marketing ROI aniq hisoblanishi kerak",
        ],
    },
    'BAC': {
        'code': 'niche_profit',
        'short': "Niche high-profit item. Keep, target specific customers.",
        'label': "Maxsus Foydali",
        'meaning': "Marja yuqori, sotuv o'rtacha, miqdor past. Kam sotiladi, lekin har bir sotuvdan yaxshi foyda. "
                   "Niche mahsulot.",
        'department': "Marketing + Kategoriya menejeri",
        'actions': [
            "Maqsadli mijozlar segmentini aniq belgilash",
            "Specialist / expert mahsulot sifatida pozitsiyalash",
            "Minimal zaxira, lekin kafolatli mavjudlik",
            "Mijoz uchun ekspert maslahat xizmati",
            "Niche kanallar va forumlarda reklama",
        ],
    },
    'BBA': {
        'code': 'balanced',
        'short': "Balanced mid-tier product. Maintain.",
        'label': "Mashhur O'rtacha",
        'meaning': "Sotuv va marja o'rtacha, miqdor yuqori. Tez-tez sotiladi, lekin har biridan kichik daromad va o'rtacha foyda.",
        'department': "Sotib olish bo'limi + Kategoriya menejeri",
        'actions': [
            "Hajm yuqori bo'lgani uchun marjani ko'tarish katta effekt beradi",
            "Sourcing optimallashtirish — birinchi ustuvorlik",
            "Logistika va saqlash xarajatlarini kamaytirish",
            "Kichik narx oshirishi (1-3%) — mijozlar sezmaydi, foyda oshadi",
            "Premium variant taklif qilish — qo'shimcha sotuv imkoniyati",
        ],
    },
    'BBB': {
        'code': 'standard',
        'short': "Standard assortment. Keep as filler inventory.",
        'label': "O'rtacha Tovar",
        'meaning': "Uchala o'lchov ham o'rtacha. Biznesning asosiy massa tovari — hech qaysi tarafda ajralmaydigan.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Biror yo'nalishda kuchaytirish bo'yicha eksperiment",
            "Doimiy kuzatuv — yuqoriga yoki pastga harakatni erta aniqlash",
            "A/B testlar uchun yaxshi obyekt (narx, joylashuv, qadoqlash)",
            "Resurslarni ortiqcha sarflanmaslik — lekin kuzatuv uzilmasligi",
            "Mavsumiylikni tahlil qilish",
        ],
    },
    'BBC': {
        'code': 'mid_slow',
        'short': "Mid-tier but slow. Reduce stock levels.",
        'label': "O'rta Past Hajm",
        'meaning': "Sotuv va marja o'rtacha, miqdor past. Mahsulot o'rtacha narxda, lekin kam sotiladi.",
        'department': "Marketing + Kategoriya menejeri",
        'actions': [
            "Past hajmning sababini aniqlash (joy, narx, talab, ko'rinish)",
            "Qisqa muddatli aksiya bilan sinash",
            "Qayta joylashtirish (replanogram) — ko'rinarliroq joyga",
            "Agar 6 oyda yaxshilanmasa — assortimentdan chiqarish bo'yicha qaror",
            "Mahsulot tavsifi va vizualini yaxshilash (ayniqsa onlayn)",
        ],
    },
    'BCA': {
        'code': 'high_volume_low_margin',
        'short': "High volume, low margin. Consider price optimization.",
        'label': "Mashhur Lekin Past Marja",
        'meaning': "Sotuv o'rtacha, miqdor yuqori, marja past. Ko'p sotiladi, lekin foyda juda kichik.",
        'department': "Sotib olish bo'limi",
        'actions': [
            "Marjani ko'tarish KRITIK — hajm yuqori, har foiz ulkan ta'sir beradi",
            "Sourcing — birinchi ustuvorlik (alternativ yetkazib beruvchi, direct import)",
            "Private label yoki arzonroq alternativ qidirish",
            "Narx eksperimenti — 2-3% ko'tarishning talabga ta'sirini o'lchash",
            "Logistika va saqlash xarajatlarini qayta ko'rib chiqish",
        ],
    },
    'BCB': {
        'code': 'ok_filler',
        'short': "OK filler. Minimal action required.",
        'label': "Zaif Foydali",
        'meaning': "Sotuv va miqdor o'rtacha, marja past. Past foydalilik bilan biznesga kichik hissa qo'shadi.",
        'department': "Kategoriya menejeri + Sotib olish",
        'actions': [
            "Tannarx audit — xarajatlarning batafsil tahlili",
            "Alternativ yetkazib beruvchi topilmasa — assortimentdan chiqarish kandidati",
            "Bundle ichida sotish — effektiv marja ko'tariladi",
            "Shu joyga muqobil (AAB, BAB) tovar qo'yish tahlili",
        ],
    },
    'BCC': {
        'code': 'review',
        'short': "Under-performing. Consider discount or removal.",
        'label': "Zaif Ijrochi",
        'meaning': "Sotuv o'rtacha, marja va miqdor past. Hech bir jihatdan kuchli emas.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Assortimentdan chiqarish — kuchli kandidat",
            "Joriy zaxirani aksiya yoki clearance bilan sotib bo'shatish",
            "Yetkazib beruvchi bilan qaytarish imkoniyatini muzokara qilish",
            "Bu joyga potentsialli tovar qo'yish",
        ],
    },
    'CAA': {
        'code': 'rising_star',
        'short': "Rising star - high margin & volume. Grow revenue via promotion.",
        'label': "Foydali Kichik Tovar",
        'meaning': "Sotuv summasi past, lekin marja yuqori va miqdor yuqori. Arzon, tez-tez sotiladigan, "
                   "har bittasidan yaxshi foyda keladigan tovar (shokolad, qalam, kichik aksessuarlar).",
        'department': "Merchandising (joylashtirish) + Sotuv bo'limi",
        'actions': [
            "KASSA YAQINIDA, impulse buy zonasiga joylashtirish",
            "Cross-sell uchun eng yaxshi nomzod",
            "Sotuvchilar kassa oldida taklif qilishi (skript tuzish)",
            "Zaxira o'rtacha darajada, lekin tugab qolmasin",
            "Asosiy mahsulot bilan bundle — sovg'a yoki qo'shimcha sifatida",
            "Vizual merchandising — ko'p joyda takrorlash (secondary placement)",
        ],
    },
    'CAB': {
        'code': 'margin_winner',
        'short': "High margin winner. Increase marketing spend.",
        'label': "Kichik Foydali",
        'meaning': "Sotuv past, marja yuqori, miqdor o'rtacha. Foydali, lekin past sotiladi.",
        'department': "Marketing + Sotuv bo'limi",
        'actions': [
            "Add-on / qo'shimcha sifatida pozitsiyalash",
            "Sotuvchilar tavsiya qilishi — POS yaqinida eslatma",
            "Onlayn do'konda 'related products' blokida ko'rsatish",
            "Bir mahsulot + CAB kombinatsiyasi sifatida taklif",
        ],
    },
    'CAC': {
        'code': 'niche_premium',
        'short': "Niche premium item. Target specific segments.",
        'label': "Niche Foydali Kichik",
        'meaning': "Sotuv va miqdor past, marja yuqori. Maxsus, kam talab qilinadigan, lekin har sotuvdan yaxshi foyda.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Assortimentni to'ldirish uchun saqlash (variety signal)",
            "Minimal zaxira (1-2 dona)",
            "12 oy davomida sotuv bo'lmasa — chiqarish",
            "E-commerce'da long-tail strategiya doirasida saqlash mumkin",
            "Maxsus mijozlar uchun pre-order imkoniyati",
        ],
    },
    'CBA': {
        'code': 'bulk_seller',
        'short': "Bulk seller, low price. Maintain for traffic.",
        'label': "Mashhur Arzon",
        'meaning': "Sotuv past, marja o'rtacha, miqdor yuqori. Juda arzon, ko'p sotiladi, lekin daromad kichik.",
        'department': "Merchandising + Kategoriya menejeri",
        'actions': [
            "Trafik tortuvchi rolini bajaradi — saqlash",
            "Marjani biroz ko'tarish bo'yicha sinov (narx elastikligi past bo'lishi mumkin)",
            "Bundle tarkibida sotish",
            "Premium variant taklif qilish (CBA → BAA o'tkazish imkoniyati)",
            "Zaxira optimallashtirish — ko'p sotilgani uchun tez-tez to'ldirish",
        ],
    },
    'CBB': {
        'code': 'fair',
        'short': "Fair performance. Monitor.",
        'label': "Kundalik Kichik",
        'meaning': "Uchovining ham o'rtacha-past darajasida. Asosiy bo'lmagan, kichik foydali, kichik hajmli tovarlar.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Maintenance rejimi — ortiqcha e'tibor bermaslik",
            "Barqaror yetkazib beruvchi bilan oddiy davriy buyurtma",
            "Yiliga 1-2 marta chuqur tekshirish",
            "Avtomatik reorder point o'rnatish",
        ],
    },
    'CBC': {
        'code': 'weak',
        'short': "Weak performer. Reduce stock.",
        'label': "Past Sotiladigan Kichik",
        'meaning': "Sotuv va miqdor past, marja o'rtacha. Kam talab qilinadigan, lekin foydaliligi yomon emas.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Assortimentdan chiqarish bo'yicha o'ylanish",
            "Mavsumiy bo'lsa — faqat mavsumda saqlash",
            "E-commerce'da long-tail tovar sifatida saqlash mumkin",
            "Fizik do'konda joy kam ajratish",
        ],
    },
    'CCA': {
        'code': 'volume_no_value',
        'short': "High volume, low value & margin. Bundle or discount.",
        'label': "Trafik Tovar (Loss Leader)",
        'meaning': "Sotuv va marja past, miqdor yuqori. Mijozni do'konga olib keladigan, lekin o'zidan foyda kelmaydigan "
                   "tovarlar (non, sut, ba'zan sigaret, tuz, shakar).",
        'department': "Merchandising + Kategoriya menejeri",
        'actions': [
            "STRATEGIK tovar — saqlash shart (mijoz oqimi uchun)",
            "Ortiqcha joy va e'tibor bermaslik",
            "YONIGA yuqori marjali tovarlarni joylashtirish — mijoz o'tayotganda ko'radi",
            "Do'kon ichida chuqurroq joylashtirish — mijoz butun do'kondan o'tib boradi",
            "Promo va aktsiya bilan trafik oshirish, lekin marjani saqlash",
            "Hech qachon tugatib bo'lmaslik — yo'qligi mijoz oqimini kamaytiradi",
        ],
    },
    'CCB': {
        'code': 'tail',
        'short': "Long tail product. Minimal stock.",
        'label': "Zaif Kichik",
        'meaning': "Sotuv va marja past, miqdor o'rtacha. Past foydalilik, kam daromad — deyarli hech qanday ahamiyati yo'q.",
        'department': "Kategoriya menejeri",
        'actions': [
            "Assortimentdan chiqarish",
            "Zaxirani aksiya / clearance bilan sotib tugatish",
            "Yangi, potentsialli tovarlarga joy bo'shatish",
            "Yetkazib beruvchi bilan qaytarish bo'yicha muzokara",
        ],
    },
    'CCC': {
        'code': 'discontinue',
        'short': "Dead stock candidate. Consider discontinuation or clearance.",
        'label': "O'lik Yuk (Dead Stock)",
        'meaning': "Uchala o'lchov ham past. Daromad yo'q, foyda yo'q, deyarli sotilmaydi. "
                   "Kapital va ombor maydonini egallaydigan yo'qotish manbasi.",
        'department': "Direktor (yakuniy qaror) + Kategoriya menejeri (ijro)",
        'actions': [
            "DARHOL harakat — assortimentdan o'chirish",
            "Joriy zaxirani tugatish usullari: chuqur chegirma (50-70% off), yetkazib beruvchiga qaytarish, xayriya, bundle ichida sovg'a",
            "Ombor maydoni va kapital bo'shatiladi — yangi A toifa tovarlarga yo'naltirish",
            "Yangi tovar tanlashda shu xatolarni qaytarmaslik — sabablarini hujjatlash",
            "Agar mavsumiy bo'lsa — mavsum tugashi bilan darhol tugatish",
            "Balansdan chiqarish (yozish) — soliq va buxgalteriya bo'yicha",
        ],
    },
}


_FALLBACK = {
    'code': 'review',
    'short': 'Review manually.',
    'label': '',
    'meaning': '',
    'department': '',
    'actions': [],
}


def get_matrix_info(code):
    """Return guidance dict for the given 3-letter matrix code.

    Never raises — unknown codes fall back to a neutral "review" entry.
    """
    return MATRIX_DATA.get(code, _FALLBACK)
