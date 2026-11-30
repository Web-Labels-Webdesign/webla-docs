# CMS-Block

> Teil von Eigenschaftslinks – [Siehe Hauptanleitung](./usage.md)

## Übersicht

Mit dem CMS-Block **Slider - Eigenschaften-Verlinkungen** platzieren Sie die Kacheln an beliebiger Stelle in einem Erlebniswelten-Layout für Produkt- oder Kategorieseiten, zum Beispiel direkt unter der Produktbeschreibung oder über dem Produkt-Listing. Der Block hat eigene Einstellungen für Überschrift, Tags und Slider.

Welche Verlinkungen erscheinen, hängt vom Layout-Typ ab:

| Layout-Typ | Angezeigte Verlinkungen |
| --- | --- |
| **Produktseite** | Verlinkungen der Eigenschaften des jeweiligen Produkts. |
| **Listing-Seite** (Kategorie) | Verlinkungen der Eigenschaften aller Produkte, die in der Kategorie angezeigt werden – inklusive Unterkategorien bzw. aller Produkte der dynamischen Produktgruppe. Aktive Filter im Listing ändern die Auswahl nicht. |

In Layouts vom Typ **Shopseite** und **Landingpage** steht der Block nicht zur Verfügung.

## Voraussetzungen

- **Plugin für diesen Verkaufskanal aktivieren** ist in der Plugin-Konfiguration eingeschaltet.
- Das Layout ist vom Typ **Produktseite** oder **Listing-Seite** und dem Produkt bzw. der Kategorie zugewiesen.

Der Block wird unabhängig von **Anzeige als** und **Position** ausgegeben, also auch bei *Anzeige als: Links*. Sie können ihn mehrfach pro Layout verwenden.

## Detaillierte Nutzung

### Block hinzufügen

1. Öffnen Sie **Inhalte → Erlebniswelten** und ein Layout vom Typ **Produktseite** oder **Listing-Seite**.
2. Öffnen Sie in der Seitenleiste die Blöcke und wählen Sie die Kategorie **Commerce**.
3. Ziehen Sie den Block **Slider - Eigenschaften-Verlinkungen** an die gewünschte Stelle.
4. Speichern Sie das Layout und weisen Sie es dem Produkt bzw. der Kategorie zu.

### Element in einem vorhandenen Block ersetzen

1. Klicken Sie im Layout auf das Element eines vorhandenen Blocks.
2. Wählen Sie das Symbol **Element ersetzen**.
3. Wählen Sie **Slider - Eigenschaften-Verlinkungen**.

### Element einstellen

Klicken Sie auf das Element und dann auf das Zahnrad-Symbol (**Element-Einstellungen**).

| Einstellung | Standard | Beschreibung |
| --- | --- | --- |
| **Überschrift anzeigen** | An | Blendet die Überschrift über dem Slider ein oder aus. |
| **Überschrift** | leer | Eigener Text; leer = Standard-Überschrift aus den Textbausteinen. |
| **Nur Verlinkungen mit diesen Tags anzeigen** | leer (alle) | Zeigt nur Verlinkungen mit mindestens einem der gewählten Tags. |
| **Mindestbreite pro Kachel (px)** | 280 | Daraus berechnet der Slider die Anzahl der Kacheln nebeneinander (100–800). |
| **Maximale Bildhöhe (px, 0 = unbegrenzt)** | 300 | Begrenzt die Höhe des Kachelbilds. |
| **Maximale Anzahl Kacheln (0 = alle)** | 12 | Höchstzahl der Kacheln, sortiert nach Priorität und Name. |
| **Navigationspfeile** | Außen | *Außen*, *Innen* oder *Keine*. |
| **Automatisch durchlaufen** | Aus | Der Slider blättert automatisch weiter. |
| **Intervall beim automatischen Durchlaufen (ms)** | 5000 | Nur sichtbar, wenn *Automatisch durchlaufen* aktiv ist. |
| **Animationsdauer (ms)** | 300 | Dauer der Wechsel-Animation. |
| **Abstand zwischen den Kacheln (px)** | 16 | Horizontaler Abstand zwischen den Kacheln. |

Farben, Schriftgrößen und Eckenrundung der Kacheln stellen Sie zentral in der Plugin-Konfiguration unter **Kachel-Design** ein.

## Beispiele

### Beispiel 1: Ratgeber unter der Beschreibung, Pflegehinweise am Cross-Selling

**Ziel**: Ratgeber prominent unter der Beschreibung, Pflegehinweise weiter unten.

**Schritte**:
1. Taggen Sie die Verlinkungen mit „Ratgeber“ bzw. „Pflege“.
2. Plugin-Konfiguration: **Anzeige als** = *Link-Kacheln*, **Position** = *Unter dem Cross Selling*, **Nur Verlinkungen mit diesen Tags anzeigen** = „Pflege“.
3. Platzieren Sie den CMS-Block unter der Produktbeschreibung und wählen Sie dort den Tag „Ratgeber“.

**Ergebnis**: Zwei Slider mit unterschiedlichen Inhalten, ohne doppelte Kacheln.

### Beispiel 2: Nur der CMS-Block

**Ziel**: Kacheln ausschließlich an einer selbst gewählten Stelle.

**Schritte**:
1. Plugin-Konfiguration: **Position** = *Keine automatische Ausgabe (nur CMS-Block)*.
2. Platzieren Sie den CMS-Block an der gewünschten Stelle.

**Ergebnis**: Am Cross-Selling erscheint kein Slider, die Kacheln stehen nur im CMS-Block.

### Beispiel 3: Ratgeber auf der Kategorieseite

**Ziel**: In der Kategorie „T-Shirts“ erscheinen über dem Listing die Materialratgeber.

**Schritte**:
1. Taggen Sie die Materialratgeber mit „Material“.
2. Öffnen Sie das Listing-Seiten-Layout der Kategorie und ziehen Sie den Block über das Produkt-Listing.
3. Wählen Sie im Element den Tag „Material“ und z. B. **Maximale Anzahl Kacheln** = 4.

**Ergebnis**: Über dem Listing erscheinen die Ratgeber zu den Materialien, die bei den Produkten der Kategorie vorkommen, sortiert nach Priorität.

## FAQ

**F: Welche Verlinkungen zeigt der Block auf einer Kategorieseite?**
A: Die Verlinkungen aller Eigenschaften und Eigenschaftsgruppen, die bei den in der Kategorie angezeigten Produkten vorkommen. In großen Kategorien können das viele sein – grenzen Sie die Auswahl über Tags und **Maximale Anzahl Kacheln** ein.

**F: Ändern sich die Kacheln, wenn ein Kunde im Listing filtert?**
A: Nein. Der Block zeigt immer die Verlinkungen zu allen Produkten der Kategorie, unabhängig von aktiven Filtern.

**F: Funktioniert der Block auch auf Shopseiten oder Landingpages?**
A: Nein. Dort gibt es keine Produkte, aus deren Eigenschaften sich Verlinkungen ermitteln lassen. Der Block wird in diesen Layout-Typen daher nicht angeboten.

**F: Warum zeigt der Block im Layout-Editor Beispielbilder?**
A: Im Editor sehen Sie eine Vorschau. Die echten Verlinkungen erscheinen in der Storefront auf den Produkt- bzw. Kategorieseiten.
