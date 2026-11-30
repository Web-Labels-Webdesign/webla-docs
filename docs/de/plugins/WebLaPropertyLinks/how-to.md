# Anleitungen

Schritt-für-Schritt-Workflows für häufige Aufgaben mit Eigenschaftslinks.

---

## Wie das Plugin funktioniert

```
Verlinkung anlegen → einer Eigenschaft/Ausprägung zuweisen → erscheint bei allen Produkten mit dieser Eigenschaft
```

**Beispielablauf**:
1. Sie legen die Verlinkung „Ratgeber Baumwolle“ an und weisen sie der Ausprägung „Baumwolle“ zu.
2. Ein Kunde öffnet ein Produkt mit dem Material „Baumwolle“.
3. In der Eigenschaftstabelle ist „Baumwolle“ verlinkt bzw. es erscheint eine Kachel mit dem Ratgeber.

---

## Häufige Workflows

### Anleitung: Eine Ausprägung mit einem Ratgeber verlinken

**Ziel**: „Baumwolle“ in der Eigenschaftstabelle führt zum Baumwoll-Ratgeber.

**Zeitaufwand**: ca. 5 Minuten

**Voraussetzungen**:
- Der Ratgeber ist als Seite, Blogbeitrag oder Kategorie im Shop vorhanden.
- **Plugin für diesen Verkaufskanal aktivieren** ist eingeschaltet, **Anzeige als** = *Links*.

**Schritte**:

1. **Verlinkung anlegen**
   - Navigieren zu: `Kataloge → Verlinkungen für Eigenschaften → Neue Verlinkung anlegen`
   - **Name** „Ratgeber Baumwolle“, **Link (URL)** z. B. `/ratgeber/baumwolle/`, **Aktiv** einschalten
   - Unter **Verkaufskanäle** Ihren Shop wählen und **Speichern**

2. **Zuweisen**
   - Navigieren zu: `Kataloge → Eigenschaften → Material`
   - Die Ausprägung „Baumwolle“ bearbeiten, im Feld **Verlinkungen** „Ratgeber Baumwolle“ wählen und **Übernehmen** klicken

3. **Prüfen**
   - Ein Produkt mit Material „Baumwolle“ in der Storefront öffnen

**Ergebnis**: In der Eigenschaftstabelle ist „Baumwolle“ als Link hervorgehoben.

**Fehlerbehebung**: Erscheint kein Link, prüfen Sie Verkaufskanal, Sprache der Zuweisung und Cache (siehe [Fehlerbehebung](usage/usage.md#fehlerbehebung)).

---

### Anleitung: Ratgeber als Kacheln über dem Cross-Selling zeigen

**Ziel**: Passende Ratgeber als Kacheln mit Bild auf der Produktseite.

**Zeitaufwand**: ca. 10 Minuten

**Voraussetzungen**:
- Verlinkungen mit **Bild**, **Titel** und **Beschreibung** sind angelegt und zugewiesen.

**Schritte**:

1. **Darstellung umstellen**
   - Navigieren zu: `Erweiterungen → Meine Erweiterungen → Eigenschaftslinks → Konfigurieren`
   - **Anzeige als** = *Link-Kacheln*, **Position** = *Über dem Cross Selling*

2. **Überschrift festlegen**
   - Im Feld **Überschrift der Kacheln am Cross-Selling** über das Globus-Symbol den Text je Sprache eintragen

3. **Slider anpassen** (optional)
   - Unter **Kachel-Slider am Cross-Selling** z. B. **Maximale Anzahl Kacheln** = 4 setzen

4. **Speichern**

**Ergebnis**: Über dem Cross-Selling erscheint ein Slider mit den Kacheln, sortiert nach Priorität.

---

### Anleitung: Kacheln per Erlebniswelt unter der Beschreibung platzieren

**Ziel**: Die Kacheln stehen direkt unter der Produktbeschreibung statt am Cross-Selling.

**Zeitaufwand**: ca. 10 Minuten

**Schritte**:

1. **Automatische Ausgabe abschalten**
   - `Erweiterungen → Meine Erweiterungen → Eigenschaftslinks → Konfigurieren`
   - **Position** = *Keine automatische Ausgabe (nur CMS-Block)*

2. **Block platzieren**
   - `Inhalte → Erlebniswelten`, Produktseiten-Layout öffnen
   - Block **Slider - Eigenschaften-Verlinkungen** (Kategorie **Commerce**) unter die Beschreibung ziehen
   - In den **Element-Einstellungen** Überschrift, Tags und Slider-Optionen festlegen

3. **Layout zuweisen und speichern**

**Ergebnis**: Die Kacheln erscheinen nur an der gewählten Stelle. Details: [CMS-Block](usage/cms-block.md).

---

### Anleitung: Unterschiedliche Ziele je Sprache

**Ziel**: Die deutsche Storefront verlinkt auf den deutschen, die englische auf den englischen Ratgeber.

**Schritte**:

1. Zwei Verlinkungen anlegen (je eine mit der deutschen und der englischen URL).
2. Unter `Kataloge → Eigenschaften` die Sprache oben rechts auf *Deutsch* stellen und die deutsche Verlinkung zuweisen.
3. Sprache auf *English* umstellen und die englische Verlinkung zuweisen.

**Ergebnis**: Jede Storefront-Sprache zeigt ihre eigene Verlinkung.

---

## Schnellreferenz

| Aufgabe | Wichtige Schritte | Erforderliche Einstellungen |
| --- | --- | --- |
| Link in der Tabelle | Verlinkung anlegen, Ausprägung zuweisen | Aktivieren, Anzeige als: Links |
| Kacheln am Cross-Selling | Verlinkungen mit Bild/Text, zuweisen | Anzeige als: Link-Kacheln, Position |
| Kacheln per CMS-Block | Block im Produktseiten-Layout platzieren | Aktivieren; optional Position: nur CMS-Block |
| Inhalte trennen | Tags vergeben | Tag-Auswahl in Konfiguration und Block |
| Reihenfolge steuern | Priorität setzen | – |

---

## Best Practices

1. **Verkaufskanal nicht vergessen**: Ohne zugewiesenen Verkaufskanal erscheint eine Verlinkung nirgends.
2. **Bilder im Querformat verwenden**: Die Kachel zeigt Bilder im Format 16:10; Motive in der Bildmitte bleiben bei Beschnitt sichtbar.
3. **Priorität bewusst setzen**: Bei mehreren Verlinkungen an einer Eigenschaft entscheidet sie über den Link in der Tabelle und die Reihenfolge der Kacheln.

## Was Sie vermeiden sollten

- Zuweisungen in der falschen Admin-Sprache – sie gelten nur für diese Sprache.
- Kacheln am Cross-Selling und im CMS-Block mit denselben Inhalten – nutzen Sie Tags oder *Keine automatische Ausgabe*, um doppelte Kacheln zu vermeiden.
