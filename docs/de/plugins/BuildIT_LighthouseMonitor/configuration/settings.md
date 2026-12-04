# Konfigurationseinstellungen

Dieses Dokument beschreibt alle verfügbaren Einstellungen für Lighthouse Monitor.

**Navigation**: Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren

---

## Lighthouse Monitor Einstellungen

### Aktiv für diesen Verkaufskanal

| Eigenschaft      | Wert      |
| ---------------- | --------- |
| **Typ**          | Schalter  |
| **Standard**     | Aktiv     |
| **Erforderlich** | Nein      |

**Beschreibung**: Legt fest, ob der Verkaufskanal geprüft wird. Für ausgeschaltete Verkaufskanäle schickt das Plugin keine Anfragen an Google und speichert keine Ergebnisse.

**Anwendungsbeispiel**: Schalten Sie die Prüfung für Test- oder Staging-Kanäle aus, die Google nicht erreichen kann.

---

### Prüfintervall

| Eigenschaft      | Wert     |
| ---------------- | -------- |
| **Typ**          | Auswahl  |
| **Standard**     | Täglich  |
| **Erforderlich** | Nein     |

**Beschreibung**: Wie viel Zeit zwischen zwei Prüfungen eines Verkaufskanals mindestens vergehen soll.

**Optionen**:
- `Alle 6 Stunden`
- `Alle 12 Stunden`
- `Täglich`
- `Jeden zweiten Tag`
- `Jede Woche`
- `Jede zweite Woche`

**Anwendungsbeispiel**: Nach einem Relaunch oder größeren Theme-Änderungen hilft ein kurzes Intervall, Veränderungen schnell zu sehen. Im Normalbetrieb reicht **Täglich**.

---

### Durchzuführende Tests

| Eigenschaft      | Wert            |
| ---------------- | --------------- |
| **Typ**          | Mehrfachauswahl |
| **Standard**     | Keine Auswahl   |
| **Erforderlich** | Ja              |

**Beschreibung**: Die Lighthouse-Kategorien, die geprüft werden. Jede Kategorie ist eine eigene Anfrage an Google. Solange nichts ausgewählt ist, findet keine Prüfung statt.

**Optionen**:
- `Barrierefreiheit`: Wie gut Ihre Seite mit Screenreadern und ohne Maus nutzbar ist
- `Best Practices`: Sicherheit und moderne Webstandards
- `Leistung`: Ladezeit und Reaktionsgeschwindigkeit (Performance)
- `SEO`: Grundlagen für die Auffindbarkeit in Suchmaschinen

**Anwendungsbeispiel**: Wenn Sie nur die Ladezeit beobachten möchten, wählen Sie nur **Leistung**. Das spart API-Kontingent.

---

### Geräte-Strategie

| Eigenschaft      | Wert     |
| ---------------- | -------- |
| **Typ**          | Auswahl  |
| **Standard**     | Desktop  |
| **Erforderlich** | Nein     |

**Beschreibung**: Ob Google die Seite als Mobil- oder als Desktop-Ansicht bewertet.

**Optionen**:
- `Mobil`: Simuliert ein Smartphone mit langsamerer Verbindung. Die Werte fallen meist niedriger aus.
- `Desktop`: Simuliert einen Desktop-Rechner

**Anwendungsbeispiel**: Wenn der Großteil Ihrer Besucher mobil einkauft, wählen Sie **Mobil**.

---

## Erweiterte Einstellungen

### Wie viele Aufzeichnungen aus der Vergangenheit sollten aufbewahrt werden?

| Eigenschaft      | Wert  |
| ---------------- | ----- |
| **Typ**          | Zahl  |
| **Standard**     | 5     |
| **Erforderlich** | Nein  |

**Beschreibung**: Wie viele Prüfergebnisse je Verkaufskanal gespeichert bleiben. Ältere Ergebnisse löscht das Plugin vor jeder neuen Prüfung.

**Anwendungsbeispiel**: Die Trendpfeile vergleichen nur die letzten beiden Ergebnisse. Ein höherer Wert ist nur nötig, wenn Sie die Ergebnisse anderweitig auswerten.

---

### API Key

| Eigenschaft      | Wert  |
| ---------------- | ----- |
| **Typ**          | Text  |
| **Standard**     | leer  |
| **Erforderlich** | Nein, aber empfohlen |

**Beschreibung**: Ihr API-Key für die Google PageSpeed Insights API. Ohne Key laufen die Anfragen über ein Kontingent, das sich alle Nutzer ohne Key teilen und das häufig ausgeschöpft ist. Die Prüfung speichert dann den Wert 0. Der Key ist kostenlos, Google begrenzt aber auch mit Key die Anzahl der Anfragen pro Tag.

Mit **API Key testen** schickt das Plugin eine Testanfrage an Google und zeigt an, ob der Key gültig ist. Der Test erfordert das Recht, Einstellungen zu bearbeiten. Ohne dieses Recht meldet er **API-Key ist ungültig**, auch wenn der Key stimmt.

So erhalten Sie einen Key: [Google PageSpeed Insights – API-Key](https://developers.google.com/speed/docs/insights/v5/get-started#APIKey)

---

## Verkaufskanal-spezifische Einstellungen

Alle Einstellungen lassen sich für alle Verkaufskanäle gemeinsam oder für jeden Verkaufskanal einzeln festlegen. Wählen Sie dazu oben in der Konfiguration den Verkaufskanal aus.

| Einstellung                     | Geltungsbereich                |
| ------------------------------- | ------------------------------ |
| Aktiv für diesen Verkaufskanal  | Global oder pro Verkaufskanal  |
| Prüfintervall                   | Global oder pro Verkaufskanal  |
| Durchzuführende Tests           | Global oder pro Verkaufskanal  |
| Geräte-Strategie                | Global oder pro Verkaufskanal  |
| Aufbewahrte Aufzeichnungen      | Global oder pro Verkaufskanal  |
| API Key                         | Global oder pro Verkaufskanal  |

---

## Empfohlene Konfigurationen

### Für den Normalbetrieb

| Einstellung            | Empfohlener Wert                              |
| ---------------------- | --------------------------------------------- |
| Prüfintervall          | Täglich                                       |
| Durchzuführende Tests  | Alle vier Kategorien                          |
| Geräte-Strategie       | Mobil                                         |
| API Key                | Eigener Key                                   |

### Nach einem Relaunch oder Theme-Update

| Einstellung            | Empfohlener Wert                              |
| ---------------------- | --------------------------------------------- |
| Prüfintervall          | Alle 6 Stunden                                |
| Durchzuführende Tests  | Leistung                                      |
| API Key                | Eigener Key                                   |
