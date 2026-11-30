# 1.2.0

_Veröffentlicht am 2026-11-27_

* Der CMS-Block „Slider - Eigenschaften-Verlinkungen“ lässt sich jetzt auch in Layouts für Kategorieseiten (Listing-Seite) platzieren. Dort zeigt er die Verlinkungen zu den Eigenschaften aller Produkte der Kategorie, einschließlich Unterkategorien bzw. aller Produkte der dynamischen Produktgruppe. Jede Verlinkung erscheint nur einmal.
* Die maximale Anzahl Kacheln ist jetzt standardmäßig auf 12 begrenzt, für neue CMS-Blöcke und für den Slider am Cross-Selling. Bereits gespeicherte Werte bleiben erhalten.
* Behoben: Der CMS-Block und das CMS-Element wurden auch in Layouts für Shopseiten und Landingpages angeboten, wo sie keine Kacheln ausgeben. Sie stehen jetzt nur noch in Layouts für Produktseiten und Listing-Seiten zur Auswahl.

# 1.1.0

_Veröffentlicht am 2026-11-26_

* Neues übersetzbares Feld „Titel“ pro Verlinkung. Der Titel wird in der Kachel über der Beschreibung angezeigt.
* Neuer CMS-Block und neues CMS-Element „Slider - Eigenschaften-Verlinkungen“ (Kategorie Commerce, das Element auch über „Element ersetzen“ in anderen Blöcken): Die Kacheln lassen sich frei in Erlebniswelten-Layouts für Produktseiten platzieren, mit optionaler eigener oder ausgeblendeter Überschrift und eigener Tag-Auswahl. Der Block wird überall ausgegeben, wo er platziert ist. Soll am Cross-Selling kein zusätzlicher Slider erscheinen, in den Plugin-Einstellungen die Position „Keine automatische Ausgabe (nur CMS-Block)“ wählen.
* Verlinkungen lassen sich über Tags gruppieren: In den Plugin-Einstellungen (automatische Ausgabe) und im CMS-Element kann jeweils festgelegt werden, dass nur Verlinkungen mit bestimmten Tags angezeigt werden (leer = alle). So können z. B. Ratgeber im CMS-Block und Pflegehinweise am Cross-Selling ausgegeben werden.
* Neue Plugin-Einstellungen für die Überschrift der Kacheln über/unter dem Cross-Selling: Text direkt in der Plugin-Konfiguration pro Sprache pflegbar (Globus-Symbol, gespeichert als Textbaustein webla.propertyLinks.crossSellingHeadline) sowie Option zum Ausblenden.
* Link-Ziel pro Verlinkung einstellbar: automatisch (interne Links im gleichen Tab, externe in einem neuen Tab), immer gleicher Tab oder immer neuer Tab. Zusätzlich lassen sich die rel-Attribute nofollow, sponsored und ugc setzen. Gilt für Kacheln und Links in der Eigenschaftstabelle. Bisher öffneten alle Links in einem neuen Tab.
* Neues übersetzbares Feld „Link-Text“ pro Verlinkung (z. B. „Mehr erfahren“). Ist es gefüllt, wird in der Kachel unter der Beschreibung ein Textlink mit Pfeil angezeigt.
* Kacheln haben keine feste Höhe mehr: Sie wachsen mit ihrem Inhalt, alle Kacheln eines Sliders werden so hoch wie die höchste Kachel. Die bisherige Einstellung „Maximale Kachel-Höhe“ begrenzt jetzt als „Maximale Bildhöhe“ nur noch das Bild, Texte werden dadurch nicht mehr abgeschnitten.
* Kachelgröße, Anzahl und Slider-Verhalten sind einstellbar, für die Kacheln am Cross-Selling in der Plugin-Konfiguration und für jeden CMS-Block separat: Mindestbreite pro Kachel, maximale Bildhöhe, maximale Anzahl Kacheln, Navigationspfeile (außen, innen, keine), automatisches Durchlaufen mit Intervall, Animationsdauer und Abstand zwischen den Kacheln. Die Kacheln werden nach Priorität und Name sortiert.
* Einer Eigenschaft bzw. Ausprägung lassen sich jetzt mehrere Verlinkungen zuweisen (Mehrfachauswahl). Neues Feld „Priorität“ pro Verlinkung (höher = wichtiger): In der Eigenschaftstabelle wird die Verlinkung mit der höchsten Priorität als Link verwendet, Kacheln werden nach Priorität sortiert (bei gleicher Priorität nach Name). Die Priorität ist auch in der Listenansicht sichtbar und direkt bearbeitbar. Die Zuweisungen werden mit „Speichern“ der Eigenschaft bzw. „Übernehmen“ im Ausprägungs-Dialog gespeichert, „Abbrechen“ verwirft sie.
* Der Name einer Verlinkung ist nur noch in der Standardsprache Pflicht. In anderen Sprachen wird er als Platzhalter angezeigt und automatisch übernommen, solange kein eigener Name eingetragen ist. Bisher schlug das Speichern in einer anderen Sprache ohne Namen fehl.
* Verlinkungen lassen sich duplizieren: über „Speichern und duplizieren“ am Speichern-Button der Detailseite (wie bei Produkten) und über „Duplizieren“ im Kontextmenü der Liste. Übernommen werden alle Inhalte, Bild, Verkaufskanäle und Tags, nicht aber die Zuweisungen zu Eigenschaften.
* Überarbeitetes Kachel-Design im Card-Stil: feiner Rahmen, abgerundete Ecken, Bild im Format 16:10, Schatten und Bild-Zoom beim Hover. Der Titel übernimmt standardmäßig Überschriftenfarbe und H3-Größe des Themes, der Text die Textfarbe und Schriftgröße des Themes.
* Neue Plugin-Einstellungen für die Kacheln: Farbe und Schriftgröße von Überschrift und Text sowie die Eckenrundung. Die Hover-Farbe lässt sich über die CSS-Variable `--webla-tile-accent` anpassen.
* Kacheln ohne URL werden nicht mehr als leerer Link, sondern als nicht klickbare Kachel ausgegeben.
* Die Beschreibung in der Kachel wird jetzt bereinigt ausgegeben (unsicheres HTML wie Skripte wird entfernt).
* Standardwerte der Plugin-Konfiguration korrigiert: „Anzeige als“ steht standardmäßig auf „Links“, die Position der Kacheln auf „Über dem Cross-Selling“.
* Eigenschaftstabelle: Mehrere Ausprägungen werden wieder wie im Standard ohne Leerzeichen vor dem Komma ausgegeben („Baumwolle, Polyester“).
* Kompatibilität mit Shopware 6.7 verbessert (Administration: Sprachwechsel beim Anlegen, Routing der Listenansicht, Übersetzungs-Platzhalter, Vorschaubilder des CMS-Blocks).
