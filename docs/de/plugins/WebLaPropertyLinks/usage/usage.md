# Nutzungsanleitung

Diese Anleitung beschreibt alle Funktionen von Eigenschaftslinks.

---

## Inhaltsverzeichnis

- [Verlinkungen anlegen](#verlinkungen-anlegen)
- [Verlinkungen zuweisen](#verlinkungen-zuweisen)
- [Mehrere Verlinkungen und Priorität](#mehrere-verlinkungen-und-priorität)
- [Tags: Verlinkungen gruppieren](#tags-verlinkungen-gruppieren)
- [Mehrsprachigkeit](#mehrsprachigkeit)
- [Admin-Bereich Funktionen](#admin-bereich-funktionen)
- [Storefront Funktionen](#storefront-funktionen)
- [Fehlerbehebung](#fehlerbehebung)

---

## Verlinkungen anlegen

### Was sie bewirkt

Eine Verlinkung beschreibt das Ziel und den Inhalt, der zu einer Eigenschaft angezeigt wird: eine URL, ein Bild und Texte für die Kachel. Eine Verlinkung lässt sich beliebig vielen Eigenschaften zuweisen.

### So verwenden Sie sie

1. Öffnen Sie **Kataloge → Verlinkungen für Eigenschaften**.
2. Klicken Sie auf **Neue Verlinkung anlegen**.
3. Füllen Sie die Felder aus:

| Feld | Bedeutung |
| --- | --- |
| **Name** | Interner Name, erscheint nicht in der Storefront. Pflicht nur in der Standardsprache; in anderen Sprachen wird er übernommen, solange Sie keinen eigenen Namen eintragen. |
| **Link (URL)** | Ziel der Verlinkung, z. B. `/ratgeber/materialien/` oder `https://…`. |
| **Link öffnen in** | *Automatisch* (eigene Seiten im gleichen Tab, externe in einem neuen Tab), *Gleicher Tab* oder *Neuer Tab*. |
| **rel-Attribute** | Optional `nofollow`, `sponsored`, `ugc`. Bei einem neuen Tab wird `noopener` automatisch ergänzt. |
| **Aktiv** | Nur aktive Verlinkungen erscheinen in der Storefront. |
| **Priorität** | Ganze Zahl, Standard 0, höher = wichtiger. Siehe [Mehrere Verlinkungen und Priorität](#mehrere-verlinkungen-und-priorität). |
| **Bild** | Bild der Kachel. |
| **Titel** | Optionale Überschrift der Kachel. |
| **Beschreibung** | Text der Kachel (Texteditor). |
| **Link-Text** | Optional, z. B. „Mehr erfahren“. Erscheint in der Kachel als Textlink mit Pfeil unter der Beschreibung. |
| **Verkaufskanäle** | Die Verlinkung erscheint nur in den gewählten Verkaufskanälen. Ohne Auswahl wird sie nirgends angezeigt. |
| **Tags** | Optional, zum Filtern und zum Gruppieren der Ausgabe. |

4. Klicken Sie auf **Speichern**.

### Tipps & Best Practices

- Vergeben Sie sprechende Namen wie „Ratgeber Baumwolle“, damit Sie die Verlinkung bei der Zuweisung leicht finden.
- Über den Pfeil am Button **Speichern** wählen Sie **Speichern und duplizieren**, um ähnliche Verlinkungen schnell anzulegen. Die Kopie übernimmt Inhalte aller Sprachen, Bild, Link-Einstellungen, Priorität, Verkaufskanäle und Tags, aber keine Zuweisungen zu Eigenschaften.

---

## Verlinkungen zuweisen

### Was sie bewirkt

Erst die Zuweisung bestimmt, bei welchen Produkten eine Verlinkung erscheint: bei allen Produkten, die die zugewiesene Eigenschaft bzw. Ausprägung haben.

### So verwenden Sie sie

1. Öffnen Sie **Kataloge → Eigenschaften** und wählen Sie eine Eigenschaftsgruppe, z. B. „Material“.
2. **Für die ganze Gruppe**: Wählen Sie in der Karte **Eigenschaften-Verlinkungen für Gruppe** im Feld **Verlinkungen** eine oder mehrere Verlinkungen und klicken Sie auf **Speichern**.
3. **Für eine Ausprägung**: Öffnen Sie im Bereich der Ausprägungen eine Ausprägung (z. B. „Baumwolle“) zum Bearbeiten, wählen Sie im Feld **Verlinkungen** die gewünschten Verlinkungen und klicken Sie auf **Übernehmen**.

> Die Zuweisung an der Gruppe wird mit **Speichern** der Eigenschaft gespeichert, die Zuweisung an einer Ausprägung mit **Übernehmen** im Dialog. Bei einer neu angelegten Eigenschaft werden beide erst mit **Speichern** übernommen. **Abbrechen** verwirft die Änderung.

### Tipps & Best Practices

- Gruppen-Zuweisungen eignen sich für allgemeine Ratgeber („Alles zu Materialien“), Ausprägungs-Zuweisungen für konkrete Inhalte („Pflege von Baumwolle“).
- Die Zuweisung gilt für die aktuell gewählte Sprache. Prüfen Sie oben rechts die Sprachauswahl, bevor Sie zuweisen.
- Die Karte **Aktuell zugewiesen zu** auf der Detailseite einer Verlinkung zeigt, welchen Eigenschaften und Ausprägungen sie zugewiesen ist.

---

## Mehrere Verlinkungen und Priorität

Einer Eigenschaft oder Ausprägung können Sie mehrere Verlinkungen zuweisen:

- **Kacheln**: Alle zugewiesenen Verlinkungen erscheinen, sortiert nach **Priorität** (höchste zuerst) und bei gleicher Priorität nach Name.
- **Links in der Eigenschaftstabelle**: Pro Eigenschaft bzw. Ausprägung wird nur die Verlinkung mit der höchsten Priorität verlinkt.

Die Priorität bestimmt auch, welche Kacheln bei einer begrenzten **Maximalen Anzahl Kacheln** angezeigt werden.

---

## Tags: Verlinkungen gruppieren

Mit Tags legen Sie fest, welche Verlinkungen wo erscheinen:

1. Vergeben Sie in den Verlinkungen Tags, z. B. „Ratgeber“ und „Pflege“.
2. Wählen Sie in der Plugin-Konfiguration unter **Nur Verlinkungen mit diesen Tags anzeigen** die Tags für die automatische Ausgabe.
3. Wählen Sie in jedem CMS-Block eine eigene Tag-Auswahl.

Leer bedeutet jeweils: alle Verlinkungen des Produkts.

---

## Mehrsprachigkeit

- **Name, Titel, Beschreibung und Link-Text** pflegen Sie pro Sprache über die Sprachauswahl oben rechts auf der Detailseite. Fehlt eine Übersetzung, wird der Text der Standardsprache verwendet.
- **Zuweisungen** gelten pro Sprache. So kann eine deutsche Storefront auf einen anderen Ratgeber verweisen als die englische.
- **URL, Link-Ziel, rel-Attribute, Priorität, Bild, Verkaufskanäle und Tags** gelten für alle Sprachen.

---

## Admin-Bereich Funktionen

### Übersicht der Verlinkungen

**Ort**: Kataloge → Verlinkungen für Eigenschaften

**Zweck**: Alle Verlinkungen auf einen Blick, mit Spalten für Aktiv-Status, Priorität, Tags und Verkaufskanäle.

**Verwendung**:
1. Filtern Sie über die Seitenleiste nach Aktiv-Status, Tags und Verkaufskanälen.
2. Ändern Sie **Aktiv** und **Priorität** direkt in der Liste (Doppelklick auf die Zeile).
3. Über das Kontextmenü (**…**) einer Zeile bearbeiten, duplizieren oder löschen Sie eine Verlinkung.

### Plugin-Konfiguration

**Ort**: Erweiterungen → Meine Erweiterungen → Eigenschaftslinks → Konfigurieren

**Zweck**: Darstellung, Position, Überschrift, Tags, Slider und Design der Kacheln festlegen. Alle Einstellungen: [Konfigurationseinstellungen](../configuration/settings.md).

### CMS-Block in Erlebniswelten

**Ort**: Inhalte → Erlebniswelten → Layout vom Typ *Produktseite* oder *Listing-Seite*

**Zweck**: Kacheln an beliebiger Stelle der Produkt- oder Kategorieseite platzieren. Details: [CMS-Block](cms-block.md).

---

## Storefront Funktionen

### Links in der Eigenschaftstabelle

**Wo sie erscheint**: Produktdetailseite, Tabelle der Eigenschaften (bei **Anzeige als: Links**).

**Was Kunden sehen**: Eigenschaftsnamen bzw. Ausprägungen mit hinterlegter Verlinkung sind als Link hervorgehoben und führen zur Zielseite.

### Kachel-Slider

**Wo sie erscheint**: über oder unter dem Cross-Selling (bei **Anzeige als: Link-Kacheln**) sowie überall, wo ein CMS-Block platziert ist.

**Was Kunden sehen**: Kacheln mit Bild, Titel, Beschreibung und optionalem Link-Text. Die ganze Kachel ist klickbar, sofern eine URL hinterlegt ist. Alle Kacheln eines Sliders sind gleich hoch.

**Anpassungsmöglichkeiten**: Kachelgröße, Anzahl und Slider-Verhalten in der Plugin-Konfiguration (Cross-Selling) bzw. im CMS-Block; Farben, Schriftgrößen und Eckenrundung im **Kachel-Design**.

---

## Fehlerbehebung

### Die Verlinkung erscheint nicht in der Storefront

**Symptom**: Weder Link noch Kachel sind auf der Produktseite zu sehen.

**Ursache**: Meist ist eine der Voraussetzungen nicht erfüllt.

**Lösung**: Prüfen Sie der Reihe nach:
1. **Plugin für diesen Verkaufskanal aktivieren** ist eingeschaltet.
2. Die Verlinkung ist **Aktiv** und dem richtigen **Verkaufskanal** zugewiesen.
3. Die Verlinkung ist der Eigenschaft bzw. Ausprägung **in der Sprache der Storefront** zugewiesen.
4. Das Produkt hat diese Eigenschaft.
5. Eine **Tag-Auswahl** in Konfiguration oder CMS-Block schließt die Verlinkung nicht aus.
6. Leeren Sie den Cache unter **Einstellungen → System → Caches & Indizes**.

### Es erscheinen zwei Slider

**Symptom**: Kacheln erscheinen am Cross-Selling und zusätzlich im CMS-Block.

**Ursache**: Der CMS-Block wird unabhängig von der Position am Cross-Selling ausgegeben.

**Lösung**: Stellen Sie **Position** auf **Keine automatische Ausgabe (nur CMS-Block)** oder grenzen Sie beide Ausgaben über Tags voneinander ab.

### In der Tabelle wird die falsche Verlinkung verwendet

**Symptom**: Bei mehreren Verlinkungen führt der Link zum falschen Ziel.

**Ursache**: In der Tabelle wird nur die Verlinkung mit der höchsten Priorität verwendet.

**Lösung**: Erhöhen Sie die **Priorität** der gewünschten Verlinkung.

---

## Verwandte Dokumentation

- [CMS-Block](cms-block.md)
- [Konfigurationseinstellungen](../configuration/settings.md)
- [Anleitungen](../how-to.md)
