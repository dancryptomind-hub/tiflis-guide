# Tiflis Insider – Übergabe für Claude Code

Statische Website auf GitHub Pages (Repo dancryptomind-hub/tiflis-guide). Live: https://dancryptomind-hub.github.io/tiflis-guide/
Marke: „Tiflis Insider“. Rechtlicher Anbieter steht nur im Impressum (FreedomByDan LLC). Den Namen FreedomByDan sonst nirgends verwenden. Projekt strikt getrennt von Geld Kompass und anderen Projekten.

## Veröffentlichen
- GitHub Pages liest den Branch `gh-pages`. Nach jeder Änderung beide pushen: `main` und `main:gh-pages`.
- Vorher immer den neuesten Stand holen (`git pull`), weil mehrere Sitzungen am Repo arbeiten.
- Kein Build-Schritt, `.nojekyll` ist gesetzt. Reines HTML/CSS/JS.

## Dateien
- `stil.css` – Design-System für alle Seiten (Farben, Schriften, Komponenten wie .knopf, .produkt, .detail, .zweispalt, .cta, .tp-box).
- `index.html` – Startseite. `shop.html` – alle Produkte (Anker #komplett, #guide, #touren, #einzeltouren, #gratis).
- `gratis.html` + `downloads/tiflis-erste-stunde.pdf` – Gratis-PDF (Spickzettel). Anmeldeformular für einen eigenen Tiflis-Newsletter folgt.
- `danke.html` (nach dem Kauf) und `downloads.html` (Downloads wiederfinden) – sprechen mit der Supabase-Funktion `tiflis-shop`.
- `kasse.js` – schaltet die Kaufknöpfe zwischen Payhip und Stripe um (`var KASSE`).
- Artikel: tiflis.html, tiflis-flughafen-in-die-stadt.html, ist-tiflis-sicher.html, tiflis-kosten.html, georgisches-essen.html, beste-reisezeit-georgien.html, digitale-nomaden-tiflis.html, tiflis-in-3-tagen.html, tiflis-georgien-touren.html.
- `tiflis-karte.html` – interaktive Karte mit 405 Orten (eigener Auftrag, siehe unten).
- `impressum.html`, `datenschutz.html` – Rechtstexte.
- `bilder/` – Produkt- und Fotobilder. `pins/` – Pinterest-Grafiken.
- `sitemap.xml`, `robots.txt`, `manifest.webmanifest`, Icons.

## Nicht anfassen (oder nur 1:1 übernehmen)
- **Partnerlinks** (alles mit `tpk.lv`, Kennzeichnung „Anzeige“/„Partner-Link“, `rel="sponsored"`): Adressen exakt so lassen.
- **Kaufknöpfe**: `href` (Payhip) und `data-stripe` (buy.stripe.com) sowie `data-preis` / `data-preis-stripe` auf jedem Knopf unverändert übernehmen, auch wenn sich das Design ändert. `kasse.js` muss auf jeder Seite mit Kaufknöpfen eingebunden bleiben.
- **Download-Freigabe**: In `danke.html` und `downloads.html` die Variable `FN` (Supabase-Funktion) und die Abläufe (`/download?session_id=…`, POST `/access`) unverändert lassen. Der Rückweg von Stripe geht auf `danke.html?session_id=…` – Dateiname nicht ändern.
- **Karte** `tiflis-karte.html`: hat einen eigenen Auftrag (Navigation, Design). `CONFIG.AFFILIATE` und alle 405 Orte bleiben erhalten.
- **Impressum/Datenschutz**: Anschrift und Anbieter bleiben. Neue Dienste (z. B. Newsletter, Routenberechnung) im Datenschutz ergänzen, nichts streichen.
- **Gratis-PDF-Inhalt**: Darf nichts aus den Bezahlprodukten enthalten.

## Sicherheit
- Jede Seite hat im `<head>` einen Block `<!-- sicherheit -->…<!-- /sicherheit -->` (Browser-Sicherheitsregeln, Referrer, `klickschutz.js`). Nicht von Hand ändern: nach neuen Seiten oder neuen externen Diensten `python3 scripts/sicherheit.py .` laufen lassen und Dienste dort eintragen (z. B. neuer Newsletter-Anbieter, neue Funktion).
- Keine Schlüssel oder Tokens ins Repo. `.github/workflows/codeql.yml` prüft das JavaScript automatisch.

## Regeln
- Deutsch, Preise in Euro mit Komma. Stripe-Preise enden auf ,95.
- Keine Inhalte aus den Bezahl-PDFs öffentlich auf die Seite stellen.
- Nach Änderungen kurz im Browser prüfen (Handy-Breite), dann beide Branches pushen.
