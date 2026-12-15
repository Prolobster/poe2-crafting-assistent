# Anleitung: PoE2 Crafting-Assistent

> Diese Anleitung beschreibt die stabile Version auf claude.ai. In der Beta-Version (GitHub Pages) sind die KI-Funktionen nicht verfügbar, alles andere funktioniert gleich.

## Überblick

Der Crafting-Assistent bewertet Items für deinen Build, rechnet Crafting-Chancen aus, baut Trade-Suchen und schreibt Loot-Filter-Regeln. Er läuft komplett im Browser: [App öffnen](https://claude.ai/artifact/LW3s6SDatWdTwJUidu8U1p).

Die App hat sieben Reiter. Arbeite sie beim ersten Mal in dieser Reihenfolge ab:

| Reiter | Wofür | Schritt |
| --- | --- | --- |
| Mein Build | Build einfügen, damit jede Mod als passt, okay oder passt nicht bewertet wird | 1 |
| Analyse & Chat | Item einfügen, selbst zusammenstellen oder einsprechen, Bewertung und Crafting-Tipps lesen, KI-Berater fragen | 2 |
| Vergleich | Gespeicherte Items nebeneinander vergleichen | 3 |
| Ausrüstung | Items pro Slot zuordnen, Resistenz- und Attributlücken sehen, Charms und Flasks planen | 4 |
| Wahrscheinlichkeiten | Chance auf eine gewünschte Mod je Crafting-Methode | 5 |
| Trade & Loot-Filter | Suchlinks für die offizielle Handelsseite, Ingame-Markt-Helfer mit Preisvorschlag und Loot-Filter-Regeln für deinen Build | 6 und 7 |
| Crafting-Wissen | Nachschlagen: 1.0-Änderungen, Orbs, Omen, Essenzen, Knochen, bewährte Crafting-Pfade | 8 |

Oben rechts stellst du die Sprache ein (Deutsch, Englisch, Spanisch, Französisch, vereinfachtes Chinesisch). Es gibt kein Konto und keinen Login. Alles, was du einträgst, speichert die App in deinem Browser. Mit dem Profil-Code (Schritt 1) nimmst du dein Profil auf ein anderes Gerät mit.

Nach einem Update zeigt die App oben einmal kurz, was neu ist. Mit „Verstanden“ verschwindet der Hinweis. Ganz unten auf der Seite öffnet „Was ist neu?“ jederzeit die Liste aller Neuerungen, daneben steht die App-Version.

### KI ist freiwillig

Beim ersten Besuch erklärt ein Fenster, wofür die App KI nutzt. Du wählst „KI nutzen, wenn verfügbar“ oder „Ohne KI weiter“. Oben rechts unter „KI-Einstellungen“ kannst du das jederzeit ändern.

- **Ohne KI** funktionieren Bewertung, Item-Baukasten, Vergleich, Ausrüstung, Charm-Planer, Wahrscheinlichkeiten, Trade-Suche, Markt-Helfer, Loot-Filter und Profil-Code.
- **Mit KI** kommen dazu: Crafting-Berater, Build-Import, Item aus Beschreibung oder Sprache ausfüllen und die Übersetzung des Crafting-Wissens. Die KI läuft über Claude und nur in deiner eigenen Kopie der App. In der geteilten Version bleibt sie aus.

**So schaltest du die KI frei.** Das Fenster zeigt oben, ob die KI in deiner Ansicht verfügbar ist. Wenn nicht:

1. Erzeuge im Reiter „Mein Build“ einen Profil-Code und kopiere ihn.
2. Melde dich bei claude.ai an oder lege kostenlos ein Konto an. Öffne dann den Link zur App erneut.
3. Wähle oben auf der Seite „Make your own“ bzw. „Duplicate“ und bestätige.
4. Füge in deiner Kopie den Profil-Code unter „Mein Build“ ein und lade ihn.
5. Klicke eine KI-Funktion an, zum Beispiel „Item bewerten“, und erlaube die Abfrage von Claude einmal.

Die Kopie geht mit jedem Claude-Konto, auch mit dem kostenlosen. Die KI-Nutzung zählt zu deinem eigenen Claude-Kontingent. Deine Kopie bekommt die wöchentlichen Daten-Updates nicht automatisch. Hol dir bei Bedarf eine neue Kopie und nimm dein Profil per Code mit.

## Schritt 1: Build einrichten (Reiter „Mein Build“)

Ohne eigenen Build bewertet die App alles nach einem voreingestellten Beispiel-Build (Lightning Arrow mit Bogen, nach dem Guide von Fubgun). Richte darum zuerst deinen eigenen Build ein. Beim ersten Start erinnert dich der Rundgang mit „Schritt 0: deinen Build anlegen“ daran.

1. Öffne deinen Build-Guide im Browser, zum Beispiel auf mobalytics. Maxroll, Reddit-Posts oder PoB-Notizen gehen genauso.
2. Markiere dort die ganze Seite mit Strg+A und kopiere sie mit Strg+C. Wichtig ist vor allem der Abschnitt zur Ausrüstung (Equipment).
3. Wechsle in der App zu „Mein Build“, trage oben einen Namen ein und füge den Text mit Strg+V in das Feld „Build-Text“ ein.
4. Klicke „Mit KI auslesen“. Die KI liest daraus, welche Mods pro Slot wichtig sind, und schreibt Build-Notizen und die Uniques rechts daneben.
5. Prüfe unten die „Mod-Prioritäten pro Slot“. Grün heißt passt zum Build, gelb heißt okay zum Mitnehmen. Ein Klick auf einen Mod schaltet grün → gelb → entfernt. So korrigierst du, was die KI falsch verstanden hat.

Die App kann mobalytics nicht selbst öffnen, deshalb der Umweg über Kopieren und Einfügen. Mit „Auf Beispiel-Build zurücksetzen“ kommst du jederzeit zum Beispiel zurück. Das Profil gilt sofort für alle anderen Reiter.

### Build aktualisieren, wenn sich der Guide ändert

Guides wie auf mobalytics ändern sich im Laufe einer Season. So bringst du deinen gespeicherten Build auf den neuen Stand:

1. Unter „Meine Builds“ den Build auswählen und auf „Laden“ klicken, damit er aktiv ist.
2. Die Guide-Seite neu öffnen, mit Strg+A markieren, mit Strg+C kopieren und oben in das Feld „Build-Text“ einfügen.
3. Auf „… aktualisieren“ klicken (der Knopf trägt den Namen des aktiven Builds).

Die KI liest die Prioritäten neu aus. Name und Platz in der Liste bleiben gleich. Danach zeigt die App pro Slot, welche Mods neu dazugekommen sind, welche weggefallen sind und welche jetzt anders gewichtet werden (passt oder okay), dazu geänderte Uniques. Bei den Build-Notizen steht ab dann der Guide-Stand mit Datum. Eigene Anpassungen an den Prioritäten werden dabei überschrieben. Mit „Rückgängig“ (oder Strg+Z) holst du den alten Stand zurück.

„Mit KI auslesen“ legt dagegen immer einen neuen Build an. Gibt es den Namen schon, hängt die App eine Nummer an, damit nichts überschrieben wird.

### Leveling-Begleiter

Im Reiter „Mein Build“ trägst du im Kasten „Leveling-Begleiter“ dein aktuelles Level ein, mit den Knöpfen −5 und +5 geht das schnell. Das Level gehört zum Build und bleibt auch beim Aktualisieren des Guides erhalten.

Die App zeigt dann für jeden Slot die Mods aus deinem Build-Profil: welche auf dem Level schon rollen können, welche Stufe (Tier) höchstens drin ist, ab welchem Item-Level die nächste Stufe kommt und ab wann T1 möglich ist. Grundlage ist, dass gefundene Items etwa das Level des Gebiets haben, in der Kampagne also grob dein eigenes Level. Unter „Item-Level prüfen“ kannst du ein anderes Item-Level eintragen, zum Beispiel 82 für Endgame-Basen. Darüber steht ein kurzer Hinweis, worauf es im jeweiligen Abschnitt ankommt (frühe Akte, Mitte und Ende der Kampagne, frühe Maps, Endgame).

„KI: Was zählt auf diesem Level?“ fasst zusammen, welche Werte für deinen Build jetzt am wichtigsten sind und worauf du beim Aufheben und Craften achten sollst. Die KI bekommt dafür nur die Mods, die auf dem Item-Level wirklich möglich sind. Der KI-Berater im Chat kennt dein Level ebenfalls.

### Mehrere Builds verwalten

Im Kasten „Meine Builds“ stehen alle deine Builds. Jeder importierte oder geänderte Build landet dort automatisch.

1. Wähle einen Build in der Liste und klicke „Laden“. Er wird sofort der aktive Build für alle Reiter.
2. „Aktiven Build speichern“ sichert den aktuellen Stand unter seinem Namen.
3. „Löschen“ entfernt den gewählten Build. Zur Sicherheit musst du ein zweites Mal klicken.

### Profil auf ein anderes Gerät mitnehmen

Dein Profil umfasst Builds, gespeicherte Items, Ausrüstung und Einstellungen. Ein Konto brauchst du dafür nicht.

1. Klicke im Kasten „Profil und Geräte“ auf „Profil-Code erzeugen“ und dann auf „Kopieren“. Alternativ speicherst du ihn mit „Als Datei speichern“.
2. Öffne die App auf dem anderen Gerät, füge den Code in dasselbe Feld ein oder lade die Datei mit „Datei laden“.
3. Klicke „Profil aus Code laden“ und danach „Ersetzen bestätigen“. Das Profil in diesem Browser wird ersetzt und die Seite lädt neu.

Der Code enthält nur Spieldaten. Wer ihn hat, kann dein Profil laden, teile ihn also nur bewusst.

In deiner eigenen Kopie der App siehst du zusätzlich „Im Claude-Konto sichern“. Damit liegt dein Profil im privaten Bereich deines Claude-Kontos, und du holst es auf jedem Gerät mit „Aus Konto laden“ zurück. Der Betreiber der App kann es nicht lesen.

### Ist-Stand eintragen: deine angelegte Ausrüstung

Direkt nach dem Build trägst du einmal ein, was du gerade trägst. Danach vergleicht die App jedes neue Item automatisch damit. Beim ersten Besuch und nach einem Build-Import öffnet sich dafür oben im Reiter „Analyse & Chat“ der geführte Kasten „Erster Start: deine Ausrüstung eintragen“. Er zeigt drei nummerierte Schritte, hakt jeden erledigten Schritt grün ab und hebt den nächsten hervor. Der Knopf zum Speichern leuchtet, sobald ein Item erkannt ist. Folgst du einem anderen Guide als dem voreingestellten, bringt dich der Knopf „Build hinterlegen“ im selben Kasten direkt zum Feld für den Guide-Text. Du startest den Rundgang auch selbst über „Ist-Stand eintragen“ im Reiter „Mein Build“ oder „Geführt eintragen“ im Reiter „Ausrüstung“. Gespeichert wird nur in deinem Browser, ohne Konto.

1. Kopiere im Spiel dein angelegtes Item mit Strg+Alt+C und füge es ein. Alternativ stellst du es unter „Selbst zusammenstellen“ nach, per Dropdown oder per Sprache.
2. Die App erkennt den Slot. Klicke „Als angelegt speichern“.
3. Mach so weiter, bis alle zehn Slots einen grünen Haken haben. Leere Slots überspringst du, mit „Später“ machst du später weiter.

Die Ausrüstung gehört zu deinem Profil und kommt im Profil-Code mit. Der KI-Berater kennt sie ebenfalls und vergleicht in seinen Antworten mit deinem Ist-Stand.

## Schritt 2: Item analysieren (Reiter „Analyse & Chat“)

Hier steckst du ein Item rein und bekommst eine Bewertung, freie Affix-Plätze und konkrete Crafting-Tipps. Es gibt drei Wege.

**Weg A: Item aus dem Spiel einfügen**

1. Fahre im Spiel mit der Maus über das Item und drücke Strg+Alt+C. Das kopiert das Item mit Mod-Namen und Tiers. Strg+C geht auch, liefert aber weniger Details.
2. Klicke in der App auf „Einfügen“ und füge den Text mit Strg+V in das große Feld ein. Englischer und deutscher Client werden erkannt. Items aus dem deutschen Client übersetzt die App intern anhand der Spieldaten ins Englische, damit Stufen, Pools und Crafting-Plan stimmen. Angezeigt werden die Mods weiter so, wie du sie kopiert hast. Ist die App auf Deutsch eingestellt, erscheinen auch alle anderen Mod-Texte (Baukasten, Crafting-Plan, „Was stattdessen?“) auf Deutsch.
3. Die App erkennt den Slot selbst. Stimmt er nicht, wähle ihn unten unter „Slot“ von Hand.

**Weg B: Item selbst zusammenstellen**

Praktisch, wenn du ein Item im Trade gesehen hast oder planen willst, was du craftest.

1. Klicke auf „Selbst zusammenstellen“.
2. Wähle Item-Klasse, Basistyp (zum Beispiel Shortbow oder Dualstring Bow), Item-Level und Seltenheit.
3. Wähle bis zu drei Präfixe und drei Suffixe mit Tier und Werten. Leere Plätze darfst du leer lassen. Die Listen zeigen nur Mods, die diese Basis auf diesem Item-Level wirklich rollen kann.

**Weg C: Item einsprechen oder beschreiben**

Der schnellste Weg, wenn du das Item nicht kopieren kannst, etwa weil du es nur im Markt oder bei einem Freund siehst. Das Feld dafür steht ganz oben unter „Selbst zusammenstellen“.

1. Klicke auf „Sprechen“. Beim ersten Mal fragt der Browser, ob die Seite das Mikrofon nutzen darf.
2. Sag Basis, Item-Level, Seltenheit und die Mods mit Zahlen, zum Beispiel: „Gemini Bow, Item-Level 82, rare, 150 Prozent erhöhter physischer Schaden, plus 3 auf Projektil-Fertigkeiten, 12 Prozent Angriffsgeschwindigkeit“. Deutsch und Englisch gehen beide.
3. Klicke auf „Stopp“. Die KI wählt danach selbst Klasse, Basis, Item-Level und passende Mods aus und sucht für jeden Wert das richtige Tier.
4. Prüfe die Dropdowns darunter. Was die KI nicht zuordnen konnte, steht unter „Nicht übernommen“. Das trägst du von Hand nach.

Schneller Einstieg: Im Modus „Einfügen“ steht der Knopf „Per Sprache beschreiben“. Er schaltet auf „Selbst zusammenstellen“ um und startet die Spracheingabe sofort. Auch im KI-Chat gibt es neben „Senden“ einen Knopf „Sprechen“ für deine Frage. Die eingebaute Spracheingabe funktioniert nur in Chrome, Edge und im Hauptfenster der Claude-Desktop-App, und nur für Nutzer derselben Organisation wie die App. Wo sie fehlt, erklärt ein Klick auf „Sprechen“ die Alternative: ins Textfeld klicken und die Diktierfunktion des Systems nutzen (Windows: Windows-Taste + H, Mac: zweimal Fn, Handy: Mikrofon auf der Tastatur). Danach wie gewohnt „Mit KI ausfüllen“ oder „Senden“.

**Das Ergebnis lesen**

Unter dem Item steht ein Tooltip wie im Spiel. Jede Mod ist farbig markiert: grün passt zum Build, gelb ist okay, grau passt nicht. Dazu kommen eine Punktzahl von 0 bis 100, ein Urteil (behalten, craften oder verkaufen), die freien Präfix- und Suffix-Plätze und die nächsten sinnvollen Crafting-Schritte.

**Vergleich mit deiner Ausrüstung.** Ist für den Slot ein angelegtes Item gespeichert, steht in der Bewertung ein klares Urteil: „Upgrade, lohnt sich“, „Ungefähr gleichwertig“, „Kein Upgrade, lohnt sich nicht“ oder „Upgrade, aber mit Lücke“. Darunter stehen die Gründe: bei Waffen die DPS im Vergleich, die Build-Wertung beider Items, welche passenden Mods dazukommen oder wegfallen, mehr oder weniger Leben und ob dir danach Resistenzen oder Attribute fehlen. Bei Ringen vergleicht die App mit dem schwächeren deiner beiden Ringe. Mit „Anlegen statt bisher“ übernimmst du das neue Item als Ist-Stand.

**Was stattdessen?** Hat ein Item schwache Mods oder freie Plätze, zeigt die Bewertung je Präfix- und Suffix-Seite, welche Mods dein Build-Profil für diesen Slot stattdessen will. Es erscheinen nur Mods, die auf genau dieser Basis rollen können, jeweils mit dem besten Wertebereich, den das Item-Level erlaubt, und dem Item-Level für die höchste Stufe. Ein Beispiel: Auf einem Ring schlägt die App statt Mana-Regeneration Resistenzen oder Zusatzschaden vor, aber kein „+1 auf Projektil-Fertigkeiten“, weil Ringe diesen Mod nicht bekommen können (Amulett, Köcher und Bogen schon). Darunter steht der Weg dahin, zum Beispiel mit Annulment- und Exaltation-Omen. „KI kurz erklären lassen“ liefert eine kurze Begründung, warum die Ziel-Mods deinem Build helfen. „Im Handel nach diesen Mods suchen“ springt mit dem passenden Slot in die Trade-Suche, falls sich ein Ersatz mehr lohnt als Craften.

**Preis prüfen:** Unter „Was stattdessen?“ öffnet der Knopf „Preis prüfen“ eine grobe Einschätzung („eher Händler“, „lohnt sich zu listen“ oder „genauer prüfen“) und eine fertige Suche auf der offiziellen Handelsseite. Die Suche nimmt die gleiche Basis und die gefragtesten Mods des Items, jeweils ab 80 % ihres Werts. Findet sie nichts, lockert „Nichts gefunden? Suche lockern“ in drei Stufen: erst Werte ab 60 %, dann ohne den unwichtigsten Mod, dann ohne die zwei unwichtigsten. Für die Suche musst du auf pathofexile.com eingeloggt sein, die Liga stellst du im Reiter Trade ein.

Live-Preise kann die App nicht abrufen. Kopiere deshalb 3 bis 5 ähnliche Angebote von der Handelsseite in das Feld darunter, oder tippe nur ihre Preise ein, etwa „5 div, 3 div, 4 div“. Die App schlägt daraus einen Preis zum schnellen Verkaufen, einen fairen Preis und einen für Geduldige vor. Mit „KI-Preis schätzen“ vergleicht die KI dein Item Mod für Mod mit den eingefügten Angeboten und nennt eine Preisspanne. Ohne Vergleichsangebote schätzt sie bewusst nicht, weil sie die aktuellen Marktpreise nicht kennt.

**Den KI-Berater fragen**

Rechts ist der Chat. Die drei Knöpfe „Item bewerten“, „Crafting-Plan“ und „Gespeicherte vergleichen“ stellen fertige Fragen. Du kannst auch frei fragen, etwa „Lohnt sich ein Fracturing Orb?“. Der Berater kennt das aktuelle Item, deine gespeicherten Items, deinen Build und die Datenbasis der App. Er antwortet in der eingestellten Sprache, Item- und Orb-Namen bleiben wie im englischen Spiel.

**Speichern**

Mit „Speichern für Vergleich“ legst du das Item ab. Das brauchst du für Schritt 3 und 4. „Leeren“ macht das Feld frei für das nächste Item.

## Schritt 3: Items vergleichen (Reiter „Vergleich“)

Der Vergleich zeigt, welches von zwei oder drei Items besser zu deinem Build passt.

1. Speichere vorher in „Analyse & Chat“ mindestens zwei Items, am besten für denselben Slot.
2. Öffne „Vergleich“ und hake links bis zu drei Items an.
3. Rechts steht das Ergebnis: Punktzahl, passende Mods und freie Plätze je Item. Darunter siehst du die Items als Tooltips nebeneinander.

Wenn du eine Begründung in Worten willst, nutze im Chat den Knopf „Gespeicherte vergleichen“.

## Schritt 4: Ausrüstung, Charms und Flasks (Reiter „Ausrüstung“)

Hier siehst du, ob deine ganze Ausrüstung zusammen die Resistenzen und Attribute erreicht.

**Ausrüstung eintragen**

1. Links steht jeder Slot (Waffe, Nebenhand, Helm, Brust, Handschuhe, Stiefel, Amulett, zwei Ringe, Gürtel). „Waffe“ ist deine Hauptwaffe, egal ob Bogen, Armbrust, Kampfstab, Speer oder Zepter. In die „Nebenhand“ gehören Köcher, Schild oder Fokus. Wähle pro Slot das Item, das gerade in der Analyse steht, oder eines deiner gespeicherten Items.
2. Rechts rechnet die App Feuer-, Kälte-, Blitz- und Chaosresistenz, Leben, Stärke, Geschick, Intelligenz, Bewegungstempo und Geist zusammen.
3. Unter „Ziele“ stellst du ein, was du erreichen willst. Für Resistenzen sind 75 % das Maximum.
4. Unter „Weitere Quellen“ trägst du ein, was nicht auf den Items steht: passiver Baum, Runen in Sockeln, Quest-Belohnungen. Einen Resistenz-Malus trägst du als negative Zahl ein.
5. „Lücken schließen“ sagt dir, was fehlt und welches Item noch einen freien Suffix-Platz dafür hat.

Am genauesten ist es, wenn du die Summe einmal mit dem Charakterfenster im Spiel abgleichst.

**Charm-Planer**

Charms lösen sich selbst aus, zum Beispiel wenn du eingefroren oder vergiftet wirst. Die Zahl der Charm-Slots liest die App vom Gürtel aus. Slots aus einer Rune oder dem Baum trägst du bei „Weitere Slots“ ein, insgesamt sind höchstens 6 möglich. Dann wählst du pro Slot einen Charm. Darunter steht, welche Charms für deinen Build empfohlen sind.

**Flasks**

Trage deine Charakterstufe ein. Die App zeigt die besten Leben- und Mana-Flasks, die du auf dieser Stufe tragen kannst, mit Menge und Dauer.

## Schritt 5: Chancen ausrechnen (Reiter „Wahrscheinlichkeiten“)

### Crafting-Plan für dein Item

Oben auf der Seite wählst du ein Item: das aktuelle aus der Analyse, ein angelegtes, ein gespeichertes oder du fügst eins direkt ein (am besten im Spiel mit Strg+Alt+C kopiert, dann kennt die App Präfix, Suffix und Stufe jedes Mods). Danach wählst du den **Ziel-Mod**. Die Liste enthält nur Mods, die laut Spieldaten auf genau dieser Basis möglich sind, getrennt nach Präfixen, Suffixen, entweihten Mods (Knochen) und Essenz-Mods. ★ heißt passt zu deinem Build, ☆ okay. Mods, die schon drauf sind oder für die das Item-Level nicht reicht, sind markiert. Unter „Gewünschte Stufe“ legst du fest, ob dir jede Stufe reicht oder ob es zum Beispiel mindestens T2 sein soll.

Die App baut daraus einen Plan in der richtigen Reihenfolge:

- **Normales oder magisches Item:** Gibt es eine Essenz für den Mod, kommt sie zuerst (Transmutation, dann Essenz). Sonst Transmutation und Augmentation, dann Regal Orb mit Coronation-Omen für die richtige Seite.
- **Rare mit freiem Platz:** Exalted Orb, wenn nötig mit Sinistral- oder Dextral-Exaltation-Omen. Ist die andere Seite voll, braucht es kein Omen.
- **Rare ohne freien Platz:** Ist der schwächste Mod der mit der niedrigsten Stufe, entfernt Omen of Whittling mit Chaos Orb genau diesen. Sonst Annulment mit Seiten-Omen und danach Exalted Orb, als schnellere Alternative Chaos Orb mit Erasure-Omen. Die App warnt, wenn das Entfernen wahrscheinlich einen guten Mod trifft.
- **Entweihte Mods:** Knochen passend zum Slot, Necromancy-Omen für die Seite, bei Waffen und Schmuck das Omen für den gewünschten Abyss-Lord, dann im Well of Souls wählen.

Zu jedem Schritt stehen Chance und grober Preis in Exalted Orbs. Der Kasten darunter rechnet aus, wie viele Versuche du im Schnitt brauchst und was das ungefähr kostet. Greater und Perfect Exalted Orbs schlägt die App vor, wenn sie sich für deine Wunsch-Stufe lohnen. Alle Chancen sind Schätzungen mit gleich gewichteten Mods, die Preise stammen aus den ersten Ligatagen und schwanken.

### So funktioniert Crafting (für Einsteiger)

Der aufklappbare Kasten erklärt in acht kurzen Abschnitten Seltenheit und Plätze, Präfix und Suffix, Stufen und Item-Level, die wichtigsten Orbs, Omen, Essenzen und Knochen, wie man Chancen liest und ein paar Faustregeln.

### Freier Rechner

Der Rechner darunter ist für Fälle, die der Plan nicht abdeckt. Dort gibst du Pool-Größe und gewünschte Mods selbst ein.

Der Rechner sagt dir, wie oft du eine Crafting-Methode im Schnitt anwenden musst, bis die gewünschte Mod kommt.

1. Wähle die **Methode**: Exalted Orb (fügt eine Mod hinzu), Chaos Orb (tauscht eine Mod), Knochen mit Well of Souls (eine aus drei), perfekte Essenz, Fracturing Orb, oder die neuen 1.0-Wege Forgemark, Burg-Schatzkammer und Runeforging.
2. Wähle die **Seltenheit** (selten mit 3+3 Plätzen oder magisch mit 1+1) und ob Präfix und Suffix offen sind oder nur die gewünschte Seite.
3. Wähle ein **Omen**, falls du eins nutzt. Sinistral zwingt die Mod auf die Präfix-Seite, Dextral auf die Suffix-Seite.
4. Trage ein, wie viele Mods im Pool dieser Seite sind, wie viele davon du haben willst und welcher Anteil hohe Tiers sind. Wie viele Mods eine Basis rollen kann, siehst du im Baukasten unter „Selbst zusammenstellen“ in der Mod-Liste.
5. Trage die Zahl der Versuche ein, die du dir leisten willst.

Rechts stehen die Chance pro Versuch, wie viele Versuche du im Schnitt brauchst und die Chance auf mindestens einen Treffer in deiner Versuchszahl.

Die Zahlen sind Schätzungen. Jede Mod zählt gleich, weil die echten Gewichte nicht veröffentlicht sind und auch poe2db sie nicht aus den Spieldateien lesen kann. Häufige Mods wie Leben und Resistenzen sind in Wahrheit wahrscheinlicher, starke Mods seltener.

## Schritt 6: Kaufen und verkaufen (Reiter „Trade & Loot-Filter“)

Die Trade-Suche in der linken Box baut aus deinem Build einen fertigen Suchlink für die offizielle Handelsseite.

1. Wähle den **Slot**, zum Beispiel Waffe oder Ring.
2. Trage die **Liga** genau so ein, wie sie auf der Handelsseite heißt. Ohne diesen Eintrag landet die Suche in der falschen Liga. Die App merkt sich den Namen.
3. Setze bei Bedarf ein **Mindest-Item-Level**.
4. Die App schlägt die Mods aus deinem Build-Profil mit Mindestwerten vor. Hake an, was du willst, und passe die Werte an.
5. Stelle bei **Mindestens erfüllt** ein, wie viele der angehakten Mods das Item haben muss. Mit 3 von 5 findest du mehr Angebote als mit 5 von 5.
6. Klicke „Auf der Handelsseite öffnen“. Die Suche öffnet sich in einem neuen Tab.

Du musst auf pathofexile.com eingeloggt sein, sonst zeigt die Handelsseite keine Ergebnisse. Öffnet sich die Suche nicht richtig, klicke „Suche als JSON kopieren“ und füge den Text auf der Handelsseite in die Suche ein. Der Link-Aufbau ist noch nicht gegen die 1.0-Handelsseite getestet.

### Ingame-Markt-Helfer

Seit 1.0 kannst du direkt im Spiel handeln: Mit der Taste / öffnet sich in Stadt oder Versteck der Handelsmarkt. Dieser Markt hat keine Schnittstelle nach außen. Die App kann ihn also weder lesen noch steuern. Die Box „Ingame-Markt-Helfer“ unter der Trade-Suche hilft dir trotzdem bei drei Dingen.

**Ein Item bepreisen**

1. Analysiere das Item zuerst im Reiter „Analyse & Chat“.
2. Unter „Preis-Check für das aktuelle Item“ stehen die bis zu drei Mods, die zu deinem Build passen, mit einem etwas gesenkten Mindestwert. Darunter stehen die Mods, die du ausschalten solltest.
3. Im Spiel klickst du mit Shift+Alt auf das Item. Die Schnellsuche öffnet sich mit allen Mods als Filter. Schalte die Mods unter „Ausschalten“ ab und senke die Mindestwerte auf die Werte aus der App.

Mit zu vielen Filtern findest du kaum Vergleichsangebote. Zwei bis drei wichtige Mods reichen.

**Einen Verkaufspreis finden**

1. Schreib die Preise der Vergleichsangebote in das Feld „Verkaufspreis vorschlagen“, zum Beispiel „2 div, 1.5 div, 180 ex“.
2. Trag den Wechselkurs ein: wie viele Exalted und Chaos ein Divine wert ist. Den Kurs liest du im Currency Exchange ab. Ohne Kurs zählt die App nur die Divine-Preise.
3. Die App zeigt drei Preise: schnell verkaufen, fairer Preis und den Preis, wenn du warten kannst. Diesen Preis trägst du im Händler-Tab ein.

**Im Spiel kaufen**

Unter „Kaufen im Ingame-Markt“ stehen die Mods, die du oben in der Trade-Suche angehakt hast, mit Mindestwerten. Der Knopf „Kopieren“ kopiert den Stat-Namen ohne Zahlen. Den fügst du im Markt in das Filterfeld ein und setzt den Mindestwert von Hand.

Angebote aus Händler-Tabs erscheinen auch auf der Handelsseite im Browser. Mit der Trade-Suche oben findest du also dieselben Items.

## Schritt 7: Loot-Filter einrichten (Reiter „Trade & Loot-Filter“, rechte Box)

Der Loot-Filter sorgt dafür, dass gute Basen für deinen Build im Spiel groß und farbig am Boden leuchten. Die App erzeugt dafür Regeln, die du ganz oben in deinen bestehenden Filter einfügst. Sie ersetzen deinen Filter nicht, sie ergänzen ihn.

### Warum ganz oben?

Ein Filter wird von oben nach unten gelesen, und die erste passende Regel gewinnt. Stehen die Regeln der App unten, hat dein normaler Filter das Item meist schon versteckt oder klein angezeigt.

### Was du vorher brauchst

Einen normalen Filter als Grundlage. Empfehlenswert ist NeverSink. Du kannst ihn auf filterblade.xyz einstellen und herunterladen. Die Datei endet auf `.filter`.

Windows legt Filter in diesem Ordner ab: `Dokumente\My Games\Path of Exile 2`. Liegt der Filter noch nicht dort, kopiere ihn hinein.

### Die Einstellungen in der App

| Einstellung | Was sie macht | Empfehlung |
| --- | --- | --- |
| Verteidigung für Rüstungsteile | Welche Art Helme, Brustrüstungen, Handschuhe und Stiefel hervorgehoben werden. Andere Arten bleiben unmarkiert. | Was dein Build nutzt, beim Deadeye Ausweichen |
| Mindest-Item-Level | Ab welchem Item-Level weiße und blaue Basen markiert werden. Rares gelten schon 5 Stufen darunter. | 80 im Endgame, 1 beim Leveln |
| Nur Top-Basen (Stufenabstand) | Nimmt nur Basen, deren Anforderungsstufe höchstens so viele Stufen unter der besten Basis der Klasse liegt. 0 heißt nur die beste Basis. Ändern setzt die Basen-Liste neu. | 12; größer für mehr Auswahl |
| Ab Gebietsstufe | Weiße und blaue Basen werden erst ab dieser Gebietsstufe markiert, damit die Kampagne nicht zugemüllt wird. | 65 für Karten |
| Rare hervorheben | Rares der gewählten Basen bekommen große gelbe Schrift, goldenen Rahmen, Ton und Lichtstrahl. | An |
| Normal/Magic als Crafting-Basis | Weiße und blaue Items der gewählten Basen werden als Crafting-Basis markiert. | An, wenn du selbst craftest |
| Crafting-Währung | Omen, Essenzen, Abyss-Knochen, Fracturing Orb und Forgemark werden auffällig angezeigt. | An |

### Klassen und Basen anpassen

Unter „Klassen und Basen“ steht jede Klasse, also Bogen, Köcher, Helm und so weiter. Vorausgewählt sind die Klassen, für die dein Build passende Mods hat.

1. Mit dem Haken links schaltest du eine ganze Klasse an oder aus.
2. Jede Basis steht als Chip daneben. Ein Klick auf das × entfernt sie.
3. Über „+ Basis hinzufügen“ nimmst du eine weitere Basis dieser Klasse auf.

Die Namen sind englisch, weil der Filter sie im Spiel so erwartet. Das gilt auch, wenn du die App auf Deutsch nutzt.

### Den Filter ins Spiel bringen

1. Stelle alles wie oben ein. Der Filter-Text unten aktualisiert sich sofort.
2. Klicke „Kopieren“. Klappt das nicht, markiert die App den Text, dann drückst du Strg+C.
3. Öffne deine Filter-Datei, etwa NeverSink, mit einem Texteditor wie Notepad.
4. Setze den Cursor ganz an den Anfang der Datei, vor die erste Zeile, und füge mit Strg+V ein.
5. Speichere die Datei.
6. Öffne im Spiel Optionen → Spiel → Item-Filter, wähle deinen Filter aus und lade ihn neu.
7. Erscheint dort eine Fehlermeldung, steht darin die Zeilennummer. Meist ist es ein falscher Basisname. Entferne die Basis in der App und kopiere neu.

### Als eigene Datei speichern

Der Knopf „Als .filter-Datei speichern“ lädt nur die Regeln der App als Datei herunter. Beim ersten Mal fragt Claude, ob die Seite eine Datei speichern darf. Diese Datei allein ist kein vollständiger Filter: Ohne NeverSink darunter zeigt das Spiel alles andere nach seinen Standardregeln. Für den Alltag ist Kopieren und Einfügen in den bestehenden Filter der bessere Weg.

### Nach Änderungen

Wechselst du den Build oder willst andere Basen, stelle die App neu ein, lösche im Filter den alten Block der App und füge den neuen ein. Der Block beginnt mit der Zeile `# ==== PoE2 Crafting-Assistent`. Aktualisierst du NeverSink auf FilterBlade, musst du die Regeln danach erneut oben einfügen.

## Schritt 8: Nachschlagen (Reiter „Crafting-Wissen“)

Dieser Reiter ist das Lexikon der App. Er zeigt, was sich in 1.0 am Crafting geändert hat, und Tabellen zu Orbs, Omen, Essenzen und Abyss-Knochen. Darunter erklärt er, wie Desecration mit Knochen funktioniert, und listet bewährte Crafting-Pfade Schritt für Schritt.

Die Inhalte sind auf Deutsch hinterlegt. In einer anderen Sprache erscheint oben der Knopf „Mit KI übersetzen“. Die Übersetzung bleibt im Browser gespeichert, bis die Datenbasis sich ändert.

Die Datenbasis wird einmal pro Woche geprüft, montags am Abend. Dabei werden Patch Notes, poe2db und Foren durchgesehen, und neue Basistypen und Mods aus Path of Building übernommen. Den Stand der Daten siehst du oben auf der Seite, direkt unter der Überschrift.

## Helfer im Alltag

Diese Funktionen sparen beim Spielen Zeit. Sie funktionieren alle auch ohne KI.

### Item blitzschnell einfügen

Kopiere das Item im Spiel mit Strg+Alt+C. Dann hast du zwei Wege:

1. Drück in der App irgendwo Strg+V, solange kein Eingabefeld aktiv ist. Die App übernimmt das Item sofort, auch wenn du gerade in einem anderen Reiter bist, und springt zur Bewertung.
2. Oder klick auf **Einfügen** über dem Textfeld. In der Web-Version liest der Knopf die Zwischenablage direkt (der Browser fragt einmal um Erlaubnis). Auf claude.ai erlaubt das die Umgebung nicht. Dort markiert der Knopf das Feld, und du drückst Strg+V.

Ein neues Item ersetzt immer das alte, es wird nichts mehr angehängt.

### Rückgängig und Verlauf

Verklickt? Der Knopf **↶ Rückgängig** neben „Leeren“ oder Strg+Z holt den vorherigen Stand zurück. Nach jeder Aktion erscheint außerdem unten kurz ein Hinweis mit eigenem Rückgängig-Knopf. Das geht beim Ersetzen oder Leeren eines Items, beim Löschen gespeicherter Items oder Builds, beim Entfernen von Ausrüstung und bei „Als angelegt speichern“.

Unter dem Item-Feld liegt der **Verlauf** mit deinen letzten 20 bewerteten Items. Ein Klick lädt ein Item wieder. Der Verlauf steckt auch im Profil-Code.

### Items teilen, zum Beispiel in Discord

1. Füge das Item ein oder baue es im Baukasten nach.
2. Klick auf **Teilen**. Die App kopiert einen fertigen Text: Name, Basis, Item-Level, deine Wertung, den Item-Text als Codeblock und einen Link.
3. Füge den Text in Discord ein.

Der Link öffnet das Item in der öffentlichen Web-Version, ganz ohne Anmeldung. Wer die App schon offen hat, kann den Item-Text aus dem Codeblock auch direkt mit Strg+V einfügen.

### Entweihte Mods und Essenz-Mods im Baukasten

Im Baukasten stehen unter den normalen Präfixen und Suffixen zwei eigene Gruppen. „Entweiht (Abyss-Knochen)“ enthält die Mods von Ulaman, Kurgal und Amanamu sowie allgemeine Abyss- und Breach-Mods. „Nur per Essenz“ enthält Mods, die es nur über Essenzen gibt, zum Beispiel +2 auf alle Angriffsfertigkeiten über Perfect Essence of Battle. Pro Item kannst du aus jeder der beiden Gruppen einen Mod wählen.

### Begriffe erklären

Gepunktet unterstrichene Wörter wie Tier, Präfix oder Omen erklären sich, wenn du sie antippst oder mit der Maus darüberfährst. Alle Begriffe stehen zusätzlich im Reiter Crafting-Wissen unter „Begriffe von A bis Z“. Wer das nicht braucht, schaltet es oben mit **Begriffe erklären: aus** ab.

### Am Handy

Auf schmalen Bildschirmen sitzt die Reiterleiste fest am unteren Rand, wie in einer App. Wische sie seitwärts, um alle Reiter zu sehen.

### Feedback geben

Oben rechts öffnet **Feedback** drei vorausgefüllte Formulare im GitHub-Projekt: Fehler melden, Funktion wünschen und Daten veraltet. Auf Wunsch geht das aktuelle Item gleich mit. Du brauchst ein kostenloses GitHub-Konto. Schreib bitte keine persönlichen Daten hinein, denn Issues sind öffentlich.

## Grenzen und häufige Probleme

- **Meine Items sind weg.** Alles liegt im Speicher deines Browsers. Ein anderer Browser, ein anderes Gerät oder gelöschte Website-Daten bedeuten einen leeren Start. Erzeuge deshalb ab und zu einen Profil-Code und heb ihn auf.
- **Die Mod wird nicht erkannt.** Kopiere das Item mit Strg+Alt+C statt Strg+C. Hilft das nicht, stelle das Item im Baukasten nach.
- **Der Chat antwortet nicht.** Der KI-Berater und der Build-Import funktionieren nur, wenn die Seite auf claude.ai geöffnet ist.
- **Die Chancen stimmen nicht mit dem Spiel überein.** Der Rechner nimmt gleiche Gewichte für alle Mods an. Nimm die Zahlen als grobe Orientierung.
- **Die Trade-Suche zeigt nichts.** Prüfe, ob du eingeloggt bist und die Liga genau richtig geschrieben ist. Senke sonst „Mindestens erfüllt“ oder die Mindestwerte.
- **Der Filter meldet einen Fehler.** Lies die Zeilennummer in der Meldung, entferne die betroffene Basis in der App und füge den Block neu ein.
- **Die Sprache ist teils holprig.** Die Übersetzungen der Oberfläche sind von KI. Orb-, Omen- und Itemnamen bleiben bewusst englisch wie im Spielclient. Mod-Texte zeigt die App auf Deutsch, wenn sie auf Deutsch eingestellt ist. Sie stammen aus den Spieldaten. Ein paar seltene Mods ohne deutsche Vorlage bleiben englisch.
- **Die Spracheingabe startet nicht.** Die eingebaute Spracheingabe gibt es nur in Chrome, Edge und im Hauptfenster der Claude-Desktop-App. Sonst nutzt du die Diktierfunktion deines Systems im Textfeld: Windows-Taste + H, am Mac zweimal Fn, am Handy das Mikrofon der Tastatur.
- **Die App zeigt keine Marktpreise.** Der Ingame-Markt hat keine Schnittstelle. Preise siehst du nur im Spiel oder auf der Handelsseite und trägst sie selbst ein.
- **KI-Knöpfe tun nichts oder fehlen.** Berater, Build-Import, KI-Ausfüllen, Übersetzen und Spracheingabe laufen über Claude und nur in deiner eigenen Kopie der App. Wie das geht, steht oben unter „KI ist freiwillig“. Der Rest der App funktioniert auch ohne KI.

## Datenschutz

Der Betreiber der App erhebt und speichert keine personenbezogenen Daten. Es gibt kein Konto, keinen Login und kein Tracking. Den vollständigen Hinweis findest du ganz unten in der App unter „Datenschutz“.

- Builds, Items und Einstellungen liegen nur im Browser.
- Der Profil-Code wird nirgends hochgeladen.
- Die Kontosicherung liegt im privaten Bereich deines Claude-Kontos.
- Texte für die KI-Funktionen gehen an Claude von Anthropic, und zwar nur, wenn du die Funktion anklickst.
- Die Seite läuft auf claude.ai. Dafür gilt die [Datenschutzerklärung von Anthropic](https://www.anthropic.com/legal/privacy).

Die Schriftarten liegen bei der App selbst, sie lädt beim Öffnen nichts von Google Fonts. Cookies gibt es keine, darum auch kein Cookie-Banner. In der Web-Version auf GitHub Pages verarbeitet GitHub beim Aufruf technisch nötige Daten wie die IP-Adresse. Die genauen Hinweise stehen in der App ganz unten unter „Datenschutz und Kontakt“.
