**Änderungsprotokoll — Plytix Connector**

Alle wichtigen Änderungen am Plytix Connector für Endbenutzer.

---

# 1.7.0

_Veröffentlicht am 2026-12-15_

**Neue Funktionen**

- **Vorhandene Cross-Sellings mit gleichem Namen**: Die Import-Einstellungen haben die neue Auswahl **Vorhandenes Cross-Selling mit gleichem Namen**. Hat ein Produkt schon ein in Shopware angelegtes Cross-Selling mit dem Namen einer Cross-Selling-Gruppe aus dem Feed, legt das Plugin kein zweites mehr daneben an. **Produkte ersetzen** (Standard) gibt dem vorhandenen Cross-Selling genau die Produkte aus Plytix; **Fehlende Produkte ergänzen** hängt die fehlenden an und behält die von Hand zugewiesenen Produkte; **Unverändert lassen** fasst es nicht an. Name, Position, Aktiv-Status und Anzeigeeinstellungen wie Sortierung und Limit bleiben, wie Sie sie eingestellt haben. Cross-Sellings mit dynamischer Produktgruppe bleiben immer unverändert.
- **Event für beendete Läufe**: Andere Plugins können auf das Ende eines Synchronisationslaufs reagieren. Das Plugin löst `WebLa\PlytixConnector\Run\SyncRunFinishedEvent` einmal pro Lauf aus, ob er abgeschlossen, fehlgeschlagen, übersprungen oder abgebrochen wurde, mit Lauf, Channel, Status, Auslöser und Zählern.

**Fehlerbehebungen**

- **Doppelte Cross-Sellings**: Cross-Sellings, die das Plugin neben einem gleichnamigen, von Ihnen angelegten Cross-Selling erstellt hat, werden beim nächsten Lauf gelöscht, der nicht übersprungen wird. Hat sich der Feed nicht geändert, starten Sie einen Lauf mit `--force` über die Kommandozeile, um sie sofort aufzuräumen.

**Verbesserungen**

- **Bestehende Shops**: Mit dem Standard **Produkte ersetzen** werden von Hand zugewiesene Produkte eines Cross-Sellings mit dem Namen einer Feed-Gruppe beim nächsten Lauf durch die Produkte aus Plytix ersetzt. Wählen Sie vor diesem Lauf **Fehlende Produkte ergänzen** oder **Unverändert lassen**, wenn Sie sie behalten möchten. Die Wahl einer dieser Optionen schreibt alle Produkte des Channels einmal neu.

# 1.6.0

_Veröffentlicht am 2026-12-14_

**Neue Funktionen**

- **SKU des Hauptprodukts in Bild-Dateinamen**: Die Vorlage für Bild-Dateinamen kennt die neue Variable `{main_sku}`. Sie enthält die SKU des Hauptprodukts wie `{parent_sku}`, Hauptprodukte und Produkte ohne Varianten nutzen aber ihre eigene SKU, die Variable ist also nie leer. Eine Vorlage wie `{main_sku}_{number}` benennt damit die Bilder aller Produkte, während `{parent_sku}` allein Bilder von Produkten ohne Varianten nicht umbenennt.

# 1.5.0

_Veröffentlicht am 2026-12-14_

**Neue Funktionen**

- **Trennzeichen für Cross-Selling**: Auf der Zuordnungsseite hat die Zeile mit dem Produktfeld **Cross-Selling** drei Trennzeichen: zwischen Gruppen (Standard `||`), nach der Bezeichnung (Standard `:`) und zwischen SKUs (Standard `,`). Stellen Sie sie ein, wenn Ihr Feed andere Trennzeichen nutzt, etwa `Kunden kaufen auch:1151;1361|Zubehör:1141`. Die Trennzeichen müssen sich unterscheiden, und keines darf ein anderes enthalten. Ein geändertes Trennzeichen wirkt beim nächsten Lauf, auch wenn sich der Feed nicht geändert hat.
- **Trennzeichen für Such-Schlagwörter**: Die Zeile mit dem Produktfeld **Such-Schlagwörter** hat ein **Trennzeichen zwischen Schlagwörtern**, Standard `,`. Ein einzelner Text aus dem Feed wird in ein Such-Schlagwort pro Teil aufgeteilt; eine Liste aus Plytix bleibt, wie sie ist.

**Fehlerbehebungen**

- **Lange Texte mit Such-Schlagwörtern**: Ein Text mit mehreren durch Kommas getrennten Schlagwörtern und insgesamt mehr als 255 Zeichen wurde mit `MAPPING_FIELD_INVALID` abgelehnt und nicht importiert. Er wird jetzt in einzelne Schlagwörter aufgeteilt; gemeldet wird nur noch ein einzelnes Schlagwort über 255 Zeichen.

**Verbesserungen**

- **Einmaliges Neuschreiben nach dem Update**: Der erste Lauf nach dem Update schreibt alle Produkte jedes Channels einmal neu, auch wenn sich der Feed nicht geändert hat. Ein Text mit Kommas in den Such-Schlagwörtern wird jetzt zu mehreren Schlagwörtern statt zu einem.

# 1.4.0

_Veröffentlicht am 2026-12-10_

**Neue Funktionen**

- **Bild-Dateinamen nach Vorlage**: Auf der Zuordnungsseite hat die Zeile mit dem Produktfeld **Bilder** eine **Vorlage für Bild-Dateinamen**, etwa `{sku}_{name}_{number}`, und ein **Trennzeichen** (Bindestrich, Unterstrich oder keins). Bilder heißen dann zum Beispiel `tsh-11470-w_t-shirt-blau_1` statt wie in ihren URLs. Variablen sind `{parent_sku}`, `{sku}`, `{name}` und `{number}` (1 ist das Titelbild). Eine Variable ohne Wert entfällt samt Trennzeichen. Ohne Vorlage ändert sich nichts.
- **Eigenschaftswerte in Bild-Dateinamen**: Die Vorlage kann bis zu drei Variantenoptionen oder Eigenschaften verwenden, etwa `{property:Farbe}`, benannt wie die Gruppe auf der Zuordnungsseite. Mehrere Werte einer Eigenschaft werden verbunden, etwa `cotton-polyester`.
- **Umbenennen folgt dem Produkt**: Bilder werden umbenannt, wenn sich ihr Name ändert, etwa nach einer neuen Vorlage, einem geänderten Produktnamen, einer geänderten SKU oder Eigenschaft oder einer neuen Bildreihenfolge. Ein Lauf, in dem der Name gleich bleibt, benennt nichts um. Ein Bild, das mehrere Produkte teilen, behält den Namen des Produkts, das es zuerst benannt hat. Würden zwei verschiedene Bilder gleich heißen, erhält das zweite einen kurzen Code. Ein fehlgeschlagenes Umbenennen meldet die neue Warnung `MEDIA_RENAME_FAILED`.
- **Benannte Cross-Selling-Gruppen**: Ein Cross-Selling-Wert kann mehrere Gruppen mit eigenem Namen in einem Text enthalten, etwa `Kunden kaufen auch:1151,1361||Als Ergänzung empfehlen:1141`. Jede Gruppe wird ein eigenes Cross-Selling mit ihrem Namen, in der Reihenfolge des Feeds. SKUs ohne Namen nutzen weiter den Cross-Selling-Namen aus den Import-Einstellungen. Fehlt eine Gruppe im Feed, wird sie beim nächsten Lauf gelöscht.

**Verbesserungen**

- **Hinweis zu umbenannten Bildern**: Das Umbenennen ändert die Bild-URLs. Das Setzen oder Ändern der Vorlage schreibt alle Produkte des Channels einmal neu. Gecachte Produktseiten aktualisiert Shopware selbst; leeren Sie danach den Cache, damit Kategorieseiten die neuen Bilder zeigen.

# 1.3.0

_Veröffentlicht am 2026-12-07_

**Breaking Changes**

- **Konsolenbefehl umbenannt**: Der Befehl heißt jetzt `webla:plytix:channel:sync`. Den alten Namen `plytix:channel:sync` gibt es nicht mehr. Passen Sie Cronjobs und Skripte an, die ihn aufrufen.
- **API-Pfade umbenannt**: Die Daten des Plugins liegen jetzt unter `/api/webla-plytix-channel`, `/api/webla-plytix-sync-run`, `/api/webla-plytix-sync-issue`, `/api/webla-plytix-product-link` und `/api/webla-plytix-media-link`. Die alten Pfade ohne `webla-` antworten mit 404. Das betrifft Sie nur, wenn eine eigene Integration diese Daten über die Admin-API liest oder schreibt. Die Route zum Starten einer Synchronisation und die Webhook-URL bleiben gleich.
- **Berechtigungen umbenannt**: Die Berechtigungen für diese Daten heißen jetzt `webla_plytix_channel:read` usw. statt `plytix_channel:read`. Das Update stellt vorhandene Rollen um, Benutzer und Integrationen behalten ihre Rechte. Passen Sie Skripte an, die Rollen mit den alten Namen anlegen.
- **Datenbanktabellen umbenannt**: Die Tabellen des Plugins heißen jetzt `webla_plytix_*` statt `plytix_*`. Das Update benennt sie um, alle Daten bleiben erhalten.

**Fehlerbehebungen**

- **Deinstallation mit Datenlöschung**: Dateien nicht abgeschlossener Läufe blieben im privaten Dateispeicher des Shops zurück. Jetzt werden sie mit den übrigen Daten des Plugins entfernt.

**Verbesserungen**

- **Erweiterbare Seiten in der Administration**: Die Abschnitte der Plugin-Seiten in der Administration haben jetzt eigene Twig-Blöcke, sodass andere Erweiterungen einzelne Teile überschreiben können.

# 1.2.0

_Veröffentlicht am 2026-12-02_

**Neue Funktionen**

- **Einheiten automatisch erkennen**: Breite, Höhe, Länge und Gewicht haben die Einheit **Automatisch erkennen**. Sie liest die Einheit aus jedem Wert, etwa `100 cm`, `1,5 m` oder `450 g`. Ein Wert ohne Einheit gilt als Millimeter bzw. Kilogramm.
- **Zusatzfelder anlegen**: Auf der Zuordnungsseite nimmt **Neues Zusatzfeld anlegen** eine Bezeichnung und einen Typ auf. Die nächste Synchronisation legt das Feld im Zusatzfeld-Set „Plytix“ an und befüllt es.
- **Mehrere Kategorie-Bezeichnungen**: **Kategorien** nimmt auf der Zuordnungsseite mehrere Bezeichnungen auf, etwa ein Attribut mit der Hauptkategorie und eine Liste weiterer Kategorien. Ein Produkt erhält die Pfade aller dieser Bezeichnungen.
- **Mehrere Kategorien in einem Wert**: Ein Kategoriewert kann mehrere Pfade enthalten, getrennt durch `;`, etwa `Pflanzen & Gräser > Kugeln & mehr; Deko > Vasen`.
- **Fehlende Preise als 0 importieren**: Mit dieser neuen Import-Einstellung wird ein Hauptprodukt ohne Preis mit dem Preis 0 importiert, statt übersprungen zu werden. Ein aktives Produkt mit dem Preis 0 kann im Shop kostenlos gekauft werden.

**Fehlerbehebungen**

- **Kategorien außerhalb der Kategorie-Wurzel**: Ein Hauptprodukt, dessen Kategoriepfade alle außerhalb der **Kategorie-Wurzel im Feed** liegen, erhielt keine Kategorie und keine Meldung. Jetzt erhält es die Warnung `CATEGORY_OUTSIDE_ROOT`.
- **Auswahlleiste auf der Zuordnungsseite**: Die Leiste mit **Auswahl ignorieren** verdeckt nicht mehr die erste Zeile, rutscht nicht mehr nach links und wird nicht mehr abgeschnitten.
- **Lange Namen von Zusatzfeldern**: Lange Namen in einer Auswahl werden mit „…“ gekürzt, statt umzubrechen und abgeschnitten zu werden.
- **Dialog für ungespeicherte Änderungen**: Der Dialog ist breiter, damit seine drei Schaltflächen Platz haben.
- **Zu lange Namen**: Ein Hersteller-, Kategorie- oder Eigenschaftswert mit mehr als 255 Zeichen ließ bei jedem Lauf bis zu 100 Produkte gemeinsam mit dem Fehler `RUN_BATCH_FAILED` scheitern. Jetzt wird der Wert mit der Warnung `MAPPING_FIELD_INVALID` weggelassen und das Produkt importiert.
- **Änderungen in Shopware bei unverändertem Feed**: Ein Lauf wurde übersprungen, solange der Feed unverändert war, auch nach einer Änderung in Shopware, von der der Import abhängt, etwa einem aktivierten Zusatzfeld, einer neuen Sprache oder einem geänderten Steuersatz. Eine solche Änderung führt jetzt zu einem vollständigen Lauf. Deshalb wird auch der erste Lauf nach dem Update nicht übersprungen; er schreibt kein unverändertes Produkt neu.
- **Feeds im falschen Format**: Eine CSV-Datei oder eine HTML-Seite statt NDJSON ergab eine Meldung pro Zeile. Bei einer großen Datei dauerte der Lauf viele Minuten und blockierte den Channel. Jetzt scheitert der Lauf innerhalb von Sekunden und behält die ersten 100 Meldungen jeder Art.
- **Zurückkehrende Produkte**: Ein Produkt, das deaktiviert wurde, weil es im Feed fehlte, blieb inaktiv, wenn es zurückkam und **Aktiv (Status)** nicht zugeordnet ist. Jetzt wird es wieder aktiviert.
- **SKU mit anderer Groß- und Kleinschreibung**: Änderte sich die Schreibweise einer SKU in Plytix, etwa von `abc-1` zu `ABC-1`, scheiterte das Schreiben des Produkts mit `PRODUCT_WRITE_FAILED`. Jetzt wird das Produkt aktualisiert.
- **Channel während eines Laufs löschen**: Wartende Nachrichten des gelöschten Laufs hielten den Message-Worker an und wurden immer wieder erneut versucht. Jetzt werden sie verworfen.
- **SKU ist Pflicht**: Ein Channel ließ sich ohne Feed-Bezeichnung für die SKU speichern, danach scheiterte jeder Lauf mit `CHANNEL_CONFIGURATION_INVALID`. Jetzt verlangt das Speichern eine.
- **Filter auf der Zuordnungsseite**: Bei einem Filter wie **Nicht zugeordnet** verschwand eine Zeile, sobald Sie ihr eine Zuordnung gaben. Jetzt bleibt sie sichtbar, bis Sie den Filter oder die Suche ändern.
- **Von einer Synchronisation angelegte Zusatzfelder**: Nachdem eine Synchronisation ein neues Zusatzfeld angelegt hatte, legte eine Änderung der Bezeichnung in seiner Zeile auf der Zuordnungsseite bei der nächsten Synchronisation ein zweites Feld an, außer Sie hatten die Seite vorher neu geladen. Jetzt lädt die Seite die Zusatzfelder nach jeder Synchronisation neu.

**Verbesserungen**

- **Eine Stelle für die Feldzuordnung**: Die Karte **Feldzuordnung** auf der Channel-Seite enthält nur noch SKU, SKU des Hauptprodukts, SKUs der Varianten, Name und Preis. Beschreibung, Kurzbeschreibung, EAN / GTIN, Hersteller, Kategorien, Vorschaubild, Bilder, maximale Bestellmenge und Cross-Selling sind Produktfelder auf der Zuordnungsseite. Vorhandene Zuordnungen bleiben erhalten. Auf der Zuordnungsseite nimmt jedes Feld eine Bezeichnung auf, eine neue Liste, bei der die erste Bezeichnung mit Wert gewinnt, lässt sich dort also nicht mehr anlegen; vorhandene Listen bleiben.
- **Übersetzungen auf der Zuordnungsseite**: Setzen Sie eine Feed-Bezeichnung auf **Übersetzung** und wählen Sie die Sprache aus den Sprachen Ihres Shops und das Textfeld. Das ersetzt die Eingabe **Locale** auf der Channel-Seite.

# 1.1.0

_Veröffentlicht am 2026-11-30_

**Neue Funktionen**

- **Aktiv-Status auf der Zuordnungsseite**: Mit dem Produktfeld **Aktiv (Status)** ordnen Sie eine beliebige Feed-Bezeichnung dem Aktiv-Zustand Ihrer Produkte zu. Haken Sie die Feed-Werte an, die ein Produkt aktiv machen; alle anderen Werte machen es inaktiv. Die Einstellung **Statuswerte für aktive Produkte** auf der Channel-Seite ist hierher umgezogen.

**Fehlerbehebungen**

- **Statuswerte ohne Groß- und Kleinschreibung**: Ein Statuswert wie `Active` passt jetzt auch zu `active` im Feed, wie bei den Steuersatz-Werten. Bisher wurde das Produkt bei abweichender Schreibung inaktiv.

**Verbesserungen**

- **Breitere Zuordnungsseite**: Die Zuordnungsseite nutzt mehr Platz, die Felder für Produktfelder, Steuersätze und Zusatzfelder sind nicht mehr gedrängt.

# 1.0.0

_Veröffentlicht am 2026-11-25_

**Neue Funktionen**

- **Plytix-Channels**: Mehrere NDJSON-Channels aus Plytix lassen sich anbinden, jeder mit eigener Feed-URL, eigenen Verkaufskanälen, eigenem Steuersatz, eigener Währung und Feldzuordnung.
- **Produkte und Varianten**: Import von Einzelprodukten, Hauptprodukten und Varianten. Dreistufige Plytix-Hierarchien werden auf die zwei Ebenen von Shopware abgebildet, gleiche Werte erben Varianten vom Hauptprodukt.
- **Feldzuordnung**: Frei einstellbare Zuordnung der Plytix-Ausgabe-Bezeichnungen zu Shopware-Feldern, Variantenoptionen, Eigenschaften und Übersetzungen. Die Felder bieten die Bezeichnungen der letzten Synchronisation zur Auswahl an.
- **Zugehörige Daten**: Kategorien, Hersteller, Eigenschaften, Bilder und Cross-Selling werden angelegt und zugeordnet. Bilder werden im Hintergrund geladen, jede URL nur einmal.
- **Synchronisation**: Start per Klick, nach Zeitplan, per Plytix-Webhook oder über den Konsolenbefehl `plytix:channel:sync`. Unveränderte Feeds und Produkte werden übersprungen.
- **Webhook während eines Laufs**: Ein Webhook-Aufruf, der auf einen laufenden Lauf trifft, wird gemerkt. Nach dem Ende des Laufs startet automatisch ein weiterer.
- **Entfernungen**: Optional werden Produkte deaktiviert, die nicht mehr im Feed stehen, geschützt durch eine einstellbare Sicherheitsgrenze.
- **Protokoll**: Jeder Lauf zeigt Status, Fortschritt und Zähler. Probleme lassen sich nach Schweregrad, Code und SKU filtern. Läufe werden nach 180 Tagen automatisch gelöscht.
- **Zuordnungsseite**: Variantenoptionen und Eigenschaften ordnen Sie auf einer eigenen Seite zu. Sie listet alle Bezeichnungen Ihres Feeds mit Beispielwerten, Anzahl der Datensätze und einem Vorschlag, mit Suche, Filter und Sammel-Ignorieren. **Speichern und synchronisieren** startet eine Synchronisation, die die Zuordnung auf alle Produkte anwendet; läuft gerade eine, folgt die neue direkt danach. **Speichern** allein wendet sie mit der nächsten Synchronisation an.
- **Bestehende Eigenschaftsgruppen**: Variantenoptionen und Eigenschaften lassen sich einer bestehenden Eigenschaftsgruppe Ihres Shops zuordnen, egal wie sie heißt.
- **Ignorierte Bezeichnungen**: Nicht benötigte Bezeichnungen lassen sich ignorieren und erscheinen dann nicht mehr als nicht zugeordnet.
- **Produktfelder**: Feed-Bezeichnungen lassen sich weiteren Produktfeldern von Shopware zuordnen: Abmessungen und Gewicht (mit der Einheit des Feeds), Hersteller-Produktnummer, Kaufeinstellungen und Einheiten, Erscheinungsdatum, Versandkostenfrei, Hervorheben, Abverkauf, Meta-Titel und -Beschreibung, Schlüsselwörter, Such-Schlagwörter und Tags.
- **Zusatzfelder**: Feed-Bezeichnungen lassen sich bestehenden Zusatzfeldern von Produkten zuordnen.
- **Mehrere Verkaufskanäle**: Ein Channel kann mehrere Verkaufskanäle haben, jeden mit der Einstiegskategorie für seine Kategorien. Entfernen Sie einen, verschwinden die Produkte daraus.
- **Steuersatz pro Produkt**: Der Steuersatz lässt sich auf der Zuordnungsseite einer Feed-Bezeichnung zuordnen, mit einem Shopware-Steuersatz für jeden Feed-Wert.
- **Meldungen in Ihrer Sprache**: Probleme und Fehler der Läufe erscheinen in der Sprache der Administration. Der Code des Problems bleibt englisch.
- **Ungespeicherte Änderungen**: Channel- und Zuordnungsseite fragen nach, bevor Sie sie mit ungespeicherten Änderungen verlassen oder eine Synchronisation starten.
- **Fehlende Variantenoptionen**: Zuordnungsseite und jeder Lauf warnen, wenn der Feed Varianten hat, aber keine Variantenoption zugeordnet ist.
- **Kompatibilität**: Eine Version für Shopware 6.5.7 bis 6.7.
