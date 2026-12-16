# Feldzuordnung und Varianten

> Teil des Plytix Connectors. [Zur Nutzungsanleitung](./usage.md)

## Übersicht

In Plytix vergeben Sie für jedes Attribut im Channel eine Ausgabe-Bezeichnung, zum Beispiel `Product Title` oder `Price (€)`. Genau diese Bezeichnungen stehen im Feed. Das Plugin kann deshalb nicht wissen, wie Ihre Felder heißen, und Sie legen es an zwei Stellen fest:

- Die Karte **Feldzuordnung** auf der Channel-Seite enthält die Felder, die jedes Produkt braucht: SKU, SKU des Hauptprodukts, SKUs der Varianten, Name und Preis.
- Die [Zuordnungsseite](#die-zuordnungsseite) enthält alles andere: Beschreibung, Bilder, Kategorien und die übrigen Produktfelder, Variantenoptionen, Eigenschaften, Zusatzfelder und Übersetzungen. Sie öffnen sie mit **Feed-Bezeichnungen zuordnen** im Abschnitt **Weitere Felder** der Karte.

**Ort**: Kataloge → Plytix Connector → Channel öffnen → Karte **Feldzuordnung**

Die Standardwerte in der Karte sind die Bezeichnungen, die Plytix für die Felder verwendet, die jeder Channel-Export hat. Unter jedem Feld zeigt ein Hinweis den Standard an. **Zuordnung auf Standard zurücksetzen** stellt die Standardwerte dieser fünf Felder wieder her; die Zuordnungsseite bleibt, wie sie ist. Die Änderung wird erst mit **Speichern** übernommen.

## Regeln

**Bezeichnungen aus der Liste wählen.** Jedes Feld bietet die Bezeichnungen des letzten Synchronisationslaufs an, eine entfernte Bezeichnung lässt sich also wieder auswählen. Vor dem ersten Lauf oder für eine Bezeichnung, die noch kein Lauf gefunden hat, tippen Sie sie ein. Groß- und Kleinschreibung, Leerzeichen und Sonderzeichen müssen genau so eingetragen werden wie in Plytix. Benennen Sie in Plytix eine Ausgabe-Bezeichnung um, müssen Sie die Zuordnung anpassen.

**Mehrere Bezeichnungen: die erste mit Wert gewinnt.** In der Karte **Feldzuordnung** können Sie pro Feld mehrere Bezeichnungen wählen. Das Plugin nimmt die erste, die beim jeweiligen Produkt einen Wert hat. Beim Namen ist der Standard `Product Title, Label`: Hat ein Produkt keinen Product Title, wird das Label verwendet. Auf der Zuordnungsseite nimmt jedes Feld eine Bezeichnung auf, außer **Kategorien** (siehe [Kategorien](#kategorien)). Vorhandene Listen, etwa der Standard `Main Image, Thumbnail` für **Vorschaubild**, bleiben erhalten und erscheinen als eine Zeile mit beiden Bezeichnungen. Eine neue Liste lässt sich dort nicht anlegen: Wählen Sie das Feld in einer anderen Zeile, ist die Liste weg.

**Nicht zugeordnet: Shopware-Daten bleiben unberührt.** Ist ein Feld in der Karte leer oder verwendet es keine Zeile der Zuordnungsseite, schreibt das Plugin es nie. Was Sie in Shopware eintragen, bleibt erhalten. Das gilt für **Name**, **Preis**, **Beschreibung**, **Kurzbeschreibung**, **EAN / GTIN**, **Aktiv (Status)**, **Maximale Bestellmenge**, **Hersteller**, **Kategorien**, **Cross-Selling**, die Eigenschaften und für jedes Textfeld jeder Übersetzung einzeln. Bei den Bildern darf weder **Vorschaubild** noch **Bilder** zugeordnet sein. Ist eins davon zugeordnet, verwaltet das Plugin die Bilder.

Dabei gibt es Grenzen:

- **SKU (Produktnummer)** darf nicht leer sein.
- Shopware braucht für ein neues Produkt einen Namen und einen Preis. Ist **Name** oder **Preis** leer, aktualisiert das Plugin vorhandene Produkte weiter, neue Produkte scheitern aber mit `PRODUCT_WRITE_FAILED`.
- **Variantenoptionen** verwaltet das Plugin immer.

**Zugeordnet, aber ohne Wert: Der Wert wird geleert.** Ist ein Feld zugeordnet und hat ein Produkt im Feed keinen Wert dafür, leert das Plugin das Feld in Shopware, denn Plytix ist die Quelle. Ausnahmen: Ein fehlender Status bedeutet aktiv, ein Hauptprodukt ohne Name wird samt Varianten übersprungen (`MAPPING_NAME_MISSING`), ebenso ein Hauptprodukt ohne Preis (`MAPPING_PRICE_MISSING`), sofern **Fehlende Preise als 0 importieren** nicht eingeschaltet ist. Bei einer Variante heißt ein leerer Wert, dass sie den Wert ihres Hauptprodukts erbt.

## Die Felder auf der Channel-Seite

| Feld in der Administration | Standard | Ziel in Shopware | Hinweise |
| --- | --- | --- | --- |
| SKU (Produktnummer) | `SKU` | Produktnummer | Erkennungsmerkmal. Vorhandene Shopware-Produkte mit gleicher Produktnummer werden übernommen statt doppelt angelegt. |
| SKU des Hauptprodukts | `Variant of` | Hauptprodukt einer Variante | Maßgeblich für die Variantenstruktur. |
| SKUs der Varianten | `Variants` | nur zur Kontrolle | Widersprüche zu „Variant of“ werden als Warnung gemeldet. |
| Name | `Product Title`, `Label` | Name | Pflicht für Hauptprodukte. |
| Preis | `Price (€)` | Preis | Siehe unten. |

### Preise

Der Preis muss eine einfache Zahl mit Punkt als Dezimaltrenner sein, also `29.99` oder `30`. Werte wie `29,99`, `1.299,00` oder `29.99 €` werden abgelehnt (`MAPPING_PRICE_INVALID`).

Ein Hauptprodukt ohne Preis wird samt Varianten übersprungen (`MAPPING_PRICE_MISSING`). Ist [Fehlende Preise als 0 importieren](../configuration/settings.md#fehlende-preise-als-0-importieren) eingeschaltet, wird es stattdessen mit dem Preis 0 importiert.

Jeder Lauf ersetzt den Preis eines geänderten Produkts komplett. Preise in weiteren Währungen, die Sie in Shopware von Hand ergänzt haben, gehen dabei verloren. In welcher Währung die Feed-Preise stehen und ob es Brutto- oder Nettopreise sind, stellen Sie im Channel ein.

## Felder mit Standard auf der Zuordnungsseite

Diese Produktfelder ordnen Sie auf der [Zuordnungsseite](#produktfelder) zu. Ein neuer Channel beginnt mit den Bezeichnungen unten. Steht eine Bezeichnung nicht in Ihrem Feed, zeigt ihre Zeile **Nicht im letzten Synchronisationslauf**. Eine Zeile mit mehreren Bezeichnungen, etwa `Main Image, Thumbnail`, zeigt ihn nur, wenn keine ihrer Bezeichnungen in Ihrem Feed steht.

| Produktfeld | Standard | Ziel in Shopware | Hinweise |
| --- | --- | --- | --- |
| Beschreibung | `Long Description` | Beschreibung | Zeilenumbrüche bleiben als Zeilenumbrüche erhalten. |
| Kurzbeschreibung | `Short Description` | Zusatzfeld „Kurzbeschreibung“ im Set „Plytix“ | Siehe unten. |
| EAN / GTIN | `GTIN` | EAN | |
| Hersteller | `Brand` | Hersteller | Wird über den Namen gefunden oder neu angelegt. |
| Kategorien | `Categories` | Kategorien | Siehe unten. |
| Vorschaubild | `Main Image`, `Thumbnail` | Vorschaubild | Ist immer auch Teil der Galerie. |
| Bilder | `Assets` | Bildergalerie | Werden im Hintergrund heruntergeladen. |
| Aktiv (Status) | `Status` | Aktiv | Siehe [Aktiv (Status)](#aktiv-status). |
| Maximale Bestellmenge | `Maximum Order Quantity` | Maximale Bestellmenge | Muss eine ganze Zahl größer 0 sein. |
| Cross-Selling | `Cross-sell` | Cross-Selling | Werte im Format `SKU#Menge`, die Menge wird ignoriert. Benannte Gruppen in einem Text werden ebenfalls gelesen, mit einstellbaren Trennzeichen, siehe [Cross-Selling](#cross-selling). |

### Kurzbeschreibung

Shopware hat kein eigenes Feld für eine Kurzbeschreibung. Das Plugin legt deshalb ein übersetzbares Zusatzfeld an: Set „Plytix“, Feld „Kurzbeschreibung“. Sie sehen es am Produkt bei den Zusatzfeldern. Im Storefront erscheint es nicht von selbst, Ihr Theme muss es ausgeben.

### Kategorien

Ein Kategoriewert ist ein Pfad mit `>` zwischen den Ebenen, etwa `Website Taxonomy>Clothing>T-Shirts`. Ein Wert kann mehrere Pfade enthalten, getrennt durch `;`, etwa `Pflanzen & Gräser > Kugeln & mehr; Deko > Vasen`. Das funktioniert mit jeder Bezeichnung, die Sie **Kategorien** zuordnen, auch mit einem eigenen Text-Attribut.

Anders als die übrigen Felder nimmt **Kategorien** mehrere Bezeichnungen auf, jede in einer eigenen Zeile der Zuordnungsseite, etwa ein Attribut mit der Hauptkategorie und ein Listen-Attribut mit weiteren Kategorien. Ein Produkt erhält die Pfade aller dieser Bezeichnungen. Das gilt auch für eine vor Version 1.2.0 gespeicherte Liste von Bezeichnungen, von der bisher nur die erste mit Wert galt.

Welche Pfade importiert werden, hängt von der [Kategorie-Wurzel im Feed](../configuration/settings.md#kategorie-wurzel-im-feed) ab. Beginnt keiner der Pfade eines Produkts mit dieser Wurzel, erhält das Produkt keine Kategorie, und der Lauf meldet `CATEGORY_OUTSIDE_ROOT`.

### Bilder

Bilder lädt das Plugin im Hintergrund über die Warteschlange `low_priority`. Jede Bild-URL wird nur einmal heruntergeladen und dann bei allen Produkten wiederverwendet, die sie enthalten. Die Bilder landen in der Medienverwaltung in einem Ordner „Plytix“ unterhalb des Ordners für Produktmedien und nutzen dessen Thumbnail-Größen. Eine Datei darf höchstens 50 MB groß sein.

Bis die Downloads fertig sind, kann ein Produkt ohne oder mit unvollständiger Galerie im Shop stehen. Bei 184 Bildern hat das in unseren Tests etwa anderthalb Minuten gedauert.

#### Dateinamen der Bilder

Standardmäßig behält ein Bild den Dateinamen aus seiner URL, ergänzt um einen kurzen Code. Auf der Zuordnungsseite hat die Zeile mit dem Produktfeld **Bilder** zusätzlich eine **Vorlage für Bild-Dateinamen**, zum Beispiel `{sku}_{name}_{number}`, und ein **Trennzeichen** (Bindestrich, Unterstrich oder keins). Bilder heißen dann etwa `tsh-11470-w_t-shirt-blau_1`, was der Bildersuche hilft.

| Variable | Wert |
| --- | --- |
| `{parent_sku}` | SKU des Hauptprodukts; leer bei Hauptprodukten und Produkten ohne Varianten. Bei drei Ebenen ist das die oberste Ebene. |
| `{main_sku}` | SKU des Hauptprodukts wie `{parent_sku}`; Hauptprodukte und Produkte ohne Varianten nutzen ihre eigene SKU, die Variable ist also nie leer. |
| `{sku}` | SKU des Produkts, in dessen Galerie das Bild liegt. |
| `{name}` | Name des Produkts in der Basissprache; eine Variante ohne eigenen Namen nutzt den ihres Hauptprodukts. |
| `{number}` | Nummer des Bildes im Produkt: 1 ist das Titelbild, die übrigen Bilder folgen in der Reihenfolge der Galerie. |
| `{property:Farbe}` | Werte einer Variantenoption oder Eigenschaft, hier der Gruppe „Farbe“. Schreiben Sie die Gruppe so, wie sie auf der Zuordnungsseite heißt (die Eigenschaftsgruppe in Shopware); Groß- und Kleinschreibung zählt nicht. Bis zu drei pro Vorlage. Die Werte stammen aus Plytix; mehrere Werte einer Eigenschaft werden verbunden, etwa `cotton-polyester`. Eine Variante ohne eigene Eigenschaften nutzt die ihres Hauptprodukts; Hauptprodukte haben keine Variantenoption, dort entfällt dieser Teil. |

- Namen sind kleingeschrieben, Umlaute werden umschrieben (`ö` wird `oe`). Zeichen, die in Dateinamen nicht erlaubt sind, werden zum Trennzeichen, das auch die Wörter des Namens verbindet.
- Eine Variable ohne Wert entfällt samt ihrem Trennzeichen. Ein Name beginnt deshalb nie mit einem Trennzeichen und enthält nie zwei hintereinander.
- Sie können festen Text ergänzen, etwa `shop-{sku}-{number}`. Die Vorlage braucht mindestens eine Variable.
- Jedes Bild wird nur einmal heruntergeladen und gehört dem ersten Produkt, das es benennt. Andere Produkte mit demselben Bild benennen es nicht um, damit sein Name nicht hin und her wechselt. Verwendet sein Produkt es nicht mehr, etwa weil das Bild aus dessen Galerie entfernt, das Produkt gelöscht oder seine SKU aus dem Feed verschwunden ist, übernimmt es das nächste geänderte Produkt, das das Bild hat.
- Hat bereits eine andere Datei in der Medienverwaltung den Namen, wird ein kurzer Code angehängt.
- Ein Bild wird umbenannt, sobald sich sein Name ändern würde: Nachdem Sie die Vorlage gesetzt oder geändert haben, schreibt der nächste Lauf alle Produkte des Channels neu und benennt ihre Bilder um; danach, wenn sich in Plytix der Name oder die SKU eines Produkts ändert oder seine Bilder umsortiert werden, was die Nummer ändert. Ein Lauf, in dem der Name gleich bleibt, benennt nichts um.
- Eine neue SKU in Plytix legt in Shopware ein neues Produkt an. Es übernimmt die gemeinsamen Bilder, sobald das alte Produkt nicht mehr im Feed ist.
- Das Umbenennen ändert die Bild-URLs. Verweise auf die alten URLs außerhalb des Shops, etwa in einem Google-Shopping-Feed, funktionieren erst wieder, wenn dieser Feed aktualisiert ist. Gecachte Produktseiten aktualisiert Shopware selbst, Kategorieseiten nicht: Leeren Sie nach dem Umbenennen den Cache unter **Einstellungen > System > Caches & Indizes**, sonst zeigen Listings defekte Bilder, bis ihr Cache abläuft.
- Leeren Sie die Vorlage, werden neue Bilder nicht mehr benannt; umbenannte Bilder behalten ihre Namen.

### Cross-Selling

Das Plugin schreibt Cross-Selling erst, wenn alle Produkte eines Laufs angelegt sind. Pro Produkt entsteht ein Cross-Selling vom Typ Produktliste mit dem Namen aus den [Import-Einstellungen](../configuration/settings.md#name-des-cross-sellings). Hat das Produkt schon ein Cross-Selling dieses Namens, das Sie in Shopware angelegt haben, nutzt das Plugin stattdessen dieses, wie es die Einstellung [Vorhandenes Cross-Selling mit gleichem Namen](../configuration/settings.md#vorhandenes-cross-selling-mit-gleichem-namen) festlegt. Andere Cross-Sellings, die Sie selbst anlegen, bleiben unberührt.

Das Feld darf auch benannte Gruppen in einem Text enthalten, etwa `Kunden kaufen auch:1151,1361,1021||Als Ergänzung empfehlen:1141`. Jede Gruppe wird ein eigenes Cross-Selling mit ihrem Namen, in der Reihenfolge des Feeds. SKUs ohne Namen, etwa die Plytix-Liste oder eine einfache Kommaliste, bilden die Gruppe mit dem Namen aus der Einstellung.

Die Zeile mit dem Produktfeld **Cross-Selling** hat drei Trennzeichen. Das Plugin errät sie nicht, sondern teilt jeden Text mit den hier eingestellten Trennzeichen:

- **Trennzeichen zwischen Gruppen**, Standard `||`: teilt den Text in Gruppen.
- **Trennzeichen nach der Bezeichnung**, Standard `:`: teilt jede Gruppe an der ersten Stelle in Name und SKUs.
- **Trennzeichen zwischen SKUs**, Standard `,`: teilt die SKUs einer Gruppe.

Nutzt der Feed ein anderes Trennzeichen, etwa `Kunden kaufen auch:1151,1361|Zubehör:1141`, stellen Sie es hier ein. Sonst wird der ganze Text als eine Gruppe gelesen, und die SKUs um das unbekannte Trennzeichen werden als `CROSS_SELLING_TARGET_UNKNOWN` gemeldet. Leerzeichen um ein Trennzeichen werden ignoriert, ein Leerzeichen allein kann also kein Trennzeichen sein; ein leeres Feld nutzt den Standard. Die Trennzeichen müssen sich unterscheiden, und keines darf ein anderes enthalten. Eine SKU, die eines der Trennzeichen enthält, wird aufgeteilt. Eine Plytix-Liste aus `SKU#Menge`-Werten funktioniert weiter, solange kein Trennzeichen `#` ist oder in ihren SKUs vorkommt. Ein geändertes Trennzeichen wirkt beim nächsten Lauf, auch wenn sich der Feed nicht geändert hat. Ein Name mit mehr als 255 Zeichen wird mit seiner Gruppe übersprungen und als `MAPPING_FIELD_INVALID` gemeldet. Fehlt eine Gruppe im Feed, wird ihr Cross-Selling beim nächsten Lauf gelöscht.

Ziele müssen von demselben Channel importiert sein. Andere werden mit `CROSS_SELLING_TARGET_UNKNOWN` übersprungen. Verweist ein Eintrag auf eine Zwischenstufe einer dreistufigen Hierarchie, zeigt das Cross-Selling auf das zugehörige Hauptprodukt, weil Zwischenstufen in Shopware nicht existieren.

## Die Zuordnungsseite

Alles außer den fünf Feldern der Karte **Feldzuordnung** ordnen Sie auf einer eigenen Seite zu, weil ein Feed oft 40 Bezeichnungen und mehr hat. Die Seite trägt den Titel **Feldzuordnung** mit dem Namen des Channels und listet die Bezeichnungen auf, die der letzte Synchronisationslauf in Ihrem Feed gefunden hat.

**Ort**: Channel öffnen → Karte **Feldzuordnung** → **Weitere Felder** → **Feed-Bezeichnungen zuordnen**

### Der Ablauf

1. **Erste Synchronisation**: Speichern Sie den Channel und starten Sie eine Synchronisation. Sie importiert die Produkte ohne Variantenoptionen und Eigenschaften und sammelt die Bezeichnungen des Feeds. Solange kein Lauf sie gesammelt hat, zeigt die Seite **Noch keine Feed-Bezeichnungen** mit der Schaltfläche **Jetzt synchronisieren**. Ist der Lauf fertig, erscheinen die Bezeichnungen, ohne dass Sie die Seite neu laden.
2. **Bezeichnungen zuordnen**: Legen Sie für jede Bezeichnung fest, was sie in Shopware wird, siehe unten.
3. **Speichern und synchronisieren**: Das Plugin speichert die Zuordnung und startet sofort eine Synchronisation. Weil sich die Zuordnung geändert hat, schreibt dieser Lauf alle Produkte des Channels mit der neuen Zuordnung neu. Läuft bereits eine Synchronisation, startet die neue direkt nach deren Ende. Eine Meldung zeigt, welcher der beiden Fälle eingetreten ist, und die Karte **Läufe** unten auf der Seite zeigt den Fortschritt. **Speichern** allein sichert die Zuordnung ohne Synchronisation; die nächste zeitgesteuerte, per Webhook oder manuell gestartete Synchronisation wendet sie an.

### Die Liste

Die Karte **Feed-Bezeichnungen** hat eine Zeile pro Feed-Bezeichnung:

- **Feed-Bezeichnung**: die Bezeichnung, ihre Werteart (**Einzelwert** oder **Liste**) und bis zu fünf Beispielwerte. Eine zugeordnete Bezeichnung, die der letzte Synchronisationslauf nicht gefunden hat, zeigt **Nicht im letzten Synchronisationslauf**. Eine Zeile mit mehreren Bezeichnungen zeigt ihn nur, wenn keine davon gefunden wurde.
- **Datensätze**: wie viele Produkte einen Wert haben, und wie viele davon Varianten sind
- **Verwenden als**: **Nicht zugeordnet**, **Variantenoption**, **Eigenschaft**, **Produktfeld**, **Zusatzfeld**, **Übersetzung** oder **Ignorieren**
- **Ziel in Shopware**: die Eigenschaftsgruppe, das Produktfeld, das Zusatzfeld oder die Sprache und das Textfeld, in das die Werte gehen

Zuerst stehen die Bezeichnungen, die Sie schon zugeordnet haben, danach alphabetisch alle, die noch nichts verwendet. Die Bezeichnungen der fünf Felder aus der Karte **Feldzuordnung** erscheinen nicht.

Suchfeld und Filter (**Alle**, **Nicht zugeordnet**, **Zugeordnet**, **Ignoriert**, jeweils mit Anzahl) helfen bei langen Listen. Um viele Bezeichnungen auf einmal zu ignorieren, haken Sie ihre Zeilen an und klicken auf **Auswahl ignorieren**. Geänderte Zeilen sind mit **Geändert** markiert, und erst **Speichern** oder **Speichern und synchronisieren** übernimmt die Änderungen.

**Vorschläge**: Unter der Auswahl schlägt die Seite eine Verwendung vor. Eine Bezeichnung mit kurzen Werten, die sich bei mehreren Produkten wiederholen, wird als Variantenoption vorgeschlagen, wenn sich ihre Werte zwischen den Varianten eines Hauptprodukts unterscheiden, sonst als Eigenschaft. Kennungen, Zahlen, Links und lange Texte bekommen keinen Vorschlag. Solange der Channel noch keine Variantenoption hat, sind die vorgeschlagenen Variantenoptionen bereits ausgewählt. Prüfen Sie sie vor dem Speichern.

**Eigenschaftsgruppe**: Wählen Sie eine **Bestehende Gruppe**, landen die Werte genau in dieser Gruppe, egal wie sie heißt. Andernfalls tragen Sie einen Namen ein: Das Plugin verwendet die Gruppe mit diesem Namen oder legt sie an. Leer bedeutet: wie die Feed-Bezeichnung. Jede Gruppe darf nur einmal für Variantenoptionen und einmal für Eigenschaften verwendet werden. Ausprägungen werden innerhalb ihrer Gruppe über den Namen gefunden oder angelegt. Benennen Sie eine vom Plugin angelegte Gruppe oder Ausprägung in Shopware um, bleibt Ihr Name erhalten.

Wird eine gewählte bestehende Gruppe später gelöscht, meldet jeder Lauf `PROPERTY_GROUP_MISSING` und importiert für diese Bezeichnung nichts. Wählen Sie auf der Zuordnungsseite eine andere Gruppe.

**Ignorieren**: Eine ignorierte Bezeichnung erscheint nicht mehr als nicht zugeordnet, auch nicht nach späteren Läufen. Ignorieren ändert nichts im Shop, die Produkte werden deshalb nicht neu geschrieben. Um sie wieder zu sehen, setzen Sie sie zurück auf **Nicht zugeordnet**.

### Variantenoptionen

**Variantenoptionen** sind die Merkmale, nach denen sich Varianten unterscheiden, etwa Farbe und Größe. Daraus baut das Plugin die Variantenauswahl auf der Produktseite. Eine Variante ohne Wert für irgendeine Variantenoption kann im Storefront nicht ausgewählt werden und wird mit `MAPPING_VARIANT_OPTIONS_MISSING` gemeldet. Variantenoptionen verwaltet das Plugin immer, auch wenn keine zugeordnet sind.

> **Produkte, die es in Ihrem Shop schon gibt**: Übernimmt der Channel Produkte, die in Shopware bereits Variantenoptionen haben, entfernt die erste Synchronisation diese Optionen, weil noch keine zugeordnet sind. Die Synchronisation nach dem Speichern der Zuordnung weist sie wieder zu. Führen Sie die erste Synchronisation aus, bevor Kunden die Produkte sehen, oder zu einer ruhigen Zeit.

> **Alles als Eigenschaft zuordnen**: Eine Bezeichnung ist entweder Variantenoption oder Eigenschaft. Ist keine Bezeichnung eine Variantenoption, entfernt die nächste Synchronisation vorhandene Variantenoptionen und die Variantenauswahl, und neue Varianten entstehen ohne Optionen, sodass Kunden sie nicht wählen können. Die Zuordnungsseite warnt davor, und jeder Lauf meldet `MAPPING_VARIANT_OPTIONS_UNMAPPED`. Auch die Werte von Variantenoptionen lassen sich im Storefront filtern, sie brauchen also keine zusätzliche Eigenschaft.

### Eigenschaften

**Eigenschaften** sind filterbare Produktmerkmale wie Material oder Geschlecht. Mehrere Werte eines Attributs werden zu mehreren Ausprägungen. Entfernen Sie eine Eigenschaft, löscht der nächste Lauf die Zuordnungen dieser Gruppe an den Produkten. Ist keine Eigenschaft zugeordnet, fasst das Plugin keine Eigenschaften an.

Die Labels von Plytix wie `Option 1 Name - Size` taugen nicht als Variantenoption. Im Demo-Feed stehen darin vertauschte Werte. Ordnen Sie deshalb immer die Attribute mit den eigentlichen Werten zu.

### Produktfelder

**Produktfeld** schreibt den Wert einer Bezeichnung in ein normales Produktfeld von Shopware. Das Feld wählen Sie unter **Ziel in Shopware**. Jedes Feld nimmt eine Bezeichnung auf, außer **Kategorien**: Es führt die Pfade aller Zeilen zusammen, die es verwenden. Wählen Sie eines der [Felder mit Standard](#felder-mit-standard-auf-der-zuordnungsseite) in einer anderen Zeile, wandert es dorthin, und die bisherige Zeile wird **Nicht zugeordnet**. Die übrigen Felder werden nicht mehr angeboten, sobald eine Zeile sie verwendet.

| Produktfeld | Wert im Feed | Hinweise |
| --- | --- | --- |
| Beschreibung, Kurzbeschreibung, EAN / GTIN, Hersteller, Kategorien, Vorschaubild, Bilder, Maximale Bestellmenge, Cross-Selling | Text oder Liste | Siehe [Felder mit Standard auf der Zuordnungsseite](#felder-mit-standard-auf-der-zuordnungsseite) |
| Aktiv (Status) | Text | Haken Sie die Werte an, die ein Produkt aktiv machen, siehe [Aktiv (Status)](#aktiv-status) |
| Breite, Höhe, Länge | Zahl | Wählen Sie die Einheit der Feed-Werte: mm, cm, m oder **Automatisch erkennen**. Shopware speichert Millimeter. |
| Gewicht | Zahl | Wählen Sie kg, g oder **Automatisch erkennen**. Shopware speichert Kilogramm. |
| Hersteller-Produktnummer | Text | |
| Mindestabnahme, Staffelung | Ganze Zahl ab 1 | |
| Verkaufseinheit, Grundeinheit | Zahl | |
| Verpackungseinheit, Verpackungseinheit-Mehrzahl, Meta-Titel, Meta-Beschreibung | Text bis 255 Zeichen | Übersetztes Feld, siehe unten |
| Schlüsselwörter | Text | Übersetztes Feld; eine Liste wird mit Kommas verbunden |
| Such-Schlagwörter | Text oder Liste | Übersetztes Feld; jeder Listeneintrag wird ein Schlagwort. Einen einzelnen Text teilt das Plugin am **Trennzeichen zwischen Schlagwörtern** der Zeile, Standard `,`. Jedes Schlagwort darf höchstens 255 Zeichen haben. |
| Erscheinungsdatum | Datum wie `2026-10-30` | Auch mit Uhrzeit, etwa `2026-10-30T10:00:00+02:00` |
| Versandkostenfrei, Produkt hervorheben, Abverkauf | Ja/Nein | `true`/`false`, `yes`/`no`, `1`/`0`, Groß- oder Kleinschreibung egal |
| Tags | Text oder Liste | Jeder Listeneintrag wird ein Tag. Tags werden per Name gefunden oder angelegt. Von Hand zugewiesene Tags entfernt das Plugin beim nächsten Schreiben, solange Tags zugeordnet ist. |
| Steuersatz | Text oder Zahl | Ordnen Sie jedem Feed-Wert einen Shopware-Steuersatz zu, siehe [Steuersatz](#steuersatz) |

Zahlen dürfen Punkt oder Komma als Dezimaltrennzeichen haben, etwa `12.5` oder `12,5`, aber kein Tausendertrennzeichen. Eine Einheit im Wert ist nur mit **Automatisch erkennen** erlaubt. Einen Wert, den das Plugin nicht lesen kann, oder einen zu langen Text meldet es mit `MAPPING_FIELD_INVALID` und importiert ihn nicht; der Rest des Produkts wird importiert.

**Automatisch erkennen** liest die Einheit aus jedem Wert: `100 cm`, `1,5 m`, `100mm`, `450 g` oder `2 kg`, in Groß- oder Kleinschreibung, mit oder ohne Leerzeichen. Ein Wert ohne Einheit gilt als Einheit von Shopware: Millimeter bei Längen, Kilogramm beim Gewicht. Ein Wert mit einer Einheit der falschen Art, etwa `2 kg` bei einer Breite, oder mit einer unbekannten Einheit wird mit `MAPPING_FIELD_INVALID` gemeldet und bleibt leer.

Es gelten die üblichen Regeln: Ein nicht zugeordnetes Feld bleibt unberührt, ein zugeordnetes Feld ohne Wert wird geleert, und eine Variante mit demselben Wert wie ihr Hauptprodukt erbt ihn. **Mindestabnahme**, **Staffelung** und die Ja/Nein-Felder können bei einem Hauptprodukt nicht leer sein; ohne Wert bekommen sie den Standard von Shopware (1 bzw. Nein).

Die übersetzten Felder erhalten den Feed-Wert nur für die Basissprache des Channels und, falls das eine andere ist, für die Standardsprache des Systems. Übersetzungen dieser Felder in weiteren Sprachen werden noch nicht importiert; was Shopware dort hat, bleibt.

### Zusatzfelder

**Zusatzfeld** schreibt den Wert einer Bezeichnung in ein Zusatzfeld. Zur Auswahl stehen die aktiven Zusatzfelder aller Sets, die Produkten zugeordnet sind (Einstellungen → System → Zusatzfelder), und **Neues Zusatzfeld anlegen**. Jedes Zusatzfeld nimmt eine Bezeichnung auf.

| Typ des Zusatzfelds | Wert im Feed | Hinweise |
| --- | --- | --- |
| Text, Farbe | Text, Zahl oder Liste | Eine Liste wird mit Kommas verbunden. Shopware entfernt HTML-Tags aus Textfeldern. |
| Texteditor | Text oder HTML | Zeilenumbrüche werden zu `<br>` |
| Zahl | Zahl | Punkt oder Komma als Dezimaltrennzeichen, negative Zahlen sind erlaubt. Ein Feld für ganze Zahlen nimmt nur ganze Zahlen. |
| Checkbox, Schalter | Ja/Nein | `true`/`false`, `yes`/`no`, `1`/`0` |
| Datum | Datum wie `2026-10-30` | Auch mit Uhrzeit |
| Auswahl | Text | Muss dem Wert oder einer Beschriftung einer Option entsprechen, Groß- oder Kleinschreibung egal. Optionen werden nie angelegt. |
| Mehrfachauswahl | Text oder Liste | Wie oben; passende Optionen werden importiert, auch wenn andere nicht passen |

Medien-, Entitäts- und Preisfelder lassen sich nicht zuordnen. Das eigene Kurzbeschreibungsfeld des Plugins füllt das Produktfeld **Kurzbeschreibung**.

Es gelten die üblichen Regeln: Ein nicht zugeordnetes Zusatzfeld bleibt unberührt, ein zugeordnetes ohne Wert wird geleert, und eine Variante mit demselben Wert wie ihr Hauptprodukt erbt ihn. Wie die übersetzten Produktfelder erhalten Zusatzfelder den Feed-Wert nur für die Basissprache und die Standardsprache des Systems. Entfernen Sie die Zuordnung, bleiben die Werte stehen.

Ein Wert, der nicht passt, wird mit `MAPPING_CUSTOM_FIELD_INVALID` gemeldet. Wird ein zugeordnetes Zusatzfeld gelöscht oder deaktiviert, meldet jeder Lauf `CUSTOM_FIELD_MISSING` und importiert für diese Bezeichnung nichts.

> **Benutzerrollen**: Damit Benutzer ohne Administratorrechte die Zusatzfelder sehen, müssen die Rechte des Plugins in ihrer Rolle einmal neu gespeichert werden.

#### Zusatzfeld anlegen

Hat der Shop noch kein passendes Zusatzfeld, kann der Import eines anlegen:

1. Setzen Sie die Bezeichnung auf **Zusatzfeld** und wählen Sie **Neues Zusatzfeld anlegen**.
2. Tragen Sie die Bezeichnung des Zusatzfelds ein. Vorbelegt ist die Feed-Bezeichnung.
3. Wählen Sie den Typ: **Text**, **Ganze Zahl**, **Dezimalzahl**, **Ja/Nein** oder **Datum und Uhrzeit**.

Der technische Name ergibt sich aus der Bezeichnung und steht unter den Feldern. Aus `Material (Hauptstoff)` wird `webla_plytix_material_hauptstoff`: Buchstaben werden kleingeschrieben, ä, ö, ü und ß werden zu ae, oe, ue und ss, alle anderen Zeichen zu Unterstrichen. Eine Bezeichnung, die den Namen des eigenen Kurzbeschreibungsfelds des Plugins ergibt, etwa `Short description`, wird beim Speichern abgelehnt.

Die nächste Synchronisation legt das Feld im Zusatzfeld-Set „Plytix“ an, dem Set des Plugins, das Produkten zugeordnet ist, und befüllt es. Gibt es im Shop bereits irgendwo ein Zusatzfeld mit diesem technischen Namen, verwendet das Plugin es so, wie es ist, und ändert es nie. Hat die Synchronisation das Feld angelegt, zeigt die Zeile es wie jedes vorhandene Zusatzfeld.

> **Deinstallation**: Deinstallieren Sie das Plugin, ohne seine Daten zu behalten, löscht Shopware das Set „Plytix“ und damit die Felder, die der Import angelegt hat. Die Werte bleiben an den Produkten, erscheinen aber nicht mehr in der Administration.

### Steuersatz

Ordnen Sie **Steuersatz** zu, wenn ein Katalog Produkte mit verschiedenen Steuersätzen enthält, etwa Merchandise und Lebensmittel. Das Plugin listet bis zu fünf Werte auf, die die letzte Synchronisation für die Bezeichnung gefunden hat. Wählen Sie für jeden einen Shopware-Steuersatz; mit **Feed-Wert hinzufügen** tragen Sie weitere Werte ein. Groß- und Kleinschreibung spielt keine Rolle. Die Namen in Plytix und Shopware müssen nicht übereinstimmen.

- Ein Produkt ohne Wert bekommt den Steuersatz des Channels. Ein Wert ohne Steuersatz ebenfalls, er wird mit `MAPPING_TAX_UNMAPPED` gemeldet.
- Eine Variante ohne Wert erbt den Steuersatz ihres Hauptprodukts. Eine Variante mit einem anderen Steuersatz als ihr Hauptprodukt bekommt ihren eigenen.
- Brutto- und Nettopreise werden mit dem Steuersatz des Produkts berechnet.

### Aktiv (Status)

Ordnen Sie **Aktiv (Status)** der Bezeichnung zu, die entscheidet, ob ein Produkt in Shopware aktiv ist, etwa `Status` oder `Active`. Das Plugin listet bis zu fünf Werte auf, die die letzte Synchronisation für die Bezeichnung gefunden hat. Haken Sie **Aktiv** bei den Werten an, die ein Produkt aktiv machen; alle anderen Werte machen es inaktiv. Mit **Feed-Wert hinzufügen** tragen Sie weitere Werte ein. Groß- und Kleinschreibung spielt keine Rolle. Speichern geht nur mit mindestens einem angehakten Wert, sonst würde jedes Produkt inaktiv.

- Standardmäßig ist die Bezeichnung `Status` zugeordnet, mit `Completed` als aktivem Wert. Nutzt Ihr Feed eine andere Bezeichnung, wählen Sie für diese **Aktiv (Status)**; das Feld wandert dorthin.
- Ein Produkt ohne Wert ist aktiv. Eine Variante ohne Wert übernimmt den Status ihres Hauptprodukts.
- Ist keine Bezeichnung **Aktiv (Status)** zugeordnet, lässt das Plugin den Aktiv-Zustand der Produkte unverändert.

**Anwendungsbeispiel**: Ihre Bezeichnung `Active` hat die Werte `active` und `inactive`. Wählen Sie für `Active` **Aktiv (Status)** und haken Sie `active` an.

### Übersetzungen

Plytix kennt keine Sprachen im Feed. Jede Sprache ist ein eigenes Attribut, etwa `Spanish Product Title`. Auf der Zuordnungsseite ordnen Sie diese Attribute einer Sprache zu:

1. Setzen Sie die Bezeichnung auf **Übersetzung**.
2. Wählen Sie die Sprache aus den Sprachen Ihres Shops. Sie erscheinen mit Name und Sprachcode, etwa `English (en-GB)`.
3. Wählen Sie das Textfeld: **Name**, **Beschreibung** oder **Kurzbeschreibung**.

> **Benutzerrollen**: Damit Benutzer ohne Administratorrechte die Sprachen des Shops zur Auswahl sehen, müssen die Rechte des Plugins in ihrer Rolle einmal neu gespeichert werden.

Jedes Textfeld einer Sprache nimmt eine Bezeichnung auf. Textfelder ohne Zuordnung schreibt das Plugin in dieser Sprache nicht, was dort in Shopware steht, bleibt. Ist ein Textfeld zugeordnet, hat aber beim Produkt keinen Wert, wird die Übersetzung geleert, und Shopware zeigt den Text der Standardsprache.

Übersetzt werden nur diese drei Felder. Übersetzungen werden pro Sprachcode gespeichert, jede Sprache Ihres Shops mit diesem Code erhält sie also. Die Basissprache des Channels erhält immer die unübersetzten Texte. Verwendet keine Sprache in Shopware einen zugeordneten Sprachcode, überspringt das Plugin ihn mit `TRANSLATION_LANGUAGE_MISSING`. Die Standardzuordnung enthält keine Übersetzungen. Channels, die vor Version 1.0.0 angelegt wurden, behalten ihre Übersetzungen für `es-ES`. Bieten Sie kein Spanisch an, setzen Sie diese Bezeichnungen auf **Nicht zugeordnet**, damit die Warnung nicht bei jedem Lauf erscheint.

## Wie Varianten entstehen

Shopware kennt zwei Ebenen: ein Hauptprodukt und seine Varianten. Plytix erlaubt drei, zum Beispiel `TSH-11470` → `TSH-11470-W` (Farbe) → `TSH-11470-W-XL` (Größe). Das Plugin macht daraus zwei Ebenen:

- Die oberste Ebene wird das Hauptprodukt.
- Die unterste Ebene wird zu Varianten.
- Die mittlere Ebene wird nicht als Produkt angelegt. Ihre Werte gehen an die Varianten darunter: Ist ein Feld bei der Variante leer, nimmt das Plugin den Wert der Zwischenstufe.

Ein Produkt ohne Varianten wird ein normales Einzelprodukt.

### Vererbung

Hat eine Variante denselben Wert wie ihr Hauptprodukt, schreibt das Plugin den Wert bei der Variante leer. Shopware erbt ihn dann vom Hauptprodukt, wie bei Varianten üblich. Das gilt für Texte, Preis, EAN, Status, maximale Bestellmenge, Produktfelder, Hersteller, Kategorien, Eigenschaften, Bilder und Cross-Selling. Ist ein Feld bei der Variante leer, erbt sie ebenfalls. Ändern Sie später den Wert am Hauptprodukt in Plytix, ändert er sich bei allen erbenden Varianten mit.

Der Name einer Variante wird deshalb nur gesetzt, wenn er sich vom Namen des Hauptprodukts unterscheidet.

### Mehrere Werte in einer Variantenoption

Eine Variante kann in Shopware pro Gruppe nur eine Ausprägung haben. Plytix erlaubt aber zum Beispiel zwei Farben an einer Variante. Das Plugin verbindet die Werte dann zu einer Ausprägung: aus `Multicolor` und `White` wird `Multicolor / White`.

### Varianten ohne Hauptprodukt im Feed

Fehlt das Hauptprodukt im Feed, hängt das Plugin die Variante an ihr bisheriges Hauptprodukt, falls dieser Channel sie schon importiert hat, sonst an das bereits importierte Produkt mit der SKU aus „Variant of“. Gibt es keins von beiden, wird die Variante mit `HIERARCHY_PARENT_NOT_IN_FEED` übersprungen. Aktivieren Sie deshalb in Plytix den Export der übergeordneten Ebenen, siehe [Plytix-Channel einrichten](../how_to.md#anleitung-plytix-channel-einrichten).

## FAQ

**F: Ich habe ein Attribut in Plytix umbenannt, und jetzt fehlen Daten.**
A: Der Feed enthält jetzt die neue Bezeichnung. Wählen Sie sie in der Karte **Feldzuordnung** oder auf der Zuordnungsseite und speichern Sie. Der nächste Lauf schreibt alle Produkte neu.

**F: Kann ich die Beschreibung in Shopware pflegen statt in Plytix?**
A: Ja. Setzen Sie auf der Zuordnungsseite die Bezeichnung, die **Beschreibung** zugeordnet ist, auf **Nicht zugeordnet** und speichern Sie. Danach schreibt das Plugin keine Beschreibung mehr, und Ihre Texte in Shopware bleiben. Übersetzte Beschreibungen schreibt es weiter, solange eine Bezeichnung als **Übersetzung** mit **Beschreibung** zugeordnet ist. Das funktioniert genauso für jedes andere Feld; in der Karte **Feldzuordnung** leeren Sie dazu das Feld.

**F: Wie importiere ich die Farben in die Farbgruppe, die mein Shop schon hat?**
A: Setzen Sie auf der Zuordnungsseite die Farb-Bezeichnung auf **Variantenoption** und wählen Sie Ihre Gruppe unter **Bestehende Gruppe**. Das Plugin verwendet dann genau diese Gruppe, egal wie sie heißt, und ergänzt fehlende Ausprägungen.

**F: Eine Bezeichnung, die ich nicht brauche, taucht auf der Zuordnungsseite immer wieder auf.**
A: Setzen Sie sie auf **Ignorieren** und speichern Sie. Ignorierte Bezeichnungen stehen nur noch unter dem Filter **Ignoriert** und lösen kein Neuschreiben der Produkte aus.
