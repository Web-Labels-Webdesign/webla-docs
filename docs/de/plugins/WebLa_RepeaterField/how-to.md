# How-To-Leitfaden

Dieser Leitfaden zeigt Schritt-für-Schritt-Abläufe für die häufigsten Aufgaben mit dem
Wiederholungsfeld.

---

## So funktioniert das Plugin

```
Wiederholungsfeld mit Unterfeldern anlegen → Einträge pflegen → in Erlebniswelt ausgeben
```

1. Sie definieren ein Zusatzfeld vom Typ **Wiederholungsfeld** und legen fest, aus welchen
   Unterfeldern ein Eintrag besteht.
2. Redakteure pflegen in der jeweiligen Entität (z. B. Produkt) beliebig viele Einträge.
3. Das Erlebniswelten-Element **Wiederholungsfeld-Box** gibt die Einträge in der
   Storefront aus.

---

## Häufige Abläufe

### Ablauf: Wiederholungsfeld anlegen

**Ziel**: Ein Zusatzfeld anlegen, das mehrere Einträge mit gleicher Struktur aufnimmt.

**Schritte**:

1. **Zusatzfeld-Set öffnen**
   - Navigieren zu: `Einstellungen → Zusatzfelder`
   - Ein bestehendes Set öffnen oder ein neues anlegen und einer Entität zuweisen
     (z. B. Produkte).
2. **Zusatzfeld anlegen**
   - **Neues Zusatzfeld** klicken und als Typ **Wiederholungsfeld** wählen.
3. **Unterfelder hinzufügen**
   - Unter **Unterfelder** auf **Unterfeld hinzufügen** klicken.
   - **Technischer Name** (z. B. `title`), **Feldtyp**, **Bezeichnung** und optional
     **Platzhalter** und **Pflichtfeld** festlegen.
   - Für jedes weitere Feld wiederholen.
4. **Grenzen festlegen** *(optional)*
   - **Mindestanzahl** und **Maximalanzahl** an Einträgen eintragen
     (leere Maximalanzahl = unbegrenzt).
5. Zusatzfeld speichern.

**Ergebnis**: Das Wiederholungsfeld erscheint in der zugewiesenen Entität im Reiter mit
den Zusatzfeldern.

> **Tipp**: Wählen Sie sprechende technische Namen wie `title`, `image`, `url` oder
> `date`. Die Wiederholungsfeld-Box erkennt daran automatisch, wie ein Feld dargestellt
> werden soll (siehe [Automatische Erkennung](#automatische-erkennung-der-felder)).

---

### Ablauf: Einträge pflegen

**Ziel**: Inhalte in ein Wiederholungsfeld eintragen.

**Schritte**:

1. Die Entität öffnen, z. B. `Kataloge → Produkte → [Produkt]`.
2. Im Reiter mit den Zusatzfeldern zum Wiederholungsfeld scrollen.
3. **Eintrag hinzufügen** klicken und die Unterfelder ausfüllen.
4. Einträge bei Bedarf über die Aktionen sortieren, auf-/zuklappen oder entfernen.
5. Speichern.

**Ergebnis**: Die Einträge sind gespeichert und können in der Storefront ausgegeben
werden.

---

### Ablauf: Einträge übersetzen

**Ziel**: Ein Wiederholungsfeld in mehreren Sprachen pflegen.

**Voraussetzung**: Das Zusatzfeld-Set ist als **übersetzbar** markiert.

**Schritte**:

1. Einträge zuerst in der **Standardsprache** anlegen und speichern.
2. Oben in der Administration die Sprache wechseln.
3. Die Texte der Einträge übersetzen und speichern.

**Ergebnis**: Jede Sprache zeigt ihre eigenen Inhalte. Sprachen ohne Übersetzung zeigen
die Einträge der Standardsprache.

> **Hinweis**: Solange ein Wiederholungsfeld in der Standardsprache noch keine Einträge
> hat, ist es in allen anderen Sprachen gesperrt. Ein Hinweis erklärt dann, dass die
> Einträge zuerst in der Standardsprache angelegt werden müssen. Das verhindert Daten, die
> nur in einer Übersetzung existieren und in der Storefront keinen Fallback hätten.

Wenn Sie in der Standardsprache Einträge hinzufügen, entfernen oder umsortieren, wird die
Struktur nur in Sprachen angepasst, die bereits eigene Inhalte haben. Noch nicht
übersetzte Sprachen bleiben unverändert und nutzen weiterhin den Fallback.

---

### Ablauf: Einträge in einer Erlebniswelt ausgeben

**Ziel**: Die Einträge eines Wiederholungsfelds auf einer Produkt-, Kategorie- oder
Landingpage anzeigen.

**Schritte**:

1. **Layout öffnen**
   - Navigieren zu: `Inhalte → Erlebniswelten` und das gewünschte Layout öffnen.
2. **Block einfügen**
   - In der Blockauswahl die Kategorie **Zusatzfelder** wählen und den Block
     **Wiederholungsfeld-Box** in den Bereich ziehen.
3. **Reiter „Inhalt“**
   - Das **Wiederholungsfeld** auswählen. Die Vorschau zeigt die Daten des oben gewählten
     Demo-Produkts bzw. der Demo-Kategorie, ansonsten Beispieldaten.
4. **Reiter „Darstellung“**
   - Unter **Darstellung der Einträge** eine Darstellung wählen. **Automatisch** übernimmt
     die empfohlene Darstellung.
   - **Anzeigemodus** (Raster, Liste, Slider, Laufband) und die Anzahl sichtbarer Einträge
     pro Gerät festlegen.
5. **Reiter „Felder“** *(optional)*
   - Pro Unterfeld **Darstellen als**, **Anzeigen**, **Bezeichnung anzeigen** und die
     Reihenfolge anpassen. **Automatisch erkennen** setzt alle Feldeinstellungen zurück.
6. Layout speichern und ggf. der Seite zuweisen.

**Ergebnis**: Die Storefront zeigt die Einträge der jeweiligen Seite in der gewählten
Darstellung.

---

### Ablauf: Logo-Laufband für Partner oder Marken

**Ziel**: Logos endlos von einer Seite zur anderen laufen lassen, jeweils mit Link.

**Schritte**:

1. Ein Wiederholungsfeld mit den Unterfeldern `logo` (Medien), `name` (Text) und
   `url` (Text) anlegen und Einträge pflegen.
2. In der Erlebniswelt eine **Wiederholungsfeld-Box** einfügen und das Feld auswählen.
3. Im Reiter **Darstellung** den **Anzeigemodus** **Laufband** wählen.
4. **Logo-Darstellung** aktivieren, optional **Logos in Graustufen, farbig bei
   Mauskontakt**.
5. **Geschwindigkeit**, **Laufrichtung** und **Bei Mauskontakt anhalten** einstellen.
6. Im Reiter **Felder** beim Link-Feld die **Link-Darstellung** auf **Ganzer Eintrag
   klickbar** stellen und das Feld `name` ausblenden.

**Ergebnis**: Ein Logoband ohne Rahmen mit einheitlicher Bildhöhe. Der ausgeblendete
Name dient weiterhin als barrierefreie Bezeichnung des Links. Besucher mit aktivierter
Einstellung „Bewegung reduzieren“ sehen eine statische, horizontal scrollbare Reihe.

---

### Ablauf: FAQ als Akkordeon

**Ziel**: Fragen und Antworten aufklappbar darstellen.

**Schritte**:

1. Ein Wiederholungsfeld mit den Unterfeldern `question` (Text) und `answer`
   (Text-Editor) anlegen. Optional ein Schalter `open`, um einzelne Einträge bereits
   geöffnet anzuzeigen.
2. In der Erlebniswelt eine **Wiederholungsfeld-Box** einfügen.
3. Im Reiter **Darstellung** die Darstellung **Akkordeon** wählen (wird bei dieser
   Feldkombination automatisch empfohlen).

**Ergebnis**: Ein FAQ-Akkordeon, das ohne JavaScript funktioniert.

---

## Darstellungen

| Darstellung | Empfohlen bei | Anordnung |
| --- | --- | --- |
| Karte | Bild + Titel oder Text | Raster, Liste, Slider, Laufband |
| Teaser | (manuell) Bild als Hintergrund, Text darüber | Raster, Liste, Slider, Laufband |
| Tabelle | 4+ kurze Werte, kein Bild und kein langer Text | – |
| Zeitleiste | Datum + Titel | – |
| Akkordeon | Titel + formatierter Text (FAQ) | – |
| Feldliste | alle anderen Fälle, alle Felder mit Bezeichnung | Raster, Liste, Slider, Laufband |

### Slider-Optionen

- **Sichtbare Einträge** für Desktop, Tablet und Mobil
- **Pfeil-Navigation** und **Punkt-Navigation** getrennt schaltbar
- **Automatisch weiterblättern** mit einstellbarem **Wechselintervall (ms)**; pausiert,
  solange die Maus über dem Slider ist

---

## Automatische Erkennung der Felder

Die Wiederholungsfeld-Box leitet die Rolle jedes Unterfelds aus Feldtyp und technischem
Namen ab. Im Reiter **Felder** lässt sich jede Rolle über **Darstellen als** ändern.

| Unterfeld | Erkannte Rolle | Ausgabe in der Storefront |
| --- | --- | --- |
| erstes Medienfeld | Hauptbild | Bild oben im Eintrag, Seitenverhältnis einstellbar |
| Text mit Namen wie `title`, `headline`, `name`, `question` | Überschrift | Überschrift des Eintrags |
| Text mit Namen wie `subtitle`, `subline`, `kicker` | Unterzeile | |
| Text mit Namen wie `link`, `url`, `href` | Link / Button | Button, Textlink oder ganzer Eintrag klickbar |
| Text-Editor | Formatierter Text | formatierter Text |
| Farbauswahl | Akzentfarbe | Rahmen, Badge, Markierung des Eintrags |
| Auswahl | Badge | übersetzte Bezeichnung der Option |
| Datum | Datum | lokalisiertes Datum, Format einstellbar |
| Zahl | Zahl | |
| Schalter/Checkbox mit Namen wie `active`, `visible` | Nur Einträge mit „Ja“ anzeigen | Einträge mit „Nein“ werden ausgeblendet |
| Schalter/Checkbox mit Namen wie `open`, `expanded` | Im Akkordeon geöffnet | Eintrag ist im Akkordeon geöffnet |
| sonstiger Schalter/Checkbox | Ja/Nein-Symbol | ✓ / ✗ |
| Entität | Verknüpfung | Produkt/Kategorie als Link mit Namen |

Externe Links öffnen standardmäßig in einem neuen Tab (**In neuem Tab öffnen →
Automatisch**).

---

## Fehlerbehebung

### Wiederholungsfeld ist in einer Sprache gesperrt

Das Feld hat in der Standardsprache noch keine Einträge. Wechseln Sie in die
Standardsprache, legen Sie die Einträge an und speichern Sie. Danach lässt sich das Feld
in allen Sprachen bearbeiten.

### Die Wiederholungsfeld-Box zeigt nichts an

- Prüfen Sie, ob die Seite (Produkt, Kategorie …) Einträge in diesem Wiederholungsfeld hat.
- Prüfen Sie, ob ein Unterfeld als **Nur Einträge mit „Ja“ anzeigen** erkannt wurde und
  die Einträge dort deaktiviert sind.
- Leeren Sie nach Änderungen ggf. den Cache.

### Hinweis „Diese Unterfelder existieren nicht mehr“

Ein Unterfeld wurde nach dem Einrichten der Box im Zusatzfeld entfernt oder umbenannt.
Die Einstellung wird ignoriert. Mit **Automatisch erkennen** im Reiter **Felder** werden
die Feldeinstellungen neu aufgebaut.

### Ein Link wird nicht ausgegeben

Aus Sicherheitsgründen werden nur Links mit `http://`, `https://`, `mailto:`, `tel:`,
`/` oder `#` ausgegeben.
