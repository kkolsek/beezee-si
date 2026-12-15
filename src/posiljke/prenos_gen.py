#!/usr/bin/env python3
"""Zgradi zahvalno stran po prenosu vtičnika (DPD: /posiljke/prenos/, /hr/posiljke/preuzimanje/; GLS: /posiljke/gls/prenos/, /hr/posiljke/gls/preuzimanje/).
Zaženi: python3 src/posiljke/prenos_gen.py  (zapiše src/posiljke/prenos/index.html in src/hr/posiljke/preuzimanje/index.html)."""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
SERVER = "https://trgovina.beezee.si"
ZIP = SERVER + "/wp-json/bzl/v1/latest?plugin=dpd"
GUIDE = SERVER + "/wp-json/bzl/v1/guide"
HELP = "info@beezee.si"

T = {
 "sl": dict(
  path="/posiljke/prenos/", out="posiljke/prenos/index.html", sales="/posiljke/", home="/",
  title="Prenos in namestitev | BeeZee Pošiljke – DPD",
  desc="Kako namestiš BeeZee Pošiljke – DPD v WordPress: naloži zip, poveži EasyShip in začni brezplačni preizkus.",
  kicker="Prenos se je začel", h1="Še 4 koraki do <em>prve nalepke</em>",
  lead="Datoteka <b>beezee-posiljke-dpd.zip</b> se prenaša v mapo Prenosi. Namestitev vzame približno 5 minut.",
  again="Prenos se ni začel? Prenesi znova", mail_cta="Pošlji mi navodila na e-pošto",
  warn_h="Zipa ne razpakiraj",
  warn="WordPress potrebuje cel <b>.zip</b>. Če se je namesto zipa pojavila mapa (Safari na Macu zip razpakira sam), prenesi znova in mapo pusti pri miru – ali jo z desnim klikom spet stisni v .zip. V Safariju to izklopiš v <i>Safari → Nastavitve → Splošno → »Po prenosu odpri ›varne‹ datoteke«</i>.",
  steps=[
   ("Naloži vtičnik", "V WordPressu odpri <b>Vtičniki → Dodaj nov vtičnik</b> in zgoraj klikni <b>Naloži vtičnik</b>. Izberi preneseni zip in klikni <b>Namesti zdaj</b>.", "Vtičniki › Dodaj nov vtičnik", "upload"),
   ("Omogoči", "Ko se namesti, klikni <b>Omogoči vtičnik</b>. V meniju levo se pojavi <b>BeeZee Pošiljke</b>.", "Vtičniki", "activate"),
   ("Poveži EasyShip", "Odpri <b>BeeZee Pošiljke → Nastavitve</b>, na zavihku <b>Povezava</b> vpiši uporabniško ime in geslo za DPD EasyShip in klikni <b>Preveri povezavo</b>. Dostop (API) dobiš pri DPD.", "BeeZee Pošiljke › Nastavitve › Povezava", "connect"),
   ("Začni preizkus", "Na zavihku <b>Licenca</b> vpiši e-naslov in klikni <b>Začni preizkus</b>. Ključ pride po e-pošti. 10 dni začne teči šele ob prvi nalepki.", "BeeZee Pošiljke › Nastavitve › Licenca", "trial"),
  ],
  ui=dict(upload="Naloži vtičnik", choose="Izberi datoteko", file="beezee-posiljke-dpd.zip", install="Namesti zdaj",
          activate="Omogoči vtičnik", installed="Vtičnik je bil uspešno nameščen.", menu="BeeZee Pošiljke",
          user="Uporabniško ime", pw="Geslo", check="Preveri povezavo", ok="Povezava deluje",
          email="E-naslov", start="Začni preizkus", trial="10 dni ali 30 nalepk", dash="Nadzorna plošča"),
  form_h="Navodila še na e-pošto?", form_p="Pošljem ti povezavo za prenos in ta navodila, da jih imaš pri roki, ko boš za računalnikom z WordPressom. Čez 2 dni te še enkrat vprašam, ali ti je uspelo – samo enkrat.",
  ph="tvoj@email.si", send="Pošlji navodila", news="Želim prejemati tudi novice o BeeZee Pošiljke (npr. ko izide GLS). Odjava kadarkoli.",
  priv='E-naslov uporabim samo za ta navodila in eno opomnilo. <a href="https://trgovina.beezee.si/politika-zasebnosti/">Zasebnost</a>',
  sending="Pošiljam …", sent="Navodila so na poti. Preveri e-pošto (tudi mapo z neželeno pošto).",
  err="Ups, ni šlo. Preveri e-naslov ali poskusi čez nekaj minut. Lahko mi pišeš tudi na " + HELP + ".",
  help_kicker="brezplačno", help_h="Raje, da ga namestimo mi?",
  help_p="Namestitev in povezavo z EasyShipom naredimo brezplačno. Gesla nam ne pošiljaš – dostop nam odpreš sam in ga po koncu zapreš.",
  help_steps=[
   "V WordPressu odpri <b>Uporabniki → Dodaj novega uporabnika</b>.",
   "Vpiši e-naslov <b>" + HELP + "</b>, izberi vlogo <b>Skrbnik</b> in pusti obkljukano pošiljanje e-pošte novemu uporabniku. Geslo si nastavimo sami.",
   "Pošlji nam kratko sporočilo z naslovom trgovine (gumb spodaj).",
   "Ko je vtičnik nameščen, ti sporočimo – uporabnika takrat izbriši. Uporabniško ime in geslo za EasyShip vpišeš sam (ali nas pokličeš in greva skupaj čez).",
  ],
  help_btn="Pišite mi – namestite ga vi", help_subj="Namestitev BeeZee Pošiljke", help_body="Pozdravljeni, prosim za brezplačno namestitev vtičnika BeeZee Pošiljke – DPD.\n\nNaslov trgovine: \nUporabnika " + HELP + " (Skrbnik) sem dodal/-a: da / še ne\n\nHvala!",
  back="← Nazaj na BeeZee Pošiljke",
  q_h="Se je kje zataknilo?",
  qs=[
   ("»Paketa ni mogoče namestiti« ali »Ni najdenega veljavnega vtičnika«", "Zip je bil razpakiran ali pa si izbral/-a napačno datoteko. Prenesi znova in naloži <b>beezee-posiljke-dpd-….zip</b>."),
   ("Ne vidim gumba »Naloži vtičnik«", "Gumb vidi samo skrbnik. Pri nekaterih gostovanjih (npr. WordPress.com brez poslovnega paketa) nalaganje vtičnikov ni mogoče."),
   ("Nimam še dostopa do EasyShip", "Dostopne podatke dobiš pri DPD. Vtičnik lahko že namestiš – dnevi preizkusa ne tečejo, dokler ne ustvariš prve nalepke."),
   ("Preizkusa ne morem začeti na testni kopiji", "Preizkus deluje samo na pravi domeni trgovine (ne na staging, test., localhost). Na testni kopiji vpiši kupljen ključ – ne porabi mesta."),
  ],
  langnav=('<a href="/posiljke/prenos/" lang="sl" hreflang="sl" aria-current="page">SL</a><a href="/en/" lang="en" hreflang="en">EN</a><a href="/hr/posiljke/preuzimanje/" lang="hr" hreflang="hr">HR</a>'),
  nav='<a href="/#delo">Delo</a><a href="/#storitve">Storitve</a><a href="/#o-meni">O meni</a><a href="/#panj">Panj</a><a href="/#kontakt">Kontakt</a>',
  navlabel="Glavni meni", menu_l="Meni", close="Zapri", acc="Moj račun", prices="Cene",
  footlegal='<span>SL · EN · HR</span><a href="/zasebnost/">Zasebnost</a><a href="/piskotki/">Piškotki</a><a href="/impresum/">Impresum</a><a href="/pogoji/">Pogoji</a><a href="https://trgovina.beezee.si/moj-racun/">Moj račun (licence)</a>',
  footnav_l="Noga",
 ),
 "hr": dict(
  path="/hr/posiljke/preuzimanje/", out="hr/posiljke/preuzimanje/index.html", sales="/hr/posiljke/", home="/hr/",
  title="Preuzimanje i instalacija | BeeZee Pošiljke – DPD",
  desc="Kako instalirati BeeZee Pošiljke – DPD u WordPress: učitaj zip, poveži EasyShip i započni besplatno probno razdoblje.",
  kicker="Preuzimanje je počelo", h1="Još 4 koraka do <em>prve naljepnice</em>",
  lead="Datoteka <b>beezee-posiljke-dpd.zip</b> preuzima se u mapu Preuzimanja. Instalacija traje oko 5 minuta.",
  again="Preuzimanje nije počelo? Preuzmi ponovno", mail_cta="Pošalji mi upute e-poštom",
  warn_h="Ne raspakiraj zip",
  warn="WordPress treba cijeli <b>.zip</b>. Ako se umjesto zipa pojavila mapa (Safari na Macu sam raspakira zip), preuzmi ponovno i mapu ne diraj – ili je desnim klikom ponovno sažmi u .zip. U Safariju to isključuješ u <i>Safari → Postavke → Općenito → »Otvori ›sigurne‹ datoteke nakon preuzimanja«</i>.",
  steps=[
   ("Učitaj dodatak", "U WordPressu otvori <b>Dodaci → Dodaj novi dodatak</b> i gore klikni <b>Učitaj dodatak</b>. Odaberi preuzeti zip i klikni <b>Instaliraj sada</b>.", "Dodaci › Dodaj novi dodatak", "upload"),
   ("Aktiviraj", "Nakon instalacije klikni <b>Aktiviraj dodatak</b>. U izborniku lijevo pojavit će se <b>BeeZee Pošiljke</b>.", "Dodaci", "activate"),
   ("Poveži EasyShip", "Otvori <b>BeeZee Pošiljke → Nastavitve</b>, na kartici <b>Povezava</b> upiši korisničko ime i lozinku za DPD EasyShip i klikni <b>Preveri povezavo</b>. Pristup (API) dobivaš od DPD-a.", "BeeZee Pošiljke › Nastavitve › Povezava", "connect"),
   ("Započni probu", "Na kartici <b>Licenca</b> upiši e-mail adresu i klikni <b>Začni preizkus</b>. Ključ stiže e-poštom. 10 dana počinje teći tek od prve naljepnice.", "BeeZee Pošiljke › Nastavitve › Licenca", "trial"),
  ],
  ui=dict(upload="Učitaj dodatak", choose="Odaberi datoteku", file="beezee-posiljke-dpd.zip", install="Instaliraj sada",
          activate="Aktiviraj dodatak", installed="Dodatak je uspješno instaliran.", menu="BeeZee Pošiljke",
          user="Uporabniško ime", pw="Geslo", check="Preveri povezavo", ok="Veza radi",
          email="E-naslov", start="Začni preizkus", trial="10 dana ili 30 naljepnica", dash="Nadzorna ploča"),
  form_h="Upute i na e-poštu?", form_p="Pošaljem ti poveznicu za preuzimanje i ove upute da ih imaš pri ruci kad budeš za računalom s WordPressom. Za 2 dana još te jednom pitam je li uspjelo – samo jednom.",
  ph="tvoj@email.hr", send="Pošalji upute", news="Želim primati i novosti o BeeZee Pošiljke (npr. kad izađe GLS). Odjava u bilo kojem trenutku.",
  priv='E-mail adresu koristim samo za ove upute i jedan podsjetnik. <a href="https://trgovina.beezee.si/politika-zasebnosti/">Privatnost</a>',
  sending="Šaljem …", sent="Upute su na putu. Provjeri e-poštu (i mapu neželjene pošte).",
  err="Ups, nije uspjelo. Provjeri e-mail adresu ili pokušaj za nekoliko minuta. Možeš mi pisati i na " + HELP + ".",
  help_kicker="besplatno", help_h="Radije da ga instaliramo mi?",
  help_p="Instalaciju i povezivanje s EasyShipom radimo besplatno. Lozinku nam ne šalješ – pristup nam otvaraš sam i zatvaraš ga na kraju.",
  help_steps=[
   "U WordPressu otvori <b>Korisnici → Dodaj novog korisnika</b>.",
   "Upiši e-mail <b>" + HELP + "</b>, odaberi ulogu <b>Administrator</b> i ostavi označeno slanje e-pošte novom korisniku. Lozinku postavljamo sami.",
   "Pošalji nam kratku poruku s adresom trgovine (gumb ispod).",
   "Kad je dodatak instaliran, javimo ti – tada obriši korisnika. Korisničko ime i lozinku za EasyShip upisuješ sam (ili nas nazoveš pa prođemo zajedno).",
  ],
  help_btn="Pišite mi – instalirajte ga vi", help_subj="Instalacija BeeZee Pošiljke", help_body="Pozdrav, molim besplatnu instalaciju dodatka BeeZee Pošiljke – DPD.\n\nAdresa trgovine: \nKorisnika " + HELP + " (Administrator) sam dodao/la: da / još ne\n\nHvala!",
  back="← Natrag na BeeZee Pošiljke",
  q_h="Je li negdje zapelo?",
  qs=[
   ("»Paket se ne može instalirati« ili »Nije pronađen valjani dodatak«", "Zip je raspakiran ili si odabrao/la pogrešnu datoteku. Preuzmi ponovno i učitaj <b>beezee-posiljke-dpd-….zip</b>."),
   ("Ne vidim gumb »Učitaj dodatak«", "Gumb vidi samo administrator. Kod nekih hostinga (npr. WordPress.com bez poslovnog paketa) učitavanje dodataka nije moguće."),
   ("Još nemam pristup EasyShipu", "Pristupne podatke dobivaš od DPD-a. Dodatak već možeš instalirati – dani probnog razdoblja ne teku dok ne izradiš prvu naljepnicu."),
   ("Ne mogu započeti probu na testnoj kopiji", "Proba radi samo na pravoj domeni trgovine (ne na staging, test., localhost). Na testnoj kopiji upiši kupljeni ključ – ne troši mjesto."),
  ],
  langnav=('<a href="/posiljke/prenos/" lang="sl" hreflang="sl">SL</a><a href="/en/" lang="en" hreflang="en">EN</a><a href="/hr/posiljke/preuzimanje/" lang="hr" hreflang="hr" aria-current="page">HR</a>'),
  nav='<a href="/hr/#delo">Radovi</a><a href="/hr/#storitve">Usluge</a><a href="/hr/#o-meni">O meni</a><a href="/hr/#panj">Košnica</a><a href="/hr/#kontakt">Kontakt</a>',
  navlabel="Glavni izbornik", menu_l="Izbornik", close="Zatvori", acc="Moj račun", prices="Cijene",
  footlegal='<span>SL · EN · HR</span><a href="/hr/privatnost/">Privatnost</a><a href="/hr/kolacici/">Kolačići</a><a href="/hr/impresum/">Impresum</a><a href="/hr/uvjeti/">Uvjeti</a><a href="https://trgovina.beezee.si/moj-racun/">Moj račun (licence)</a>',
  footnav_l="Podnožje",
 ),
}

# ---- GLS (od 12. 12. 2026): iste strani, drugačna povezava (MyGLS), zip in poti ----
def _gls(base, lang):
    t = dict(base); u = dict(base["ui"]); hr = lang == "hr"
    u.update(file="beezee-posiljke-gls.zip", menu="BeeZee Pošiljke",
             user="E-pošta (uporabniško ime)", pw="Geslo", client="Številka stranke GLS",
             user_v="trgovina@primer.si", client_v="123456789")
    t.update(ui=u, plugin="gls", zip=SERVER + "/wp-json/bzl/v1/latest?plugin=gls",
             prices="Več o GLS" if not hr else "Više o GLS-u", prices_href=("/hr/posiljke/gls/" if hr else "/posiljke/gls/") + "#funkcije")
    sl_p, hr_p = "/posiljke/gls/prenos/", "/hr/posiljke/gls/preuzimanje/"
    t["alt_sl"], t["alt_hr"] = sl_p, hr_p
    if not hr:
        t.update(path=sl_p, out="posiljke/gls/prenos/index.html", sales="/posiljke/gls/",
          title="Prenos in namestitev | BeeZee Pošiljke – GLS",
          desc="Kako namestiš BeeZee Pošiljke – GLS v WordPress: naloži zip, poveži MyGLS in začni brezplačni preizkus.",
          lead="Datoteka <b>beezee-posiljke-gls.zip</b> se prenaša v mapo Prenosi. Namestitev vzame približno 5 minut.",
          steps=[
           base["steps"][0], base["steps"][1],
           ("Poveži MyGLS", "Odpri <b>BeeZee Pošiljke → GLS – nastavitve</b>, na zavihku <b>Povezava</b> vpiši e-pošto in geslo za MyGLS ter <b>številko stranke GLS</b> (MyGLS → Profil) in klikni <b>Preveri povezavo</b>.", "BeeZee Pošiljke › GLS – nastavitve › Povezava", "connect"),
           ("Začni preizkus", "Na zavihku <b>Licenca</b> vpiši e-naslov in klikni <b>Začni preizkus</b>. Ključ pride po e-pošti. 10 dni začne teči šele ob prvi nalepki.", "BeeZee Pošiljke › GLS – nastavitve › Licenca", "trial"),
          ],
          news="Želim prejemati tudi novice o BeeZee Pošiljke. Odjava kadarkoli.",
          help_p="Namestitev in povezavo z MyGLS naredimo brezplačno. Gesla nam ne pošiljaš – dostop nam odpreš sam in ga po koncu zapreš.",
          help_steps=base["help_steps"][:3] + ["Ko je vtičnik nameščen, ti sporočimo – uporabnika takrat izbriši. E-pošto, geslo in številko stranke za MyGLS vpišeš sam (ali nas pokličeš in greva skupaj čez)."],
          help_body="Pozdravljeni, prosim za brezplačno namestitev vtičnika BeeZee Pošiljke – GLS.\n\nNaslov trgovine: \nUporabnika " + HELP + " (Skrbnik) sem dodal/-a: da / še ne\n\nHvala!",
          qs=[
           (base["qs"][0][0], "Zip je bil razpakiran ali pa si izbral/-a napačno datoteko. Prenesi znova in naloži <b>beezee-posiljke-gls-….zip</b>."),
           base["qs"][1],
           ("Kje najdem številko stranke GLS?", "V MyGLS pod <b>Profil</b> (ID stranke). Za e-pošto in geslo uporabiš iste podatke kot za prijavo v MyGLS. Če MyGLS še nimaš, ga uredi pri GLS – vtičnik lahko že namestiš, dnevi preizkusa ne tečejo, dokler ne ustvariš prve nalepke."),
           ("Imam že vtičnik za DPD – ali gre skupaj?", "Da. Oba vtičnika delujeta hkrati v isti trgovini, v skupnem meniju <b>BeeZee Pošiljke</b>. Seznam blokiranih strank pri povzetju je skupen."),
           base["qs"][3],
          ],
          langnav=('<a href="%s" lang="sl" hreflang="sl" aria-current="page">SL</a><a href="/en/" lang="en" hreflang="en">EN</a><a href="%s" lang="hr" hreflang="hr">HR</a>' % (sl_p, hr_p)))
    else:
        t.update(path=hr_p, out="hr/posiljke/gls/preuzimanje/index.html", sales="/hr/posiljke/gls/",
          title="Preuzimanje i instalacija | BeeZee Pošiljke – GLS",
          desc="Kako instalirati BeeZee Pošiljke – GLS u WordPress: učitaj zip, poveži MyGLS i započni besplatno probno razdoblje.",
          lead="Datoteka <b>beezee-posiljke-gls.zip</b> preuzima se u mapu Preuzimanja. Instalacija traje oko 5 minuta.",
          steps=[
           base["steps"][0], base["steps"][1],
           ("Poveži MyGLS", "Otvori <b>BeeZee Pošiljke → GLS – nastavitve</b>, na kartici <b>Povezava</b> upiši e-mail i lozinku za MyGLS te <b>broj klijenta GLS</b> (MyGLS → Profil) i klikni <b>Preveri povezavo</b>.", "BeeZee Pošiljke › GLS – nastavitve › Povezava", "connect"),
           ("Započni probu", "Na kartici <b>Licenca</b> upiši e-mail adresu i klikni <b>Začni preizkus</b>. Ključ stiže e-poštom. 10 dana počinje teći tek od prve naljepnice.", "BeeZee Pošiljke › GLS – nastavitve › Licenca", "trial"),
          ],
          news="Želim primati i novosti o BeeZee Pošiljke. Odjava u bilo kojem trenutku.",
          help_p="Instalaciju i povezivanje s MyGLS-om radimo besplatno. Lozinku nam ne šalješ – pristup nam otvaraš sam i zatvaraš ga na kraju.",
          help_steps=base["help_steps"][:3] + ["Kad je dodatak instaliran, javimo ti – tada obriši korisnika. E-mail, lozinku i broj klijenta za MyGLS upisuješ sam (ili nas nazoveš pa prođemo zajedno)."],
          help_body="Pozdrav, molim besplatnu instalaciju dodatka BeeZee Pošiljke – GLS.\n\nAdresa trgovine: \nKorisnika " + HELP + " (Administrator) sam dodao/la: da / još ne\n\nHvala!",
          qs=[
           (base["qs"][0][0], "Zip je raspakiran ili si odabrao/la pogrešnu datoteku. Preuzmi ponovno i učitaj <b>beezee-posiljke-gls-….zip</b>."),
           base["qs"][1],
           ("Gdje mogu pronaći broj klijenta GLS?", "U MyGLS-u pod <b>Profil</b> (ID klijenta). Za e-mail i lozinku koristiš iste podatke kao za prijavu u MyGLS. Ako još nemaš MyGLS, dogovori ga s GLS-om – dodatak već možeš instalirati, dani probnog razdoblja ne teku dok ne izradiš prvu naljepnicu."),
           ("Već imam dodatak za DPD – rade li zajedno?", "Da. Oba dodatka rade istodobno u istoj trgovini, u zajedničkom izborniku <b>BeeZee Pošiljke</b>. Popis blokiranih kupaca za pouzeće je zajednički."),
           base["qs"][3],
          ],
          langnav=('<a href="%s" lang="sl" hreflang="sl">SL</a><a href="/en/" lang="en" hreflang="en">EN</a><a href="%s" lang="hr" hreflang="hr" aria-current="page">HR</a>' % (sl_p, hr_p)))
    return t

for _l in ("sl", "hr"):
    T[_l].setdefault("plugin", "dpd"); T[_l].setdefault("zip", ZIP)
    T[_l].setdefault("alt_sl", "/posiljke/prenos/"); T[_l].setdefault("alt_hr", "/hr/posiljke/preuzimanje/")
T["gls-sl"] = _gls(T["sl"], "sl")
T["gls-hr"] = _gls(T["hr"], "hr")

CSS = """
.pr-hero{padding:56px 120px 40px;position:relative;overflow:hidden}
.pr-hero .wrap{max-width:900px}
.pr-kicker{font-family:var(--hand);font-weight:700;font-size:26px;color:var(--grey);margin:0 0 8px;transform:rotate(-2deg);display:inline-block}
.pr-kicker::before{content:"";display:inline-block;width:16px;height:18px;background:var(--honey);clip-path:var(--hex);margin-right:10px;vertical-align:-2px;animation:pr-pulse 1.4s ease-in-out infinite}
@keyframes pr-pulse{50%{transform:scale(.6)}}
.pr-hero h1{font-size:54px;letter-spacing:-.5px;margin:0}
.pr-hero h1 em{font-style:normal;background:linear-gradient(transparent 62%,var(--honey) 62%)}
.pr-lead{font-size:19px;line-height:1.55;color:var(--grey);margin:18px 0 26px;max-width:640px}
.pr-ctas{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.pr-hexdeco{position:absolute;right:-80px;top:30px;width:280px;height:320px;background:var(--pale);clip-path:var(--hex);z-index:-1}
.pr-warn{margin:34px 0 0;display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start;background:#FFF6F3;border:2px solid var(--ink);border-radius:16px;padding:20px 22px;max-width:860px}
.pr-warn .ico{width:44px;height:50px;background:#F28B6B;clip-path:var(--hex);display:grid;place-items:center;font-weight:800;font-size:22px;color:#fff}
.pr-warn h2{font-size:22px;margin:0 0 6px}
.pr-warn p{margin:0;line-height:1.55;color:var(--ink)}
.pr-sec{padding:60px 120px}
.pr-sec.alt{background:var(--pale)}
.pr-steps{display:grid;gap:26px;max-width:1040px}
.pr-step{display:grid;grid-template-columns:1fr 1.05fr;gap:34px;align-items:center}
.pr-step h3{font-size:26px;margin:0 0 8px;display:flex;align-items:center;gap:14px}
.pr-step h3 span{display:grid;place-items:center;width:50px;height:56px;background:var(--ink);color:var(--honey);clip-path:var(--hex);font-size:24px;flex:none}
.pr-step p{margin:0;color:var(--grey);line-height:1.6;font-size:17px}
.pr-step p b{color:var(--ink)}
.pr-win{background:#fff;border:2px solid var(--ink);border-radius:12px;box-shadow:8px 8px 0 var(--ink);overflow:hidden;font-size:14px;font-family:-apple-system,"Segoe UI",Roboto,sans-serif}
.pr-win-top{display:flex;align-items:center;gap:7px;padding:9px 12px;background:#1d2327;color:#c3c4c7;font-size:12px}
.pr-win-top i{width:9px;height:9px;border-radius:50%;background:#50575e;display:block}
.pr-win-top span{margin-left:8px}
.pr-win-body{padding:16px 18px;background:#f0f0f1;min-height:120px}
.pr-wp-h{font-size:18px;font-weight:600;color:#1d2327;margin:0 0 12px;display:flex;align-items:center;gap:10px}
.pr-wp-btn{display:inline-block;border:1px solid #2271b1;color:#2271b1;border-radius:3px;padding:3px 9px;font-size:12.5px;background:#f6f7f7}
.pr-wp-btn.pri{background:#2271b1;color:#fff}
.pr-wp-card{background:#fff;border:1px solid #c3c4c7;padding:14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.pr-wp-file{border:1px solid #8c8f94;border-radius:3px;padding:3px 8px;font-size:12.5px;background:#f6f7f7}
.pr-wp-ok{background:#fff;border-left:4px solid #00a32a;padding:10px 12px;margin:0 0 10px;font-size:13px}
.pr-wp-field{display:grid;grid-template-columns:120px 1fr;gap:8px;align-items:center;margin:0 0 8px;font-size:13px}
.pr-wp-field span:last-child{background:#fff;border:1px solid #8c8f94;border-radius:3px;padding:4px 8px;color:#50575e}
.pr-hl{outline:3px solid var(--honey);outline-offset:2px;border-radius:3px}
.pr-tabs{display:flex;gap:2px;margin:0 0 12px;font-size:12.5px}
.pr-tabs span{padding:5px 10px;background:#dcdcde;color:#50575e}
.pr-tabs span.on{background:#fff;color:#1d2327;font-weight:600}
.pr-badge{display:inline-block;background:#DDF3D8;color:#1E5A16;font-weight:700;font-size:12px;padding:3px 9px;border-radius:99px}
.pr-side{display:grid;grid-template-columns:150px 1fr;gap:0;min-height:120px}
.pr-side ul{list-style:none;margin:0;padding:8px 0;background:#1d2327;color:#c3c4c7;font-size:12.5px}
.pr-side li{padding:6px 12px}
.pr-side li.on{background:#2271b1;color:#fff;font-weight:600}
.pr-side div{padding:14px 16px;background:#f0f0f1}
.pr-two{display:grid;grid-template-columns:1fr 1fr;gap:24px;max-width:1040px}
.pr-card{background:#fff;border:2px solid var(--ink);border-radius:18px;padding:30px 28px;position:relative}
.pr-card.ink{background:var(--ink);color:var(--cream)}
.pr-card.ink p,.pr-card.ink li{color:var(--muted)}
.pr-card.ink b{color:var(--cream)}
.pr-card h2{font-size:30px;margin:0 0 10px}
.pr-card p{margin:0 0 18px;color:var(--grey);line-height:1.55}
.pr-card ol{margin:0 0 22px;padding-left:22px;line-height:1.6}
.pr-card ol li{padding:0 0 8px}
.pr-tag{position:absolute;top:-16px;right:20px;background:var(--honey);color:var(--ink);font-family:var(--hand);font-weight:700;font-size:22px;padding:2px 14px;transform:rotate(3deg);border:2px solid var(--ink)}
.pr-form input[type=email]{width:100%;height:52px;border:2px solid var(--ink);border-radius:10px;padding:0 16px;font:inherit;margin:0 0 12px;background:#fff}
.pr-form label.chk{display:flex;gap:10px;align-items:flex-start;font-size:14.5px;color:var(--grey);margin:0 0 16px;line-height:1.45}
.pr-form label.chk input{margin-top:3px;width:18px;height:18px;flex:none;accent-color:var(--ink)}
.pr-form .btn{width:100%}
.pr-form .msg{margin:12px 0 0;font-weight:700;min-height:22px}
.pr-form .msg.ok{color:#1f7a3a}.pr-form .msg.err{color:#b3261e}
.pr-form .small{font-size:13px;color:var(--muted);margin:10px 0 0}
.pr-form .small a{color:inherit}
.pr-faq{max-width:860px}
.pr-faq details{border-bottom:2px solid var(--ink);padding:18px 0}
.pr-faq summary{cursor:pointer;font-family:var(--head);font-weight:700;font-size:20px;list-style:none;display:flex;justify-content:space-between;gap:20px}
.pr-faq summary::-webkit-details-marker{display:none}
.pr-faq summary::after{content:"+";font-size:26px;line-height:1}
.pr-faq details[open] summary::after{content:"–"}
.pr-faq details p{margin:10px 0 0;color:var(--grey);line-height:1.6}
.pr-h2{font-size:40px;margin:0 0 28px}
#navodila{scroll-margin-top:110px}
@media (max-width:1100px){.pr-hero,.pr-sec{padding-left:40px;padding-right:40px}}
@media (max-width:820px){.pr-step,.pr-two{grid-template-columns:1fr}.pr-step{gap:16px}}
@media (max-width:720px){.pr-hero,.pr-sec{padding-left:20px;padding-right:20px}.pr-hero{padding-top:28px}.pr-hero h1{font-size:36px}.pr-h2{font-size:30px}.pr-card{padding:26px 20px}.pr-side{grid-template-columns:1fr}.pr-side ul{display:none}.pr-wp-field{grid-template-columns:1fr}}
"""

def mock(kind, u, crumb):
    if kind == "upload":
        body = ('<div class="pr-wp-h">%s <span class="pr-wp-btn pr-hl">%s</span></div>'
                '<div class="pr-wp-card"><span class="pr-wp-file">%s</span><span>%s</span><span class="pr-wp-btn pri pr-hl">%s</span></div>') % (
            html.escape(crumb.split("›")[-1].strip()), u["upload"], u["choose"], u["file"], u["install"])
    elif kind == "activate":
        body = '<div class="pr-wp-ok">%s</div><span class="pr-wp-btn pri pr-hl">%s</span>' % (u["installed"], u["activate"])
        return '<div class="pr-win" aria-hidden="true"><div class="pr-win-top"><i></i><i></i><i></i><span>%s</span></div><div class="pr-side"><ul><li>%s</li><li>WooCommerce</li><li class="on pr-hl">%s</li><li>%s</li></ul><div>%s</div></div></div>' % (html.escape(crumb), u["dash"], u["menu"], html.escape(crumb.split("›")[0].strip()), body)
    elif kind == "connect":
        body = ('<div class="pr-tabs"><span>Pregled</span><span class="on">Povezava</span><span>Licenca</span></div>'
                '<div class="pr-wp-field"><span>%s</span><span>%s</span></div><div class="pr-wp-field"><span>%s</span><span>••••••••</span></div>%s'
                '<span class="pr-wp-btn pr-hl">%s</span> <span class="pr-badge">✓ %s</span>') % (
            u["user"], u.get("user_v", "trgovina_api"), u["pw"],
            ('<div class="pr-wp-field"><span>%s</span><span>%s</span></div>' % (u["client"], u["client_v"])) if u.get("client") else "",
            u["check"], u["ok"])
    else:
        body = ('<div class="pr-tabs"><span>Pregled</span><span>Povezava</span><span class="on">Licenca</span></div>'
                '<div class="pr-wp-field"><span>%s</span><span>ana@trgovina.si</span></div>'
                '<span class="pr-wp-btn pri pr-hl">%s</span> <span class="pr-badge">%s</span>') % (u["email"], u["start"], u["trial"])
    return '<div class="pr-win" aria-hidden="true"><div class="pr-win-top"><i></i><i></i><i></i><span>%s</span></div><div class="pr-win-body">%s</div></div>' % (html.escape(crumb), body)

def page(key):
    t = T[key]; u = t["ui"]; lang = "hr" if key.endswith("hr") else "sl"; ZIP = t["zip"]
    prices_href = t.get("prices_href", t["sales"] + "#cene")
    from urllib.parse import quote
    steps = "".join(
        '<div class="pr-step"><div><h3><span>%d</span>%s</h3><p>%s</p></div>%s</div>' % (i + 1, h, p, mock(k, u, c))
        for i, (h, p, c, k) in enumerate(t["steps"]))
    qs = "".join('<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), a) for q, a in t["qs"])
    helpol = "".join("<li>%s</li>" % s for s in t["help_steps"])
    mailto = "mailto:%s?subject=%s&body=%s" % (HELP, quote(t["help_subj"]), quote(t["help_body"]))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://beezee.si{t['path']}">
<link rel="alternate" hreflang="sl" href="https://beezee.si{t['alt_sl']}">
<link rel="alternate" hreflang="hr" href="https://beezee.si{t['alt_hr']}">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<!--BZ-BASE-CSS-->
<link rel="stylesheet" href="/assets/css/style.css">
<!--/BZ-BASE-CSS-->
<style>
/* Prenos in namestitev (predpona pr-). Ustvari src/posiljke/prenos_gen.py – ne urejaj ročno. */{CSS}</style>
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{t['home']}"><img src="/assets/img/logo-yellow.png" alt="" width="40" height="40"><span>BEEZEE</span></a>
    <nav class="main-nav" aria-label="{t['navlabel']}">{t['nav']}</nav>
    <div class="head-right">
      <nav class="lang" aria-label="Jezik">{t['langnav']}</nav>
      <a class="head-acc" href="https://trgovina.beezee.si/moj-racun/">{t['acc']}</a>
      <a class="btn btn-ink btn-sm head-cta" href="{prices_href}">{t['prices']}</a>
      <button class="burger" id="burger" type="button" aria-label="{t['menu_l']}" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  <div class="top"><span>BEEZEE</span><button type="button" class="close">{t['close']}</button></div>
  <nav aria-label="{t['menu_l']}"><a href="{t['sales']}">BeeZee Pošiljke</a><a href="#navodila">{t['mail_cta']}</a><a href="#pomoc">{t['help_h']}</a><a href="https://trgovina.beezee.si/moj-racun/">{t['acc']}</a></nav>
  <a class="btn btn-ink" href="{prices_href}">{t['prices']}</a>
</div>

<main>
<section class="pr-hero">
  <div class="pr-hexdeco" aria-hidden="true"></div>
  <div class="wrap">
    <p class="pr-kicker" id="pr-kicker">{t['kicker']}</p>
    <h1>{t['h1']}</h1>
    <p class="pr-lead">{t['lead']}</p>
    <div class="pr-ctas">
      <a class="btn btn-honey" id="pr-again" href="{ZIP}" download>{t['again']}</a>
      <a class="btn btn-outline" href="#navodila"><span>{t['mail_cta']}</span></a>
    </div>
    <div class="pr-warn"><div class="ico">!</div><div><h2>{t['warn_h']}</h2><p>{t['warn']}</p></div></div>
  </div>
</section>

<section class="pr-sec">
  <div class="pr-steps">{steps}</div>
</section>

<section class="pr-sec alt">
  <div class="pr-two">
    <div class="pr-card" id="navodila">
      <h2>{t['form_h']}</h2>
      <p>{t['form_p']}</p>
      <form class="pr-form" id="pr-form" action="{GUIDE}" method="post">
        <input type="hidden" name="plugin" value="{t['plugin']}"><input type="hidden" name="lang" value="{lang}"><input type="hidden" name="return" value="https://beezee.si{t['path']}">
        <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
        <input type="email" name="email" required placeholder="{t['ph']}" aria-label="E-mail" autocomplete="email">
        <label class="chk"><input type="checkbox" name="news" value="1">{t['news']}</label>
        <button class="btn btn-ink" type="submit">{t['send']}</button>
        <p class="msg" id="pr-msg" role="status"></p>
        <p class="small">{t['priv']}</p>
      </form>
    </div>
    <div class="pr-card ink" id="pomoc">
      <span class="pr-tag">{t['help_kicker']}</span>
      <h2>{t['help_h']}</h2>
      <p>{t['help_p']}</p>
      <ol>{helpol}</ol>
      <a class="btn btn-honey" href="{html.escape(mailto)}">{t['help_btn']}</a>
    </div>
  </div>
</section>

<section class="pr-sec">
  <h2 class="pr-h2">{t['q_h']}</h2>
  <div class="pr-faq">{qs}</div>
  <p style="margin:34px 0 0"><a href="{t['sales']}" style="color:var(--ink);font-weight:700">{t['back']}</a></p>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-brand"><img src="/assets/img/logo-black.png" alt="" width="30" height="30"><div><strong>BEEZEE</strong><br><span>BEEZEE.SI Katja Kolšek s.p.</span></div></div>
    <nav class="foot-nav" aria-label="{t['footnav_l']}">{t['nav']}</nav>
    <div class="foot-legal">{t['footlegal']}</div>
  </div>
</footer>

<!--BZ-BASE-JS-->
<script src="/assets/js/main.js?v=20261215"></script>
<!--/BZ-BASE-JS-->
<script>
(function(){{
  var ZIP={ZIP!r}, T={{sending:{t['sending']!r},sent:{t['sent']!r},err:{t['err']!r},send:{t['send']!r}}};
  var q=location.search, msg=document.getElementById('pr-msg'), f=document.getElementById('pr-form');
  function show(ok,txt){{msg.className='msg '+(ok?'ok':'err');msg.textContent=txt;}}
  // Prenos se začne sam ob prihodu s prodajne strani (ne po oddaji obrazca in ne ob osvežitvi).
  var key='bzDl'+location.pathname, done=false;
  try{{done=sessionStorage.getItem(key)==='1';}}catch(e){{}}
  if(!/poslano|napaka/.test(q) && !done){{
    setTimeout(function(){{var i=document.createElement('iframe');i.style.display='none';i.src=ZIP;document.body.appendChild(i);}},700);
    try{{sessionStorage.setItem(key,'1');}}catch(e){{}}
  }}
  if(/poslano=1/.test(q)) show(true,T.sent);
  if(/napaka=/.test(q)) show(false,T.err);
  if(f && window.fetch && window.FormData){{
    f.addEventListener('submit',function(e){{
      e.preventDefault();
      var b=f.querySelector('button[type=submit]'); b.disabled=true; b.textContent=T.sending;
      var d=new FormData(f); d.delete('return');
      fetch(f.action,{{method:'POST',body:d}}).then(function(r){{return r.json();}})
      .then(function(j){{ if(j&&j.ok){{show(true,T.sent);f.reset();}} else show(false,(j&&j.message)||T.err); }})
      .catch(function(){{show(false,T.err);}})
      .then(function(){{b.disabled=false;b.textContent=T.send;}});
    }});
  }}
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    for lang in ("sl", "hr", "gls-sl", "gls-hr"):
        out = os.path.join(SRC, T[lang]["out"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(lang))
        print("OK", out)
