# Wiederholungsfeld für Zusatzfelder

> Neuer Zusatzfeld-Typ „Wiederholungsfeld“: mehrere Standardfelder als wiederholbare Gruppe pflegen und in Erlebniswelten als Raster, Liste, Slider oder Laufband ausgeben.

## Überblick

Shopware-Zusatzfelder speichern pro Feld genau einen Wert. Sobald Inhalte mehrfach
vorkommen – etwa FAQ-Einträge, Downloads, Partnerlogos oder Meilensteine – stoßen
Standard-Zusatzfelder an ihre Grenzen.

Das Plugin ergänzt deshalb den Feldtyp **Wiederholungsfeld**. Darin legen Sie beliebige
Standardfelder (Text, Bild, Link, Datum, Farbe …) als **Unterfelder** an. Redakteure
können anschließend im Produkt, in der Kategorie oder in jeder anderen Entität mit
Zusatzfeldern beliebig viele Einträge dieser Gruppe anlegen, sortieren und übersetzen.

Für die Ausgabe in der Storefront bringt das Plugin das Erlebniswelten-Element
**Wiederholungsfeld-Box** mit. Es erkennt die Unterfelder automatisch und schlägt eine
passende Darstellung vor – Karte, Teaser, Akkordeon, Tabelle, Zeitleiste oder Feldliste.

## Hauptfunktionen

- **Neuer Zusatzfeld-Typ „Wiederholungsfeld“**: Text, Text-Editor, Zahl, Auswahl, Medien,
  Farbe, Datum, Schalter, Checkbox und Entität als Unterfelder kombinieren.
- **Einträge verwalten**: Einträge hinzufügen, entfernen, per Pfeil sortieren sowie
  auf- und zuklappen.
- **Mindest- und Maximalanzahl** an Einträgen pro Feld.
- **Mehrsprachig**: In übersetzbaren Zusatzfeld-Sets hat jede Sprache eigene Einträge,
  inklusive Fallback auf die Standardsprache.
- **Erlebniswelten-Element „Wiederholungsfeld-Box“** in der eigenen Blockkategorie
  **Zusatzfelder**.
- **Automatische Darstellung**: Das Element erkennt Bilder, Überschriften, Links, Datumswerte
  usw. anhand von Feldtyp und technischem Namen.
- **Anordnung als Raster, Liste, Slider oder Laufband** – das Laufband eignet sich z. B.
  für Partner- und Markenlogos.
- **Volle Kontrolle pro Unterfeld**: Rolle, Sichtbarkeit, Bezeichnung und Reihenfolge
  lassen sich im Editor anpassen.

## Voraussetzungen

- Shopware-Version: 6.7 (`shopware/core: ~6.7.0`)
- PHP-Version: 8.2 oder höher

## Kompatibilität

| Shopware-Version | Status         | Hinweise                |
| ---------------- | -------------- | ----------------------- |
| 6.7.x            | ✅ Unterstützt | Vollständig unterstützt |

## Schnellstart

1. Plugin unter **Erweiterungen → Meine Erweiterungen** installieren und aktivieren.
2. **Einstellungen → Zusatzfelder** öffnen und ein Zusatzfeld-Set anlegen oder bearbeiten.
3. Ein neues Zusatzfeld mit dem Typ **Wiederholungsfeld** anlegen und die gewünschten
   **Unterfelder** hinzufügen.
4. Das Set einer Entität zuweisen (z. B. Produkte) und dort Einträge pflegen.
5. In einer Erlebniswelt den Block **Wiederholungsfeld-Box** aus der Kategorie
   **Zusatzfelder** einfügen und das Wiederholungsfeld auswählen.

Ausführliche Schritt-für-Schritt-Anleitungen finden Sie im [How-To-Leitfaden](how-to.md).

## Anwendungsbeispiele

- **FAQ** auf Produkt- oder Kategorieseiten (Frage + formatierte Antwort → Akkordeon)
- **Partner- oder Markenlogos** als endloses Laufband
- **Downloads** mit Name, Beschreibung und PDF
- **Team-Mitglieder** mit Foto, Name, Position und Text
- **Meilensteine** oder Firmenhistorie als Zeitleiste
- **Technische Daten** als Tabelle

## Support

Bei Fragen oder Problemen wenden Sie sich bitte über den Shopware Store an Web Labels
Webdesign GmbH.
