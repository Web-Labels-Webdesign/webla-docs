# Nutzungsanleitung

Diese Seite erklärt, wie Sie Tag-Cross-Sellings anlegen und wie sie im Shop erscheinen.

---

## Cross-Selling am Tag anlegen

**Ort**: Einstellungen → Tags

1. Klicken Sie beim gewünschten Tag auf **⋯ → Tag bearbeiten**.
2. Wechseln Sie in den Reiter **Cross-Selling**.
3. Tragen Sie einen **Titel** ein, zum Beispiel „Passendes Zubehör“.
4. Wählen Sie den **Typ** und die Produkte.
5. Klicken Sie auf **Speichern**.

Bei einem neuen Tag ist der Reiter **Cross-Selling** gesperrt. Speichern Sie den Tag zuerst und öffnen Sie ihn danach erneut. Pro Tag ist ein Cross-Selling möglich.

### Dynamische Produktgruppe

Das Plugin zeigt die Produkte der ausgewählten Produktgruppe. Ändert sich deren Inhalt, ändert sich auch das Cross-Selling. Produktgruppen legen Sie in Shopware unter **Kataloge → Dynamische Produktgruppen** an.

### Manuelle Zuweisung

Suchen Sie im Produktfeld nach Produkten oder einzelnen Varianten und wählen Sie sie aus. Ein weiterer Klick auf ein ausgewähltes Produkt entfernt es wieder. Die Reihenfolge ändern Sie in der Tabelle über die Pfeile in der Spalte **Position**.

---

## Tag den Produkten zuweisen

Sie haben zwei Möglichkeiten:

- **Am Produkt**: Tragen Sie den Tag unter **Kataloge → Produkte → [Produkt]** im Bereich **Kategorien und Tags** ein.
- **Am Tag**: Wählen Sie im Reiter **Zuweisungen** mehrere Produkte auf einmal aus.

---

## Anzeige im Shop

Die Tag-Cross-Sellings erscheinen im Cross-Selling-Bereich der Produktseite. Die Darstellung der Produktboxen übernimmt das Plugin aus dem Element **Cross-Selling** Ihres Produktseitenlayouts.

- Hat ein Produkt mehrere Tags, erscheinen alle aktiven Cross-Sellings nacheinander, sortiert nach **Position**.
- Shopware-Tabs stehen vor den Tag-Tabs, solange die [gemeinsame Sortierung](../configuration/settings.md#shopware-und-tag-cross-selling-tabs-gemeinsam-nach-position-sortieren) deaktiviert ist.
- Ein Cross-Selling ohne anzeigbare Produkte wird ausgelassen.
- Es werden nur Produkte angezeigt, die aktiv und im Verkaufskanal sichtbar sind.
- Das gerade angesehene Produkt wird nicht automatisch ausgeblendet. Es erscheint, wenn es zur Produktgruppe oder Liste gehört.

---

## Fehlerbehebung

### Das Cross-Selling erscheint nicht

Prüfen Sie der Reihe nach:

1. Hat das Produkt den Tag?
2. Ist das Cross-Selling am Tag **Aktiv**?
3. Ist eine Produktgruppe ausgewählt, oder sind Produkte zugewiesen?
4. Sind diese Produkte aktiv und im Verkaufskanal sichtbar?
5. Enthält das Layout der Produktseite das Element **Cross-Selling**?

Leeren Sie anschließend den Cache unter **Einstellungen → Caches & Indizes**.

### Der Reiter Cross-Selling lässt sich nicht anklicken

Der Tag wurde noch nicht gespeichert. Speichern Sie ihn und öffnen Sie ihn erneut.

### Der Tab oder Slider hat keine Überschrift

Am Tag fehlt der **Titel**. Tragen Sie ihn im Reiter **Cross-Selling** ein und speichern Sie.

### Die eingestellte Sortierung wird ignoriert

In der Plugin-Konfiguration ist die [zufällige Reihenfolge](../configuration/settings.md#produktreihenfolge-in-den-tag-cross-sellings-randomisieren) aktiv. Deaktivieren Sie sie, damit die Sortierung wieder gilt.

### Die zufällige Reihenfolge ändert sich nicht

Die Produkte werden per JavaScript nachgeladen. Bei Themes mit eigener Darstellung des Tag-Cross-Sellings kann das fehlen. Testen Sie die Produktseite mit dem Shopware-Standard-Theme und wenden Sie sich gegebenenfalls an den Theme-Hersteller.
