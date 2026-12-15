# PoE2 Crafting-Assistent

[English](README.md) | **Deutsch**

Ein Crafting-Assistent für **Path of Exile 2 (Version 1.0)**, der komplett im Browser läuft. Items per Strg+Alt+C einfügen, gegen den eigenen Build bewerten lassen, Crafting-Chancen ausrechnen, Trade-Suchen bauen und Loot-Filter-Regeln erzeugen.

## Versionen

| Version | Wo | KI-Funktionen |
|---|---|---|
| **Stabil** | [claude.ai-App](https://claude.ai/artifact/LW3s6SDatWdTwJUidu8U1p) | Ja (über Claude) |
| **Beta** | [GitHub Pages](https://prolobster.github.io/poe2-crafting-assistent/) | Nein |

Die **Beta** wird bei jeder freigegebenen Änderung auf `main` automatisch neu veröffentlicht. Was sich dort bewährt, wird danach in die stabile Version übernommen.

## Funktionen

- **Mein Build:** Build-Guide (z. B. von mobalytics) einfügen, daraus entsteht ein Profil, welche Mods pro Slot passen.
- **Analyse:** Item einfügen, per Dropdown zusammenstellen oder einsprechen. Jede Mod wird als passt, okay oder passt nicht markiert, mit Punktzahl, freien Affix-Plätzen und Crafting-Tipps.
- **Vergleich und Ausrüstung:** Items nebeneinander, Resistenz- und Attributsummen, Charm-Planer, Flasks. Neue Items werden direkt mit dem angelegten Item verglichen.
- **Wahrscheinlichkeiten:** Chance auf eine gewünschte Mod je Crafting-Methode (Exalted, Chaos, Essenzen, Knochen, Omen, 1.0-Methoden).
- **Trade und Loot-Filter:** Suchlinks für die offizielle Handelsseite, Helfer für den Ingame-Markt, Filter-Regeln zum Einfügen über NeverSink.
- **Crafting-Wissen:** 1.0-Änderungen, Orbs, Omen, Essenzen, Abyss-Knochen und bewährte Crafting-Pfade.
- **Sprachen:** Deutsch, Englisch, Spanisch, Französisch, vereinfachtes Chinesisch.

Ausführlich: [Anleitung](docs/ANLEITUNG.md).

## Datenschutz

Kein Konto, kein Login, kein Tracking. Builds, Items und Einstellungen liegen nur im Speicher des Browsers (`localStorage`). Mit dem Profil-Code lässt sich ein Profil auf ein anderes Gerät mitnehmen.

Keine Cookies, keine Analytics, keine Verbindungen zu Drittanbietern beim Laden: die Schriften (Cinzel, Inter, SIL Open Font License) liegen in `app/fonts/`. Die vollständigen Hinweise stehen in der App unten unter „Datenschutz und Kontakt“; sie zeigen je nach Version (claude.ai oder GitHub Pages) den passenden Hosting-Abschnitt.

## Aufbau des Repositorys

```
app/            Die App (statische Seite, kein Build-Schritt)
  index.html    Oberfläche, Logik und Crafting-Datenbasis (JSON-Block id="db")
  i18n.js       UI-Texte in allen Sprachen, Schlüssel = deutscher Text
  mods.json     Basistypen und Mod-Pools je Item-Klasse
  thumb.jpg     Vorschaubild
tools/          Konverter, der mods.json aus Path of Building erzeugt
docs/           Anleitung für Spieler
```

### Lokal starten

```bash
cd app
python3 -m http.server 8000
# dann http://localhost:8000 öffnen
```

Die Seite muss über einen Webserver laufen, weil `mods.json` per `fetch` geladen wird.

### mods.json neu erzeugen

`mods.json` stammt aus den Daten von [Path of Building PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) (`src/Data`). Der Konverter liest die Lua-Dateien nur als Text:

```bash
python3 tools/conv.py <PathOfBuilding-PoE2>/src/Data app/mods.json
```

## Mitmachen

Beiträge sind willkommen. Bitte zuerst [CONTRIBUTING.md](CONTRIBUTING.md) lesen. Kurz gesagt: Fehler und Wünsche als Issue melden, Änderungen als Pull Request mit Begründung einreichen. Nichts geht auf `main`, bevor der Maintainer es freigegeben hat.

## Roadmap

- [ ] Vorschläge aus der Beta in die stabile Version übernehmen
- [ ] Trade-Suche gegen die 1.0-Handelsseite testen
- [ ] Preis-Check mit Live-Angeboten: Angebote über einen eigenen Server von der Handelsseite holen, statt sie einzufügen
- [ ] **Eigene Website mit KI-Anbindung** (später). Geplant sind drei Optionen, zwischen denen Spieler wählen können:
  1. **Browser-Modell:** ein kostenloses KI-Modell, das lokal im Browser des Spielers läuft. Kein Schlüssel, kein Server, reicht für einfache Aufgaben.
  2. **Eigener API-Schlüssel:** Spieler tragen ihren eigenen Schlüssel (z. B. Anthropic oder Google) ein und zahlen ihre Nutzung selbst. Der Schlüssel bleibt im Browser.
  3. **Server-Proxy:** Anfragen laufen über einen Server mit dem Schlüssel des Betreibers, mit Tageslimit pro Nutzer und Missbrauchsschutz, finanziert über freiwillige Spenden. Ist das Budget leer, greift Option 1.

## Hinweise

Dies ist ein Fan-Projekt und steht in keiner Verbindung zu Grinding Gear Games. Path of Exile ist eine Marke von Grinding Gear Games. Mod- und Basisdaten stammen aus Path of Building PoE2 (MIT-Lizenz). Deutsche Mod-Texte und Trade-Stat-IDs stammen aus Exiled-Exchange-2 (MIT-Lizenz), siehe [docs/THIRD_PARTY.md](docs/THIRD_PARTY.md). Die Crafting-Wahrscheinlichkeiten sind Schätzungen, da die echten Mod-Gewichte nicht veröffentlicht sind.

## Lizenz

Siehe [LICENSE](LICENSE).

Maintainer: [@Prolobster](https://github.com/Prolobster)
