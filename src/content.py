# -*- coding: utf-8 -*-
"""Vsa besedila in podatki za beezee.si (SL / EN / HR).
Uredi tukaj, nato zaženi build.py."""

SITE = "https://beezee.si"

LANGS = ["sl", "en", "hr"]

# Pot do domače strani in pravnih strani po jezikih (relativno na koren)
PATHS = {
    "sl": {"home": "/",    "privacy": "/zasebnost/",   "cookies": "/piskotki/",   "imprint": "/impresum/", "terms": "/pogoji/", "thanks": "/hvala/", "welcome": "/panj/dobrodosli/"},
    "en": {"home": "/en/", "privacy": "/en/privacy/",  "cookies": "/en/cookies/", "imprint": "/en/imprint/", "terms": "/en/terms/", "thanks": "/en/thanks/", "welcome": "/en/hive/welcome/"},
    "hr": {"home": "/hr/", "privacy": "/hr/privatnost/", "cookies": "/hr/kolacici/", "imprint": "/hr/impresum/", "terms": "/hr/uvjeti/", "thanks": "/hr/hvala/", "welcome": "/hr/kosnica/dobrodosli/"},
}

T = {
    "sl": {
        "htmlLang": "sl", "ogLocale": "sl_SI",
        "metaTitle": "BEEZEE – spletne strani, trgovine, vtičniki in aplikacije | Katja Kolšek",
        "metaDesc": "Za vse, ki ste vedno beezee. Izdelujem in prenavljam spletne strani in WooCommerce trgovine, pišem WordPress vtičnike ter razvijam iOS in Android aplikacije.",
        "navWork": "Delo", "navServices": "Storitve", "navAbout": "O meni", "navHive": "Panj", "navContact": "Kontakt",
        "ctaWrite": "Pišimo si", "ctaWork": "Poglej moje delo",
        "stickerHi": "živjo, jaz sem Katja", "stickerCta": "← začni tukaj", "stickerMe": "moj brskalnik, vsak dan", "stickerHive": "pssst, tukaj je med",
        "heroTitle": "Za vse, ki ste vedno beezee.",
        "heroSub": "Spletne strani, trgovine, vtičniki in aplikacije – zgrajeni s skrbnostjo čebele, da ti ostane več časa za tisto, kar imaš rad/-a.",
        "servicesH": "Kaj delam", "servicesSub": "Štiri stvari, ki jih delam dobro in rada.",
        "s1": "Spletne strani in prenove", "s1d": "Nova stran ali prenova obstoječe. Hitra, pregledna, tvoja.",
        "s2": "Spletne trgovine (WooCommerce)", "s2d": "Trgovina, ki prodaja tudi takrat, ko ti spiš.",
        "s3": "WordPress vtičniki", "s3d": "Funkcija, ki je ne najdeš v nobenem vtičniku? Jo napišem.",
        "s4": "iOS in Android aplikacije", "s4d": "Od ideje do App Stora in Google Playa.",
        "workH": "Izbrano delo", "workSub": "Nekaj projektov iz panja.",
        "fAll": "Vse", "fSites": "Strani", "fShops": "Trgovine", "fPlugins": "Vtičniki", "fApps": "Aplikacije",
        "catSite": "Spletna stran", "catShop": "Spletna trgovina", "catPlugin": "WordPress vtičnik", "catApp": "Aplikacija",
        "empty": "Tukaj kmalu brenči nov projekt.",
        "aboutH": "O meni",
        "about1": "Živjo, jaz sem Katja. Moj brskalnik ima vedno odprtih vsaj 50 zavihkov. Moja glava tudi. Ideja za aplikacijo pride med kuhanjem kosila, rešitev za vtičnik ob polnoči, nov dizajn trgovine nekje vmes. Uradno nediagnosticiran ADHD, neuradno moja supermoč. Pač čebelica.",
        "about2": "BEEZEE je za vse nas, ki smo vedno beezee. Ti imaš svoj posel, družino in sto idej. Jaz tudi – le da je moj posel ravno to: spletne strani, trgovine, vtičniki in aplikacije. Skupaj zgradiva nekaj, kar dela namesto tebe.",
        "signature": "Katja", "tabsLabel": "50+ zavihkov",
        "processH": "Kako delam", "processSub": "Štirje koraki, brez presenečenj.",
        "p1": "Pogovor", "p1d": "Povem ti, kaj je smiselno, in poslušam, kaj potrebuješ.",
        "p2": "Načrt", "p2d": "Jasen obseg, cena in rok. Na papirju, preden se začne.",
        "p3": "Gradnja", "p3d": "Sproti vidiš napredek in lahko poveš svoje.",
        "p4": "Lansiranje in podpora", "p4d": "Objava, predaja in nekdo, ki ti dvigne telefon tudi pozneje.",
        "hiveH": "Dobrodošli v panju.",
        "hiveText": "Panj je moja skupnost: stranke, uporabniki aplikacij in vsi, ki jih zanima, kaj nastaja v delavnici. Ob prijavi dobiš brezplačen kontrolni seznam pred prenovo spletne strani in obvestilo, ko izide nova aplikacija.",
        "hiveDoc": "Kontrolni seznam pred prenovo spletne strani", "hiveDocSub": "PDF · brezplačno ob prijavi",
        "hiveGift1": "Kontrolni seznam pred prenovo", "hiveGift2": "Obvestila o novih aplikacijah",
        "emailPh": "tvoj@naslov.si", "join": "Pridruži se panju",
        "hiveNote": "Brez rednih novic. Oglasim se samo, ko imam nekaj, kar ti bo koristilo.",
        "hiveThanks": "Hvala! Preveri pošto in potrdi prijavo.",
        "hiveError": "Ups, nekaj je šlo narobe. Poskusi še enkrat ali mi piši na katja@beezee.si.",
        "contactH": "Brenčimo?", "contactSub": "Povej, kaj te muči, in odpišem hitro – običajno še isti dan.",
        "lName": "Ime", "lEmail": "E-pošta", "lNeed": "Kaj potrebuješ?", "lMsg": "Sporočilo", "msgPh": "Nekaj stavkov je dovolj.", "send": "Pošlji sporočilo",
        "sending": "Pošiljam …",
        "sent": "Hvala, sporočilo je v panju. Odpišem kmalu.",
        "sentError": "Sporočila ni bilo mogoče poslati. Piši mi na katja@beezee.si.",
        "consent": "Strinjam se z obdelavo podatkov za namen odgovora.",
        "orWrite": "Ali piši na", "phoneLabel": "Telefon", "phone": "041 449 054", "linkedin": "LinkedIn", "printLabel": "Natisni nalepko",
        "footLegal": "BEEZEE.SI Katja Kolšek s.p.", "privacy": "Zasebnost", "cookies": "Piškotki", "imprint": "Impresum", "terms": "Pogoji", "account": "Moj račun (licence)",
        "langLabel": "Jezik", "menu": "Meni", "close": "Zapri", "mainNav": "Glavni meni", "footNav": "Noga", "filterLabel": "Filter",
        "sticker1": "ta je moja", "sticker2": "sladko delo", "sticker3": "tukaj začneva",
        "backHome": "← Nazaj na domačo stran",
        "thanksTitle": "Hvala!", "thanksText": "Tvoje sporočilo je v panju. Odpišem hitro – običajno še isti dan.",
        "thanksHiveTitle": "Še en korak.", "thanksHiveText": "Če si se prijavil/-a v panj: preveri pošto in klikni potrditveno povezavo.",
        "welcomeTitle": "Bzzz, potrjeno!", "welcomeSticker": "dobrodošli v panju", "download": "Prenesi kontrolni seznam (PDF)", "checklist": "/assets/pdf/beezee-kontrolni-seznam-sl.pdf", "welcomeText": "Hvala, da si se pridružil/-a. Obljubljeni kontrolni seznam te čaka spodaj. Brez rednih novic – oglasim se samo, ko imam nekaj, kar ti bo koristilo: nova aplikacija, nov projekt, uporaben nasvet. Odjava je mogoča kadar koli s sporočilom na katja@beezee.si.",
    },
    "en": {
        "htmlLang": "en", "ogLocale": "en_GB",
        "metaTitle": "BEEZEE – websites, online shops, plugins and apps | Katja Kolšek",
        "metaDesc": "For everyone who's always beezee. I build and redesign websites and WooCommerce shops, write WordPress plugins and develop iOS and Android apps.",
        "navWork": "Work", "navServices": "Services", "navAbout": "About", "navHive": "The hive", "navContact": "Contact",
        "ctaWrite": "Let's talk", "ctaWork": "See my work",
        "stickerHi": "hi, I'm Katja", "stickerCta": "← start here", "stickerMe": "my browser, every day", "stickerHive": "psst, the honey is here",
        "heroTitle": "For everyone who's always beezee.",
        "heroSub": "Websites, shops, plugins and apps – built with the care of a bee, so you have more time for what you love.",
        "servicesH": "What I do", "servicesSub": "Four things I do well and gladly.",
        "s1": "Websites and redesigns", "s1d": "A new site or a refresh of the old one. Fast, clear, yours.",
        "s2": "Online shops (WooCommerce)", "s2d": "A shop that keeps selling while you sleep.",
        "s3": "WordPress plugins", "s3d": "Can't find the feature in any plugin? I'll write it.",
        "s4": "iOS and Android apps", "s4d": "From idea to the App Store and Google Play.",
        "workH": "Selected work", "workSub": "A few projects from the hive.",
        "fAll": "All", "fSites": "Sites", "fShops": "Shops", "fPlugins": "Plugins", "fApps": "Apps",
        "catSite": "Website", "catShop": "Online shop", "catPlugin": "WordPress plugin", "catApp": "App",
        "empty": "A new project will buzz here soon.",
        "aboutH": "About me",
        "about1": "Hi, I'm Katja. My browser always has at least 50 tabs open. So does my head. The idea for an app comes while cooking lunch, the fix for a plugin at midnight, a new shop design somewhere in between. Officially undiagnosed ADHD, unofficially my superpower. A bee, basically.",
        "about2": "BEEZEE is for all of us who are always beezee. You have your own business, a family and a hundred ideas. So do I – it's just that my business is exactly this: websites, shops, plugins and apps. Together we build something that works for you.",
        "signature": "Katja", "tabsLabel": "50+ tabs",
        "processH": "How I work", "processSub": "Four steps, no surprises.",
        "p1": "Conversation", "p1d": "I tell you what makes sense and listen to what you need.",
        "p2": "Plan", "p2d": "Clear scope, price and deadline. On paper, before we start.",
        "p3": "Build", "p3d": "You see progress as it happens and can have your say.",
        "p4": "Launch and support", "p4d": "Go-live, handover and someone who picks up the phone later too.",
        "hiveH": "Welcome to the hive.",
        "hiveText": "The hive is my community: clients, app users and everyone curious about what's being made in the workshop. When you join you get a free website redesign checklist and a note whenever a new app comes out.",
        "hiveDoc": "Website redesign checklist", "hiveDocSub": "PDF · free when you join",
        "hiveGift1": "Redesign checklist", "hiveGift2": "New app announcements",
        "emailPh": "you@address.com", "join": "Join the hive",
        "hiveNote": "No regular newsletter. I only get in touch when I have something useful for you.",
        "hiveThanks": "Thanks! Check your inbox and confirm.",
        "hiveError": "Oops, something went wrong. Try again or write to katja@beezee.si.",
        "contactH": "Shall we buzz?", "contactSub": "Tell me what's bugging you and I'll get back to you quickly – usually the same day.",
        "lName": "Name", "lEmail": "Email", "lNeed": "What do you need?", "lMsg": "Message", "msgPh": "A few sentences is enough.", "send": "Send message",
        "sending": "Sending …",
        "sent": "Thanks, your message is in the hive. I'll reply soon.",
        "sentError": "The message could not be sent. Please write to katja@beezee.si.",
        "consent": "I agree to my data being processed to answer this request.",
        "orWrite": "Or write to", "phoneLabel": "Phone", "phone": "+386 41 449 054", "linkedin": "LinkedIn", "printLabel": "Print label",
        "footLegal": "BEEZEE.SI Katja Kolšek s.p.", "privacy": "Privacy", "cookies": "Cookies", "imprint": "Imprint", "terms": "Terms", "account": "My account (licences)",
        "langLabel": "Language", "menu": "Menu", "close": "Close", "mainNav": "Main menu", "footNav": "Footer", "filterLabel": "Filter",
        "sticker1": "this one is mine", "sticker2": "sweet work", "sticker3": "we start here",
        "backHome": "← Back to the home page",
        "thanksTitle": "Thank you!", "thanksText": "Your message is in the hive. I'll get back to you quickly – usually the same day.",
        "thanksHiveTitle": "One more step.", "thanksHiveText": "If you joined the hive: check your inbox and click the confirmation link.",
        "welcomeTitle": "Bzzz, confirmed!", "welcomeSticker": "welcome to the hive", "download": "Download the checklist (PDF)", "checklist": "/assets/pdf/beezee-kontrolni-seznam-en.pdf", "welcomeText": "Thanks for joining. The promised checklist is waiting for you below. No regular newsletter – I only get in touch when I have something useful for you: a new app, a new project, a handy tip. You can unsubscribe any time by writing to katja@beezee.si.",
    },
    "hr": {
        "htmlLang": "hr", "ogLocale": "hr_HR",
        "metaTitle": "BEEZEE – web stranice, trgovine, dodaci i aplikacije | Katja Kolšek",
        "metaDesc": "Za sve koji su uvijek beezee. Izrađujem i redizajniram web stranice i WooCommerce trgovine, pišem WordPress dodatke te razvijam iOS i Android aplikacije.",
        "navWork": "Radovi", "navServices": "Usluge", "navAbout": "O meni", "navHive": "Košnica", "navContact": "Kontakt",
        "ctaWrite": "Javi mi se", "ctaWork": "Pogledaj moje radove",
        "stickerHi": "bok, ja sam Katja", "stickerCta": "← počni ovdje", "stickerMe": "moj preglednik, svaki dan", "stickerHive": "pssst, ovdje je med",
        "heroTitle": "Za sve koji su uvijek beezee.",
        "heroSub": "Web stranice, trgovine, dodaci i aplikacije – izrađeni s pažnjom pčele, da ti ostane više vremena za ono što voliš.",
        "servicesH": "Što radim", "servicesSub": "Četiri stvari koje radim dobro i rado.",
        "s1": "Web stranice i redizajn", "s1d": "Nova stranica ili redizajn postojeće. Brza, pregledna, tvoja.",
        "s2": "Web trgovine (WooCommerce)", "s2d": "Trgovina koja prodaje i dok spavaš.",
        "s3": "WordPress dodaci", "s3d": "Funkcija koje nema ni u jednom dodatku? Napišem je.",
        "s4": "iOS i Android aplikacije", "s4d": "Od ideje do App Storea i Google Playa.",
        "workH": "Odabrani radovi", "workSub": "Nekoliko projekata iz košnice.",
        "fAll": "Sve", "fSites": "Stranice", "fShops": "Trgovine", "fPlugins": "Dodaci", "fApps": "Aplikacije",
        "catSite": "Web stranica", "catShop": "Web trgovina", "catPlugin": "WordPress dodatak", "catApp": "Aplikacija",
        "empty": "Ovdje će uskoro zujati novi projekt.",
        "aboutH": "O meni",
        "about1": "Bok, ja sam Katja. Moj preglednik uvijek ima otvorenih barem 50 kartica. Moja glava također. Ideja za aplikaciju dođe dok kuham ručak, rješenje za dodatak u ponoć, novi dizajn trgovine negdje između. Službeno nedijagnosticiran ADHD, neslužbeno moja supermoć. Pčelica, eto.",
        "about2": "BEEZEE je za sve nas koji smo uvijek beezee. Ti imaš svoj posao, obitelj i sto ideja. Ja također – samo što je moj posao upravo ovo: web stranice, trgovine, dodaci i aplikacije. Zajedno gradimo nešto što radi umjesto tebe.",
        "signature": "Katja", "tabsLabel": "50+ kartica",
        "processH": "Kako radim", "processSub": "Četiri koraka, bez iznenađenja.",
        "p1": "Razgovor", "p1d": "Kažem ti što ima smisla i slušam što trebaš.",
        "p2": "Plan", "p2d": "Jasan opseg, cijena i rok. Na papiru, prije početka.",
        "p3": "Izrada", "p3d": "Napredak vidiš u hodu i možeš reći svoje.",
        "p4": "Lansiranje i podrška", "p4d": "Objava, primopredaja i netko tko se javi na telefon i kasnije.",
        "hiveH": "Dobrodošli u košnicu.",
        "hiveText": "Košnica je moja zajednica: klijenti, korisnici aplikacija i svi koje zanima što nastaje u radionici. Prijavom dobivaš besplatan kontrolni popis prije redizajna web stranice i obavijest kad izađe nova aplikacija.",
        "hiveDoc": "Kontrolni popis prije redizajna web stranice", "hiveDocSub": "PDF · besplatno uz prijavu",
        "hiveGift1": "Kontrolni popis prije redizajna", "hiveGift2": "Obavijesti o novim aplikacijama",
        "emailPh": "tvoj@adresa.hr", "join": "Pridruži se košnici",
        "hiveNote": "Bez redovitih novosti. Javim se samo kad imam nešto što će ti koristiti.",
        "hiveThanks": "Hvala! Provjeri poštu i potvrdi prijavu.",
        "hiveError": "Ups, nešto je pošlo po zlu. Pokušaj ponovno ili mi piši na katja@beezee.si.",
        "contactH": "Zujimo?", "contactSub": "Reci što te muči i odgovorim brzo – obično isti dan.",
        "lName": "Ime", "lEmail": "E-pošta", "lNeed": "Što trebaš?", "lMsg": "Poruka", "msgPh": "Nekoliko rečenica je dovoljno.", "send": "Pošalji poruku",
        "sending": "Šaljem …",
        "sent": "Hvala, poruka je u košnici. Odgovorim uskoro.",
        "sentError": "Poruku nije bilo moguće poslati. Piši mi na katja@beezee.si.",
        "consent": "Slažem se s obradom podataka u svrhu odgovora.",
        "orWrite": "Ili piši na", "phoneLabel": "Telefon", "phone": "+386 41 449 054", "linkedin": "LinkedIn", "printLabel": "Ispiši naljepnicu",
        "footLegal": "BEEZEE.SI Katja Kolšek s.p.", "privacy": "Privatnost", "cookies": "Kolačići", "imprint": "Impresum", "terms": "Uvjeti", "account": "Moj račun (licence)",
        "langLabel": "Jezik", "menu": "Izbornik", "close": "Zatvori", "mainNav": "Glavni izbornik", "footNav": "Podnožje", "filterLabel": "Filter",
        "sticker1": "ova je moja", "sticker2": "slatki posao", "sticker3": "ovdje počinjemo",
        "backHome": "← Natrag na početnu",
        "thanksTitle": "Hvala!", "thanksText": "Tvoja poruka je u košnici. Odgovorim brzo – obično isti dan.",
        "thanksHiveTitle": "Još jedan korak.", "thanksHiveText": "Ako si se prijavio/-la u košnicu: provjeri poštu i klikni poveznicu za potvrdu.",
        "welcomeTitle": "Bzzz, potvrđeno!", "welcomeSticker": "dobrodošli u košnicu", "download": "Preuzmi kontrolni popis (PDF)", "checklist": "/assets/pdf/beezee-kontrolni-seznam-hr.pdf", "welcomeText": "Hvala što si se pridružio/-la. Obećani kontrolni popis čeka te ispod. Bez redovitih novosti – javim se samo kad imam nešto što će ti koristiti: nova aplikacija, novi projekt, koristan savjet. Odjava je moguća bilo kada porukom na katja@beezee.si.",
    },
}

# Projekti v portfoliu (vrstni red = vrstni red na strani)
PROJECTS = [
    {"id": "lonc", "name": "Lonc", "url": "lonc.app", "href": "https://lonc.app/", "play": "https://play.google.com/store/apps/details?id=app.lonc", "img": "lonc", "cat": "app", "catKey": "catApp", "type": "app",
     "d": {"sl": "Aplikacija z recepti. »Vrzi v lonc.« Za iOS in Android.",
           "en": "Recipe app. »Vrzi v lonc.« For iOS and Android.",
           "hr": "Aplikacija s receptima. »Vrzi v lonc.« Za iOS i Android."}},
    {"id": "pausie", "name": "Pausie", "url": "pausie.app", "href": "https://pausie.app/", "play": "https://play.google.com/store/apps/details?id=app.pausie", "img": "pausie", "cat": "app", "catKey": "catApp", "type": "app",
     "d": {"sl": "Dnevnik za perimenopavzo in menopavzo. Za iOS in Android.",
           "en": "A journal for perimenopause and menopause. For iOS and Android.",
           "hr": "Dnevnik za perimenopauzu i menopauzu. Za iOS i Android."}},
    {"id": "astor", "name": "astor.si", "url": "astor.si", "href": "https://astor.si/", "img": "astor", "cat": "shop", "catKey": "catShop", "type": "web",
     "d": {"sl": "Prenova spletne trgovine za hišne ljubljenčke.",
           "en": "Redesign of an online shop for pet supplies.",
           "hr": "Redizajn web trgovine za kućne ljubimce."}},
    {"id": "dingo", "name": "dingogear.si", "url": "dingogear.si", "href": "https://dingogear.si/", "img": "dingogear", "cat": "shop", "catKey": "catShop", "type": "web",
     "d": {"sl": "Spletna trgovina za šport in trening psov.",
           "en": "Online shop for dog sport and training.",
           "hr": "Web trgovina za sport i trening pasa."}},
    {"id": "tropidog", "name": "tropidog.si", "url": "tropidog.si", "href": "https://tropidog.si/", "img": "tropidog", "cat": "shop", "catKey": "catShop", "type": "web",
     "d": {"sl": "Spletna trgovina s hrano, priboljški in prehranskimi dodatki za pse.",
           "en": "Online shop for dog food, treats and supplements.",
           "hr": "Web trgovina s hranom, poslasticama i dodacima prehrani za pse."}},
    {"id": "loncsi", "name": "lonc.si", "url": "lonc.si", "href": "https://lonc.si/", "img": "lonc", "cat": "site", "catKey": "catSite", "type": "web",
     "d": {"sl": "Predstavitvena stran aplikacije Lonc. Čist HTML, brez WordPressa, SL/EN/HR.",
           "en": "Landing site for the Lonc app. Plain HTML, no WordPress, SL/EN/HR.",
           "hr": "Predstavitvena stranica aplikacije Lonc. Čisti HTML, bez WordPressa, SL/EN/HR."}},
    {"id": "pausiesi", "name": "pausie.si", "url": "pausie.si", "href": "https://pausie.si/", "img": "pausie", "cat": "site", "catKey": "catSite", "type": "web",
     "d": {"sl": "Predstavitvena stran aplikacije Pausie: hitra, lahka, brez WordPressa.",
           "en": "Landing site for the Pausie app: fast, light, no WordPress.",
           "hr": "Predstavitvena stranica aplikacije Pausie: brza, lagana, bez WordPressa."}},
    {"id": "shipping", "name": "BeeZee Pošiljke za DPD", "url": {"sl": "WooCommerce › Naročilo #4821", "en": "WooCommerce › Order #4821", "hr": "WooCommerce › Narudžba #4821"},
     "href": {"sl": "/posiljke/", "en": "/posiljke/", "hr": "/hr/posiljke/"}, "img": None, "cat": "plugin", "catKey": "catPlugin", "type": "plugin", "ph": "DPD",
     "d": {"sl": "DPD nalepke z enim klikom iz WooCommerce naročila, Pickup točke in paketomati, sledenje in neprevzeti paketi. 10 dni brezplačno.",
           "en": "One-click DPD labels from the WooCommerce order, Pickup points and lockers, tracking and unclaimed parcels. 10 days free.",
           "hr": "DPD naljepnice jednim klikom iz WooCommerce narudžbe, Pickup mjesta i paketomati, praćenje i nepreuzeti paketi. 10 dana besplatno."}},
    {"id": "shipping-gls", "name": "BeeZee Pošiljke za GLS", "url": {"sl": "WooCommerce › Naročilo #4822", "en": "WooCommerce › Order #4822", "hr": "WooCommerce › Narudžba #4822"},
     "href": {"sl": "/posiljke/gls/", "en": "/posiljke/gls/", "hr": "/hr/posiljke/gls/"}, "img": None, "cat": "plugin", "catKey": "catPlugin", "type": "plugin", "ph": "GLS",
     "d": {"sl": "GLS nalepke iz WooCommerce naročila prek MyGLS, paketomati in ParcelShopi na blagajni, stanja paketov in neprevzeti paketi. 10 dni brezplačno.",
           "en": "GLS labels from the WooCommerce order via MyGLS, lockers and ParcelShops at checkout, parcel status and unclaimed parcels. 10 days free.",
           "hr": "GLS naljepnice iz WooCommerce narudžbe putem MyGLS-a, paketomati i ParcelShopovi na blagajni, statusi paketa i nepreuzeti paketi. 10 dana besplatno."}},
]

FILTERS = [("all", "fAll"), ("site", "fSites"), ("shop", "fShops"), ("plugin", "fPlugins"), ("app", "fApps")]

# Pravne strani – besedila (HTML odstavki). Oglate oklepaje [ ] je treba zamenjati s pravimi podatki.
LEGAL = {
    "sl": {
        "imprint": {"title": "Impresum", "html": """
<p><strong>BEEZEE.SI, digitalni marketing in poslovno svetovanje, Katja Kolšek s.p.</strong><br>Ob Savinji 167, 3313 Polzela<br>Slovenija</p>
<p>Matična številka: 8129495000<br>Identifikacijska številka za DDV: SI14765977<br>Nisem zavezanka za DDV (identificirana za namene DDV po 76. a členu ZDDV-1).</p>
<p>E-pošta: <a href="mailto:katja@beezee.si">katja@beezee.si</a><br>Telefon: <a href="tel:+38641449054">041 449 054</a></p>
<p>Odgovorna oseba za vsebino: Katja Kolšek.</p>
<p>Logotip in besedila na tej strani so last BEEZEE.SI Katja Kolšek s.p. Posnetki zaslona projektov so last njihovih lastnikov in so prikazani kot referenca.</p>"""},
        "privacy": {"title": "Politika zasebnosti", "html": """
<p>Upravljavec osebnih podatkov je BEEZEE.SI Katja Kolšek s.p., Ob Savinji 167, 3313 Polzela, <a href="mailto:katja@beezee.si">katja@beezee.si</a> (v nadaljevanju »jaz«).</p>
<h2>Katere podatke obdelujem in zakaj</h2>
<p><strong>Kontaktni obrazec.</strong> Ko mi pišeš prek obrazca, obdelujem tvoje ime, e-poštni naslov in vsebino sporočila, da ti lahko odgovorim. Pravna podlaga je tvoja privolitev (člen 6(1)(a) GDPR) in izvajanje predpogodbenih ukrepov (člen 6(1)(b) GDPR). Sporočila hranim največ 2 leti po zadnjem stiku, razen če iz njih nastane sodelovanje.</p>
<p><strong>Panj (e-novice).</strong> Ob prijavi obdelujem tvoj e-poštni naslov, da ti pošljem kontrolni seznam in občasna obvestila o novih aplikacijah in projektih. Pravna podlaga je privolitev, ki jo potrdiš s klikom v potrditvenem e-sporočilu (dvojna potrditev). Odjaviš se lahko kadar koli s povezavo na dnu vsakega sporočila ali s sporočilom na katja@beezee.si. Seznam članov hranim na svojem strežniku (Neoserv, Slovenija); ne uporabljam zunanjih orodij za e-novice.</p>
<p><strong>Nakup licence za BeeZee Pošiljke.</strong> Licence se kupujejo v trgovini na trgovina.beezee.si. Kako tam obdelujem podatke ob nakupu in pri preverjanju licence, piše v <a href="https://trgovina.beezee.si/politika-zasebnosti/">politiki zasebnosti trgovine</a>.</p>
<p><strong>Strežniški dnevniki.</strong> Gostovanje strani zagotavlja Neoserv (Slovenija). Strežnik iz tehničnih in varnostnih razlogov kratek čas beleži IP naslov, čas dostopa in zahtevano stran. Pravna podlaga je moj zakoniti interes (člen 6(1)(f) GDPR).</p>
<p><strong>Statistika obiska (Matomo).</strong> Za merjenje obiska uporabljam Matomo, ki teče na mojem strežniku (Neoserv, Slovenija), zato podatki ne gredo k Googlu ali drugim ponudnikom. Matomo je nastavljen <strong>brez piškotkov</strong>, tvoj IP naslov se skrajša (anonimizira), upošteva se nastavitev »Ne sledi« (Do Not Track). Beležim, katere strani si ogledaš, od kod prideš (npr. iskalnik), vrsto naprave in brskalnika ter klike na gumbe za preizkus in nakup. Podatki služijo samo za izboljšanje strani in jih ne povezujem s tvojo identiteto. Pravna podlaga je moj zakoniti interes (člen 6(1)(f) GDPR). Podrobni zapisi se hranijo največ 13 mesecev.</p>
<h2>Komu posredujem podatke</h2>
<p>Podatkov ne prodajam in jih ne posredujem tretjim osebam, razen ponudniku gostovanja in računovodskemu servisu, ki delujeta po mojih navodilih in v skladu z GDPR.</p>
<h2>Tvoje pravice</h2>
<p>Kadar koli lahko zahtevaš dostop do svojih podatkov, popravek, izbris, omejitev obdelave ali prenos podatkov ter prekličeš privolitev. Piši na <a href="mailto:katja@beezee.si">katja@beezee.si</a>. Pritožbo lahko vložiš pri Informacijskem pooblaščencu Republike Slovenije (www.ip-rs.si).</p>
<p>Zadnja posodobitev: 15. 12. 2026.</p>"""},
        "cookies": {"title": "Piškotki", "html": """
<p>Ta stran <strong>ne uporablja piškotkov za sledenje ali oglaševanje</strong>. Zato ne prikazujem obvestila o piškotkih.</p>
<p>Za statistiko obiska uporabljam Matomo na lastnem strežniku, nastavljen <strong>brez piškotkov</strong> in z anonimiziranim IP naslovom. Več v <a href="/zasebnost/">politiki zasebnosti</a>.</p>
<p>Edini podatki, ki se lahko shranijo v tvojem brskalniku, so tehnično nujni za delovanje strani (na primer zaščita obrazca pred zlorabo). Teh ni mogoče izklopiti, ker brez njih stran ne deluje pravilno, in se ne uporabljajo za sledenje.</p>
<p>Če bom v prihodnje dodala storitve, ki uporabljajo piškotke, bom to stran posodobila in po potrebi prosila za privolitev.</p>
<p>Zadnja posodobitev: 15. 12. 2026.</p>"""},
    },
    "en": {
        "imprint": {"title": "Imprint", "html": """
<p><strong>BEEZEE.SI, digitalni marketing in poslovno svetovanje, Katja Kolšek s.p.</strong> (sole proprietor)<br>Ob Savinji 167, 3313 Polzela<br>Slovenia</p>
<p>Registration number: 8129495000<br>VAT ID: SI14765977<br>Not registered as a VAT payer (identified for VAT purposes under Article 76a of the Slovenian VAT Act).</p>
<p>Email: <a href="mailto:katja@beezee.si">katja@beezee.si</a><br>Phone: <a href="tel:+38641449054">+386 41 449 054</a></p>
<p>Responsible for content: Katja Kolšek.</p>
<p>The logo and texts on this site belong to BEEZEE.SI Katja Kolšek s.p. Project screenshots belong to their respective owners and are shown as references.</p>"""},
        "privacy": {"title": "Privacy policy", "html": """
<p>The data controller is BEEZEE.SI Katja Kolšek s.p., Ob Savinji 167, 3313 Polzela, Slovenia, <a href="mailto:katja@beezee.si">katja@beezee.si</a> ("I").</p>
<h2>What I process and why</h2>
<p><strong>Contact form.</strong> When you write to me through the form, I process your name, email address and message so I can reply. The legal basis is your consent (Art. 6(1)(a) GDPR) and pre-contractual steps (Art. 6(1)(b) GDPR). I keep messages for up to 2 years after our last contact unless they lead to a project.</p>
<p><strong>The hive (newsletter).</strong> When you join, I process your email address to send you the checklist and occasional news about new apps and projects. The legal basis is consent, which you confirm by clicking the link in the confirmation email (double opt-in). You can unsubscribe at any time via the link in every email or by writing to katja@beezee.si. The member list is stored on my own server (Neoserv, Slovenia); I do not use third-party newsletter tools.</p>
<p><strong>Buying a BeeZee Pošiljke licence.</strong> Licences are sold in the shop at trgovina.beezee.si. How I process data there during purchase and licence checks is described in the <a href="https://trgovina.beezee.si/politika-zasebnosti/">shop's privacy policy</a> (in Slovenian).</p>
<p><strong>Server logs.</strong> The site is hosted by Neoserv (Slovenia). For technical and security reasons the server briefly logs the IP address, time of access and requested page. The legal basis is my legitimate interest (Art. 6(1)(f) GDPR).</p>
<p><strong>Visitor statistics (Matomo).</strong> I measure visits with Matomo running on my own server (Neoserv, Slovenia), so no data goes to Google or other providers. Matomo is set up <strong>without cookies</strong>, your IP address is shortened (anonymised) and the Do Not Track setting is respected. I record which pages you view, where you came from (e.g. a search engine), your device and browser type, and clicks on the trial and purchase buttons. The data is used only to improve the site and is not linked to your identity. The legal basis is my legitimate interest (Art. 6(1)(f) GDPR). Detailed records are kept for up to 13 months.</p>
<h2>Who receives your data</h2>
<p>I do not sell data or share it with third parties other than my hosting provider and accountant, who act on my instructions and in line with the GDPR.</p>
<h2>Your rights</h2>
<p>You can request access to your data, rectification, erasure, restriction of processing or data portability, and withdraw consent at any time. Write to <a href="mailto:katja@beezee.si">katja@beezee.si</a>. You can also lodge a complaint with the Slovenian Information Commissioner (www.ip-rs.si).</p>
<p>Last updated: 15 December 2026.</p>"""},
        "cookies": {"title": "Cookies", "html": """
<p>This site <strong>does not use tracking or advertising cookies</strong>, which is why there is no cookie banner.</p>
<p>For visitor statistics I use Matomo on my own server, set up <strong>without cookies</strong> and with anonymised IP addresses. More in the <a href="/en/privacy/">privacy policy</a>.</p>
<p>The only data that may be stored in your browser is strictly necessary for the site to work (for example, protecting the forms against abuse). It cannot be switched off because the site would not work properly without it, and it is not used for tracking.</p>
<p>If I add cookie-based services in the future, I will update this page and ask for consent where required.</p>
<p>Last updated: 15 December 2026.</p>"""},
    },
    "hr": {
        "imprint": {"title": "Impresum", "html": """
<p><strong>BEEZEE.SI, digitalni marketing in poslovno svetovanje, Katja Kolšek s.p.</strong> (obrt)<br>Ob Savinji 167, 3313 Polzela<br>Slovenija</p>
<p>Matični broj: 8129495000<br>PDV ID: SI14765977<br>Nisam obveznica PDV-a (identificirana za potrebe PDV-a prema čl. 76.a slovenskog Zakona o PDV-u).</p>
<p>E-pošta: <a href="mailto:katja@beezee.si">katja@beezee.si</a><br>Telefon: <a href="tel:+38641449054">+386 41 449 054</a></p>
<p>Odgovorna osoba za sadržaj: Katja Kolšek.</p>
<p>Logotip i tekstovi na ovoj stranici vlasništvo su BEEZEE.SI Katja Kolšek s.p. Snimke zaslona projekata vlasništvo su njihovih vlasnika i prikazane su kao referenca.</p>"""},
        "privacy": {"title": "Politika privatnosti", "html": """
<p>Voditelj obrade osobnih podataka je BEEZEE.SI Katja Kolšek s.p., Ob Savinji 167, 3313 Polzela, Slovenija, <a href="mailto:katja@beezee.si">katja@beezee.si</a> (dalje »ja«).</p>
<h2>Koje podatke obrađujem i zašto</h2>
<p><strong>Kontaktni obrazac.</strong> Kad mi pišeš putem obrasca, obrađujem tvoje ime, adresu e-pošte i sadržaj poruke kako bih ti mogla odgovoriti. Pravna osnova je tvoja privola (čl. 6(1)(a) GDPR) i radnje prije sklapanja ugovora (čl. 6(1)(b) GDPR). Poruke čuvam najviše 2 godine nakon zadnjeg kontakta, osim ako iz njih nastane suradnja.</p>
<p><strong>Košnica (newsletter).</strong> Prijavom obrađujem tvoju adresu e-pošte kako bih ti poslala kontrolni popis i povremene obavijesti o novim aplikacijama i projektima. Pravna osnova je privola, koju potvrđuješ klikom u e-poruci za potvrdu (dvostruka potvrda). Odjaviti se možeš bilo kada putem poveznice na dnu svake poruke ili porukom na katja@beezee.si. Popis članova čuvam na vlastitom poslužitelju (Neoserv, Slovenija); ne koristim vanjske alate za newsletter.</p>
<p><strong>Kupnja licence za BeeZee Pošiljke.</strong> Licence se kupuju u trgovini na trgovina.beezee.si. Kako tamo obrađujem podatke pri kupnji i provjeri licence, piše u <a href="https://trgovina.beezee.si/politika-zasebnosti/">politici privatnosti trgovine</a> (na slovenskom).</p>
<p><strong>Zapisi poslužitelja.</strong> Stranicu hostira Neoserv (Slovenija). Poslužitelj iz tehničkih i sigurnosnih razloga kratko bilježi IP adresu, vrijeme pristupa i traženu stranicu. Pravna osnova je moj legitimni interes (čl. 6(1)(f) GDPR).</p>
<p><strong>Statistika posjeta (Matomo).</strong> Za mjerenje posjeta koristim Matomo koji radi na mom poslužitelju (Neoserv, Slovenija), pa podaci ne idu Googleu ni drugim pružateljima. Matomo je postavljen <strong>bez kolačića</strong>, tvoja IP adresa se skraćuje (anonimizira), a poštuje se postavka »Ne prati« (Do Not Track). Bilježim koje stranice pregledavaš, odakle dolaziš (npr. tražilica), vrstu uređaja i preglednika te klikove na gumbe za probu i kupnju. Podaci služe samo za poboljšanje stranice i ne povezujem ih s tvojim identitetom. Pravna osnova je moj legitimni interes (čl. 6(1)(f) GDPR). Detaljni zapisi čuvaju se najviše 13 mjeseci.</p>
<h2>Kome prosljeđujem podatke</h2>
<p>Podatke ne prodajem i ne prosljeđujem trećim stranama, osim pružatelju hostinga i knjigovodstvenom servisu, koji rade prema mojim uputama i u skladu s GDPR-om.</p>
<h2>Tvoja prava</h2>
<p>U svakom trenutku možeš zatražiti pristup svojim podacima, ispravak, brisanje, ograničenje obrade ili prijenos podataka te povući privolu. Piši na <a href="mailto:katja@beezee.si">katja@beezee.si</a>. Pritužbu možeš podnijeti Informacijskom povjereniku Republike Slovenije (www.ip-rs.si) ili AZOP-u u Hrvatskoj.</p>
<p>Zadnje ažuriranje: 15. 12. 2026.</p>"""},
        "cookies": {"title": "Kolačići", "html": """
<p>Ova stranica <strong>ne koristi kolačiće za praćenje ili oglašavanje</strong>, pa zato nema obavijesti o kolačićima.</p>
<p>Za statistiku posjeta koristim Matomo na vlastitom poslužitelju, postavljen <strong>bez kolačića</strong> i s anonimiziranim IP adresama. Više u <a href="/hr/privatnost/">politici privatnosti</a>.</p>
<p>Jedini podaci koji se mogu spremiti u tvoj preglednik tehnički su nužni za rad stranice (npr. zaštita obrasca od zlouporabe). Ne mogu se isključiti jer bez njih stranica ne radi ispravno i ne koriste se za praćenje.</p>
<p>Ako u budućnosti dodam usluge koje koriste kolačiće, ažurirat ću ovu stranicu i po potrebi zatražiti privolu.</p>
<p>Zadnje ažuriranje: 15. 12. 2026.</p>"""},
    },
}

# Splošni pogoji spletne strani (besedila v terms.py); pogoji za licence vtičnikov so na trgovina.beezee.si/pogoji/
from terms import TERMS
for _l in LANGS:
    LEGAL[_l]["terms"] = TERMS[_l]
