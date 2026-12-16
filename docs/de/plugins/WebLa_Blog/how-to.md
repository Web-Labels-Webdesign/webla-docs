# How-to

Praktische Anleitungen für die tägliche Arbeit mit WebLa Blog.

## Kategorie anlegen

1. In der Administration **WebLa Blog → Kategorien** öffnen.
2. **Kategorie hinzufügen**, Name und Slug pflegen (der Slug bildet die SEO-URL `/blog/{kategorie}`).
3. Optional Verkaufskanäle zuweisen. Leer lassen = in allen Kanälen sichtbar.
4. Übersetzungen über die Sprachauswahl pflegen; nicht gefüllte Felder erben den Wert der Hauptsprache (als Platzhalter sichtbar).

## Beitrag anlegen

1. **WebLa Blog → Beiträge → Beitrag hinzufügen**.
2. Titel, Slug, Kategorie sowie Vorschau-/Headerbild und optional eine Bildergalerie setzen.
3. Inhalt mit dem **Inline-Content-Builder** aufbauen (siehe unten).
4. Optional **passende Produkte** hinterlegen: manuelle Auswahl, Product-Stream oder Kategorie als Quelle. Ob sie als Raster oder Slider erscheinen, legen Sie in der Konfiguration fest (siehe [Darstellung anpassen](#darstellung-anpassen)).
5. Verkaufskanäle zuweisen (leer = alle) und speichern.

## Beitrag oder Kategorie duplizieren

Ein vorhandener Beitrag oder eine Kategorie dient als Ausgangspunkt für einen neuen Eintrag:

- **In der Liste**: im Kontextmenü (**…**) der Zeile **Duplizieren** wählen.
- **In der Detailansicht**: im Dropdown neben **Speichern** die Option **Speichern und duplizieren** wählen. Ihre Änderungen werden zuerst gespeichert, danach wird die Kopie angelegt.

Die Kopie öffnet sich direkt und ist zunächst **inaktiv**. Titel bzw. Name erhalten in der aktuellen Sprache einen Kopie-Zusatz. Der Slug ist leer und wird beim nächsten Speichern aus dem endgültigen Titel bzw. Namen erzeugt.

- **Beiträge** werden vollständig kopiert: alle Felder und Übersetzungen, Content-Builder-Inhalte, Bilder, Galerie, Kategorien, Produkte und Verkaufskanäle.
- **Kategorien** werden mit Feldern, Übersetzungen, Bild und Verkaufskanälen kopiert. Die Beiträge der Kategorie werden **nicht** übernommen.

Zum Duplizieren benötigt ein Benutzer die Berechtigung zum Anlegen von Blog-Einträgen, für **Speichern und duplizieren** zusätzlich die zum Bearbeiten.

## Inline-Content-Builder nutzen

> Der Content-Builder ist über einen Shopware In-App-Kauf freigeschaltet. Ohne Kauf sind die Widgets in Administration und Storefront gesperrt; der übrige Blog bleibt nutzbar.

1. Im Beitrag eine **Reihe** mit 1–4 Spalten hinzufügen.
2. Je Spalte ein Widget wählen: **Text, Bild, Galerie, FAQ (Akkordeon)** oder **Tabelle**.
3. Reihen lassen sich umsortieren und beliebig kombinieren.

## Vorlagen wiederverwenden

1. Die Struktur eines fertigen Beitrags als **Vorlage speichern**.
2. In einem neuen Beitrag die Vorlage laden – Reihen und Widgets werden übernommen und können angepasst werden.

## CMS-Bausteine in Erlebniswelten

In **Inhalte → Erlebniswelten** stehen die Blog-Bausteine bereit: Blog-Übersicht, Blog-Slider, News-Portal, FAQ und Tabelle. Bausteine einfügen und über die Element-Einstellungen mit Beiträgen/Kategorien verknüpfen.

## Darstellung anpassen

Unter **Erweiterungen → WebLa Blog → Konfiguration** lassen sich Akzentfarbe, Schriftart und Schriftgrößen setzen. Jedes Feld ist optional – leer bedeutet, dass der Theme-Standard genutzt wird.

In der Karte **Beitragsseite** stellen Sie für alle Beiträge ein:

- **Layout der Beitragsseite**: *Klassisch* (Einleitungstext mittig, max. 820 px) oder *Einheitliche Breite* (alle Inhalte bündig). Für „Einheitliche Breite“ begrenzt **Maximale Breite in px** die Breite; leer = Containerbreite des Themes. Die Breite wirkt erst, nachdem das Theme neu kompiliert wurde.
- **Position der Kategorie**: im Headerbild über dem Titel oder unter Datum und Autor.
- **Darstellung der Produkte**: *Raster* oder *Slider*. Der Slider kann über **Produkt-Slider automatisch weiterblättern** alle 5 Sekunden weiterlaufen und hält an, solange die Maus darüber liegt. **Mindestbreite pro Produktbox in px** gilt für Raster und Slider (leer = 230 px).
- **Ausrichtung „Zurück zur Übersicht“**: links oder rechts.

Die Standardwerte entsprechen der bisherigen Darstellung. Nach einem Update ändert sich also nichts, bis Sie selbst etwas umstellen.

## SEO

Beiträge und Kategorien erhalten automatisch sprachabhängige SEO-URLs. Bei Slug-Änderungen werden Weiterleitungen angelegt, und die URLs fließen in die XML-Sitemap ein. Strukturierte Daten (JSON-LD) sowie Canonical-URLs werden automatisch ausgegeben.
