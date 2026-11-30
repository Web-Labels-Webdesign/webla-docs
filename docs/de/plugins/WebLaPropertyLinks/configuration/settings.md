# Konfigurationseinstellungen

Dieses Dokument beschreibt alle Einstellungen von Eigenschaftslinks.

**Navigation**: Erweiterungen → Meine Erweiterungen → Eigenschaftslinks → Konfigurieren

Alle Einstellungen lassen sich pro Verkaufskanal festlegen. Wählen Sie dazu oben im Feld **Verkaufskanal** den gewünschten Kanal; ohne Auswahl gelten die Werte für alle Verkaufskanäle.

---

## Plugin Einstellungen

### Plugin für diesen Verkaufskanal aktivieren

| Eigenschaft      | Wert     |
| ---------------- | -------- |
| **Typ**          | Schalter |
| **Standard**     | Aus      |
| **Erforderlich** | Ja       |

**Beschreibung**: Schaltet die Anzeige der Verlinkungen in der Storefront für den gewählten Verkaufskanal ein. Ist der Schalter aus, erscheinen weder Links noch Kacheln, auch nicht im CMS-Block.

---

### Anzeige der Eigenschaften-Verlinkungen als

| Eigenschaft      | Wert    |
| ---------------- | ------- |
| **Typ**          | Auswahl |
| **Standard**     | Links   |
| **Erforderlich** | Nein    |

**Beschreibung**: Legt fest, wie die Verlinkungen automatisch auf der Produktdetailseite erscheinen.

**Optionen**:
- `Links`: Die Eigenschaftsnamen bzw. Ausprägungen in der Eigenschaftstabelle werden zu Links. Pro Eigenschaft wird die Verlinkung mit der höchsten Priorität verwendet.
- `Link-Kacheln`: Über oder unter dem Cross-Selling erscheint ein Slider mit Kacheln (Bild, Titel, Beschreibung, Link-Text).

**Anwendungsbeispiel**: Wählen Sie „Links“, wenn die Produktseite schlicht bleiben soll, und „Link-Kacheln“, wenn Sie Ratgeber oder Beiträge sichtbar bewerben möchten. Einen CMS-Block können Sie unabhängig davon zusätzlich platzieren.

---

### Position der Eigenschaften-Verlinkungen auf der Produktdetailseite

| Eigenschaft      | Wert                   |
| ---------------- | ---------------------- |
| **Typ**          | Auswahl                |
| **Standard**     | Über dem Cross Selling |
| **Erforderlich** | Nein                   |

**Beschreibung**: Position des Kachel-Sliders. Greift nur bei **Link-Kacheln**.

**Optionen**:
- `Über dem Cross Selling`: Slider oberhalb des Cross-Selling-Bereichs.
- `Unter dem Cross Selling`: Slider unterhalb des Cross-Selling-Bereichs.
- `Keine automatische Ausgabe (nur CMS-Block)`: Kein automatischer Slider; die Kacheln erscheinen nur dort, wo Sie den CMS-Block platziert haben.

**Anwendungsbeispiel**: Nutzen Sie „Keine automatische Ausgabe“, wenn Sie die Kacheln ausschließlich über Erlebniswelten steuern und keinen zweiten Slider am Cross-Selling wünschen.

---

### Überschrift der Kacheln am Cross-Selling ausblenden

| Eigenschaft      | Wert     |
| ---------------- | -------- |
| **Typ**          | Schalter |
| **Standard**     | Aus      |
| **Erforderlich** | Nein     |

**Beschreibung**: Blendet die Überschrift des Sliders über bzw. unter dem Cross-Selling aus. Der CMS-Block hat eine eigene Einstellung.

---

### Überschrift der Kacheln am Cross-Selling

| Eigenschaft      | Wert                                                        |
| ---------------- | ----------------------------------------------------------- |
| **Typ**          | Text (pro Sprache übersetzbar)                              |
| **Standard**     | „Das könnte Sie auch interessieren“ / „You might also be interested in“ |
| **Erforderlich** | Nein                                                        |

**Beschreibung**: Text der Überschrift über dem Slider am Cross-Selling. Über das **Globus-Symbol** am Feld bearbeiten Sie den Text je Sprache. Er wird als Textbaustein `webla.propertyLinks.crossSellingHeadline` gespeichert und ist auch unter **Einstellungen → Textbausteine** bearbeitbar.

---

### Nur Verlinkungen mit diesen Tags anzeigen

| Eigenschaft      | Wert              |
| ---------------- | ----------------- |
| **Typ**          | Mehrfachauswahl   |
| **Standard**     | leer (alle)       |
| **Erforderlich** | Nein              |

**Beschreibung**: Beschränkt die automatische Ausgabe (Links in der Tabelle bzw. Kacheln am Cross-Selling) auf Verlinkungen mit mindestens einem der gewählten Tags. Zur Auswahl stehen nur Tags, die an Verlinkungen hängen. Der CMS-Block hat eine eigene Tag-Auswahl.

**Anwendungsbeispiel**: Taggen Sie Pflegehinweise mit „Pflege“ und Ratgeber mit „Ratgeber“. Wählen Sie hier „Pflege“, erscheinen am Cross-Selling nur die Pflegehinweise, während ein CMS-Block die Ratgeber zeigt.

---

## Kachel-Slider am Cross-Selling

Diese Einstellungen gelten für die Kacheln über oder unter dem Cross-Selling. Der CMS-Block hat eigene Einstellungen (siehe [CMS-Block](../usage/cms-block.md)).

| Einstellung                                   | Typ     | Standard | Beschreibung |
| --------------------------------------------- | ------- | -------- | ------------ |
| **Mindestbreite pro Kachel (px)**             | Zahl    | 280      | Daraus berechnet der Slider, wie viele Kacheln nebeneinander passen (100–800). 280 ergibt etwa 4 Kacheln auf dem Desktop, 2 auf dem Tablet, 1 auf dem Smartphone. |
| **Maximale Bildhöhe (px, 0 = unbegrenzt)**    | Zahl    | 300      | Begrenzt die Höhe des Kachelbilds (Format 16:10, wird bei Bedarf beschnitten). Die Kacheln wachsen mit ihrem Inhalt und sind innerhalb eines Sliders gleich hoch. |
| **Maximale Anzahl Kacheln (0 = alle)**        | Zahl    | 12       | Höchstzahl der Kacheln. Sortiert wird nach Priorität, bei gleicher Priorität nach Name. |
| **Navigationspfeile**                         | Auswahl | Außen    | Position der Pfeile: *Außen*, *Innen* oder *Keine*. |
| **Automatisch durchlaufen**                   | Schalter | Aus     | Der Slider blättert automatisch und beginnt nach der letzten Kachel wieder von vorn. |
| **Intervall beim automatischen Durchlaufen (ms)** | Zahl | 5000    | Zeit zwischen zwei Wechseln, nur bei *Automatisch durchlaufen*. Mindestens 1000. |
| **Animationsdauer (ms)**                      | Zahl    | 300      | Dauer der Wechsel-Animation. |
| **Abstand zwischen den Kacheln (px)**         | Zahl    | 16       | Horizontaler Abstand zwischen zwei Kacheln. |

---

## Kachel-Design

Gilt für alle Kacheln (Cross-Selling und CMS-Block). Leere Farbfelder bzw. 0 bei den Schriftgrößen bedeuten: Wert aus dem Theme übernehmen.

| Einstellung                                          | Typ        | Standard | Beschreibung |
| ---------------------------------------------------- | ---------- | -------- | ------------ |
| **Rundung der Kacheln (px)**                         | Zahl       | 12       | Eckenrundung. 0 = eckig. |
| **Farbe Überschrift**                                | Farbwähler | leer     | Farbe des Kachel-Titels. Leer = Überschriftenfarbe des Themes. |
| **Schriftgröße Überschrift (px, 0 = H3 des Themes)** | Zahl       | 0        | Schriftgröße des Kachel-Titels. 0 = H3 des Themes inkl. responsiver Skalierung. |
| **Farbe Text**                                       | Farbwähler | leer     | Farbe der Beschreibung. Leer = Textfarbe des Themes. |
| **Schriftgröße Text (px, 0 = Theme)**                | Zahl       | 0        | Schriftgröße der Beschreibung. 0 = Schriftgröße des Themes. |

> Die Hover-Farbe der Kacheln lässt sich im Theme über die CSS-Variable `--webla-tile-accent` anpassen.

---

## Empfohlene Konfigurationen

### Schlicht: Links in der Eigenschaftstabelle

| Einstellung                              | Empfohlener Wert |
| ---------------------------------------- | ---------------- |
| Plugin für diesen Verkaufskanal aktivieren | An             |
| Anzeige als                              | Links            |

### Ratgeber prominent als Kacheln

| Einstellung                              | Empfohlener Wert       |
| ---------------------------------------- | ---------------------- |
| Plugin für diesen Verkaufskanal aktivieren | An                   |
| Anzeige als                              | Link-Kacheln           |
| Position                                 | Über dem Cross Selling |
| Maximale Anzahl Kacheln                  | 4                      |

### Kacheln nur per Erlebniswelt

| Einstellung                              | Empfohlener Wert                            |
| ---------------------------------------- | ------------------------------------------- |
| Plugin für diesen Verkaufskanal aktivieren | An                                        |
| Anzeige als                              | Links oder Link-Kacheln                     |
| Position                                 | Keine automatische Ausgabe (nur CMS-Block)  |
