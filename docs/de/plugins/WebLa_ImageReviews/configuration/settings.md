# Konfigurationseinstellungen

Dieses Dokument beschreibt alle verfügbaren Einstellungen für **Bilder in Produktbewertungen**.

**Navigation**: Erweiterungen → Meine Erweiterungen → Bilder in Produktbewertungen → Konfigurieren

Alle Einstellungen können pro Verkaufskanal überschrieben werden – nutzen Sie dazu oben im Konfigurationsdialog die Verkaufskanal-Auswahl.

---

## Bewertung Datei-Upload Konfiguration

### Optionaler Ziel-Medienordner

| Eigenschaft      | Wert                                      |
| ---------------- | ----------------------------------------- |
| **Typ**          | Auswahl (Medienordner)                    |
| **Standard**     | Leer (Ordner „Image Reviews" wird genutzt) |
| **Erforderlich** | Nein                                      |

**Beschreibung**: Bei der Installation legt das Plugin einen eigenen Medienordner „Image Reviews" an. In diesem Ordner werden alle von Kunden hochgeladenen Bewertungsbilder abgelegt. Setzen Sie diese Option nur, wenn Sie die Uploads stattdessen in einen anderen bereits vorhandenen Ordner umleiten möchten.

**Anwendungsbeispiel**: Sie verwalten Ihre Medien bereits in einer eigenen Ordnerstruktur und möchten, dass Bewertungsbilder dort abgelegt werden – z. B. in einem Ordner „Kundeninhalte".

---

### Hintergrundbild der Kachel „Beitrag hochladen" in der Bewertungsgalerie

| Eigenschaft      | Wert          |
| ---------------- | ------------- |
| **Typ**          | Medienauswahl |
| **Standard**     | Leer          |
| **Erforderlich** | Nein          |

**Beschreibung**: Wählen Sie ein Bild aus der Medienverwaltung als Hintergrund der Kachel „Beitrag hochladen". Die Kachel erscheint in der Galerie neben den Kundenbildern, sobald das Produkt mindestens eine freigegebene Bewertung mit Bild hat.

**Anwendungsbeispiel**: Ein Banner, das Kunden motiviert, eigene Produktfotos mit ihrer Bewertung hochzuladen.

---

### Hintergrundbild, wenn keine Bewertungsbilder vorhanden sind

| Eigenschaft      | Wert          |
| ---------------- | ------------- |
| **Typ**          | Medienauswahl |
| **Standard**     | Leer          |
| **Erforderlich** | Nein          |

**Beschreibung**: Wählen Sie ein Bild, das auf der Produktseite im Tab „Beschreibung" unterhalb der Produktbeschreibung angezeigt wird, solange das Produkt keine freigegebene Bewertung mit Bild hat.

**Anwendungsbeispiel**: Ein dezentes Platzhalter-Bild oder eine Grafik mit dem Hinweis „Noch keine Kundenfotos verfügbar".

---

### Bilder aller Varianten in Galerie anzeigen

| Eigenschaft      | Wert   |
| ---------------- | ------ |
| **Typ**          | Schalter |
| **Standard**     | Aus    |
| **Erforderlich** | Nein   |

**Beschreibung**: Wenn aktiviert, werden in der Galerie auf der Produktseite nicht nur die Bilder zur aktuell angezeigten Produktvariante angezeigt, sondern Bilder aus Bewertungen **aller** Varianten desselben Produkts.

**Optionen**:
- `Aus`: Nur Bilder zu Bewertungen der aktuell ausgewählten Variante werden angezeigt.
- `An`: Bilder aus Bewertungen aller Varianten werden gemeinsam angezeigt.

**Anwendungsbeispiel**: Bei Produkten mit vielen Farb- oder Größenvarianten möchten Sie allen Besuchern die gesamte Bildvielfalt zeigen, unabhängig davon, welche Variante gerade ausgewählt ist.

---

## Verkaufskanal-spezifische Einstellungen

| Einstellung                          | Geltungsbereich  |
| ------------------------------------ | ---------------- |
| Optionaler Ziel-Medienordner         | Pro Verkaufskanal |
| Hintergrundbild „Beitrag hochladen"  | Pro Verkaufskanal |
| Hintergrundbild ohne Bewertungsbilder | Pro Verkaufskanal |
| Bilder aller Varianten anzeigen      | Pro Verkaufskanal |

---

## Empfohlene Konfigurationen

### Für Shops mit vielen Produktvarianten

| Einstellung                      | Empfohlener Wert |
| -------------------------------- | ---------------- |
| Bilder aller Varianten anzeigen  | An               |

### Für Shops mit zentraler Medienorganisation

| Einstellung                  | Empfohlener Wert                    |
| ---------------------------- | ----------------------------------- |
| Optionaler Ziel-Medienordner | Eigener Ordner (z. B. „Kundeninhalte") |
