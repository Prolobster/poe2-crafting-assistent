# Mitmachen

Danke, dass du helfen willst! Damit der Crafting-Assistent übersichtlich und verlässlich bleibt, gelten ein paar Regeln.

## Grundsätze

- **Der Maintainer entscheidet.** [@Prolobster](https://github.com/Prolobster) prüft und gibt jede Änderung frei. Auf `main` kann niemand direkt schreiben, alles läuft über Pull Requests.
- **Erst reden, dann bauen.** Für alles, was größer ist als ein Tippfehler oder ein kleiner Bugfix, eröffne bitte zuerst ein Issue. So klären wir vorab, ob die Änderung ins Projekt passt, und niemand arbeitet umsonst.
- **Erkläre was und warum.** Jeder Pull Request muss beschreiben, **was** er ändert und **warum**. Pull Requests ohne Begründung werden nicht gemerged.
- **Freundlich bleiben.** Sachliche Kritik ist willkommen, persönliche Angriffe nicht.

## Fehler melden und Wünsche äußern

Nutze die Vorlagen unter [Issues](../../issues/new/choose):

- **Fehler melden:** Was hast du gemacht, was ist passiert, was hättest du erwartet? Bei Item-Problemen bitte den kopierten Item-Text (Strg+Alt+C) mitschicken.
- **Funktionswunsch:** Welches Problem soll gelöst werden, und für wen?
- **Daten veraltet:** Patch, Orb, Omen, Mod oder Basis, die nicht mehr stimmt, mit Quelle (Patch Notes, poe2db o. Ä.).

## Ablauf für Pull Requests

1. Forke das Repository und lege einen Branch an, z. B. `fix/ring-parser` oder `feature/neue-omen`.
2. Halte die Änderung klein und auf ein Thema beschränkt.
3. Teste lokal (siehe README.de.md, „Lokal starten“): App öffnen, betroffene Reiter durchklicken, Browser-Konsole auf Fehler prüfen.
4. Öffne den Pull Request gegen `main` und fülle die Vorlage vollständig aus.
5. Der Maintainer prüft, stellt ggf. Rückfragen und merged. Danach ist die Änderung automatisch in der Beta.

## Hinweise zum Code

- **Kein Build-Schritt.** Die App ist eine statische Seite in `app/`. Bitte keine Frameworks oder Bundler einführen, ohne das vorher im Issue zu klären.
- **Keine externen Abhängigkeiten zur Laufzeit**, außer den bereits genutzten Schriften.
- **Texte übersetzen:** Neue UI-Texte gehören in `app/i18n.js` als Zeile `[de, en, es, fr, zh]`. Im Code werden sie mit `T('deutscher Text')` aufgerufen. Fehlt dir eine Sprache, lass den Eintrag leer und schreib es in den Pull Request.
- **Crafting-Datenbasis:** Die Daten stehen im JSON-Block `<script type="application/json" id="db">` in `app/index.html`. Gib bei Datenänderungen immer eine Quelle an und erhöhe `meta.version`.
- **mods.json** nicht von Hand bearbeiten, sondern mit `tools/conv.py` aus Path of Building neu erzeugen.
- **KI-Funktionen** nutzen `window.claude` und dürfen ohne diese Schnittstelle nicht abstürzen. Alles außer KI muss auch in der Beta funktionieren.
- **Datenschutz:** Keine Tracker, keine Analytics, keine Übertragung von Nutzerdaten an Dritte.

## Lizenz

Mit deinem Beitrag stimmst du zu, dass er unter der Lizenz dieses Projekts (siehe `LICENSE`) veröffentlicht wird.
