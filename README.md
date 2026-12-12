# beezee.si – nova statična stran

Stran je čist HTML/CSS z malo JavaScripta, zgrajena po vzoru lonc.app. Brez WordPressa, brez Reacta.

## Mape
- `src/` – izvor. **Tukaj se ureja.**
  - `content.py` – vsa besedila SL/EN/HR, projekti v portfoliu, pravne strani
  - `style.css` – ves slog (pisave, barve, odzivnost)
  - `main.js` – mobilni meni, filter portfolia, čebela vodnica, polnjenje korakov z medom, pošiljanje obrazcev brez osvežitve
  - `build.py` – iz zgornjega zgradi `dist/`
  - `kontakt.php`, `panj.php` – obrazca (e-pošta, MailerLite)
  - `config.example.php` – predloga za `config.php` (API ključ MailerLite, naslov za pošto)
  - `.htaccess` – https, brez www, preusmeritve starih WP poti, predpomnjenje
- `dist/` – **zgrajena stran, to gre na strežnik** (vsebina mape v `public_html` oz. v mapo poddomene test.beezee.si).

## Kako spremeniš besedilo
1. uredi `src/content.py`
2. zaženi `python3 src/build.py` (potrebuje samo Python 3; slike in pisave so že v `dist/assets`)
3. `git commit` + `git push` v GitHub (`kkolsek/beezee-si`)
4. v cPanelu → Git Version Control → beezee-si → **Update from Remote**, nato **Deploy HEAD Commit** – `.cpanel.yml` prekopira `dist/` na strežnik

## Kontrolni seznam (PDF za Panj)
- vsebina: `src/pdf/checklist_content.py` (SL/EN/HR), generator: `python3 src/pdf/make_checklist.py` → `dist/assets/pdf/beezee-kontrolni-seznam-{sl,en,hr}.pdf`
- potrebuje `pip install reportlab fonttools brotli`; pisave vzame iz `dist/assets/fonts`
- po potrditvi prijave `panj.php` pošlje pozdravno e-pošto s povezavo na PDF, stran »Dobrodošli v panju« ima gumb za prenos

## Git / objava
- repozitorij: https://github.com/kkolsek/beezee-si (javni – namenoma, da cPanel lahko prenaša brez prijave; gesel in ključev v njem ni, `config.php` je v .gitignore), v cPanelu kloniran v `/home/beezeesi/repositories/beezee-si`
- **od 20. 11. 2026** `.cpanel.yml` razporeja neposredno na **beezee.si** (`public_html`): prekopira `dist/`, nato na strežniku zažene `python3 src/build.py` z `BEEZEE_DIST=public_html`. Strani se torej zgradijo iz `src/` ob vsakem deployu, tudi če `dist/` v repozitoriju ni svež.
- preusmeritve pausie.si/getpausie.com → pausie.app in lonc.si → lonc.app so na vrhu `src/.htaccess` (in `dist/.htaccess`) – ne briši jih
- test.beezee.si je izbrisan (20. 11. 2026)
- splošni pogoji spletne strani: besedila v `src/terms.py`, strani `/pogoji/`, `/en/terms/`, `/hr/uvjeti/`
- pogoji za licence vtičnikov BeeZee Pošiljke so ločeni, v trgovini: https://trgovina.beezee.si/pogoji/ (tudi politika zasebnosti za nakup: https://trgovina.beezee.si/politika-zasebnosti/)

## URL-ji
- `/posiljke/prenos/` in `/hr/posiljke/preuzimanje/` – stran po kliku »Preizkusi brezplačno« (noindex): samodejni prenos zipa, navodilo v 4 korakih, obrazec »pošlji mi navodila« (gre na licenčni strežnik `trgovina.beezee.si/wp-json/bzl/v1/guide`, ne na beezee.si), brezplačna namestitev. HTML ustvari `python3 src/posiljke/prenos_gen.py` – ne urejaj ročno.
- `/posiljke/navodila/` in `/posiljke/gls/navodila/` – spletna kopija navodil za uporabo vtičnikov (SL, v sitemapu). Ustvari jih `python3 src/posiljke/navodila_gen.py dpd|gls "<mapa navodila iz vtičnika>"` – po vsaki novi verziji vtičnika znova; ne urejaj ročno (besedilo se ureja v vtičniku). `build.py` mapi s slikami prekopira na strežnik.
- `/` slovensko, `/en/` angleško, `/hr/` hrvaško (hreflang je nastavljen)
- `/zasebnost/`, `/piskotki/`, `/impresum/` (+ EN in HR različice)
- `/hvala/` – stran po oddaji obrazca brez JavaScripta (noindex)
- `/sitemap.xml`, `/robots.txt`

## Obrazci – kako delujeta
- **Kontakt** (`kontakt.php`): pošlje e-pošto na katja@beezee.si (PHP `mail()`), honeypot, največ 1 sporočilo / 30 s z istega IP.
- **Panj** (`panj.php`, samostojno, brez MailerLita): obiskovalcu pošlje potrditveno e-pošto s podpisano povezavo; po kliku shrani naslov v `beezee-panj/clani.csv` (ena raven NAD spletno mapo, torej izven javnega dostopa) in Katji pošlje obvestilo. Skrivni ključ za podpis se ustvari sam v `beezee-panj/.secret`.
- `config.php` ni obvezen. Če ga želiš: kopiraj `config.example.php` → `config.php` (pošiljatelj `contact_from` naj bo naslov na beezee.si, npr. noreply@beezee.si, da pošta ne pristane v spamu).
- Preveri, da PHP na gostovanju lahko pošilja pošto (`mail()`); Neoserv to običajno dovoli za naslove na lastni domeni.
- Pošiljanje sporočil članom: ko bo treba, dodamo preprost skript, ki prebere `clani.csv` in pošlje besedilo (ali uvoz CSV v katero koli orodje).

## Kar še manja (po vrsti)
- [ ] Impresum, zasebnost, piškotki: zamenjaj `[oglate oklepaje]` s pravimi podatki (naslov, matična, davčna, datum)
- [ ] preizkus obeh obrazcev na strežniku (pošta pride? potrditvena povezava dela?)
- [ ] povezave na App Store / Google Play, ko bo Lonc objavljen (kartici zdaj vodita na lonc.app in pausie.app)
- [ ] podstrani projektov (študije primerov) – ko bodo posnetki zaslona in številke
- [ ] analitika: če Plausible, ni treba obvestila o piškotkih; če GA4, je treba dodati soglasje in posodobiti stran Piškotki

## Objava v živo (ko bo potrjeno)
1. v `public_html` **obdrži** obstoječe preusmeritve pausie.si / getpausie.com → pausie.app in lonc.si → lonc.app na vrhu `.htaccess`; pod njimi prilepi vsebino `dist/.htaccess` (brez bloka »Prihaja kmalu«)
2. prenesi vsebino `dist/` v `public_html`, dodaj `config.php`
3. odstrani `noindex` in robots Disallow s testne poddomene oz. jo ugasni
4. Search Console: nov sitemap `https://beezee.si/sitemap.xml`
