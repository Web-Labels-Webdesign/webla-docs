**Änderungsprotokoll — Lighthouse Monitor**

Alle wichtigen Änderungen an Lighthouse Monitor für Endbenutzer.

---

# 4.1.0

_Veröffentlicht am 2026-12-03_

**Neue Funktionen**

- **Shopware 6.6 und 6.7**: Eine Version unterstützt jetzt Shopware 6.6 und 6.7

**Verbesserungen**

- **Konfiguration**: Klarere Bezeichnungen („Geräte-Strategie“, „Aktiv für diesen Verkaufskanal“) und ein Tippfehler im Prüfintervall korrigiert
- **Administration**: Die Meldungen beim API-Key-Test sind jetzt korrekt formuliert („API-Key ist gültig/ungültig“)

**Fehlerbehebungen**

- **Deaktivierte Verkaufskanäle**: Verkaufskanäle, bei denen „Aktiv für diesen Verkaufskanal“ ausgeschaltet ist, speichern nicht mehr bei jedem Lauf ein Ergebnis mit lauter Nullen
- **Logs**: Der API-Key erscheint nicht mehr im Klartext im Shopware-Log, wenn eine Anfrage an Google fehlschlägt
- **API Key testen**: Der Test erfordert jetzt das Recht, Einstellungen zu bearbeiten

**Breaking Changes**

- **PWA entfernt**: Google hat die PWA-Kategorie aus Lighthouse entfernt, die PageSpeed Insights API liefert dafür keinen Wert mehr. Die Option PWA und die PWA-Kachel entfallen. Eine gespeicherte PWA-Auswahl wird ignoriert, Sie müssen nichts tun.

---

# 4.0.0

_Veröffentlicht am 2025-07-20_

**Neue Funktionen**

- **Shopware 6.7**: Unterstützung für Shopware 6.7

---

# 3.0.0

_Veröffentlicht am 2024-12-28_

**Neue Funktionen**

- **Shopware 6.6**: Unterstützung für Shopware 6.6

---

# 2.0.3

_Veröffentlicht am 2024-12-28_

**Verbesserungen**

- **API Key testen**: Die Testanfrage prüft jetzt gegen web-labels.de

---

# 2.0.2

_Veröffentlicht am 2024-12-28_

**Verbesserungen**

- **Veröffentlichung**: Erste Veröffentlichung unter Web Labels

---

# 2.0.1

_Veröffentlicht am 2023-09-04_

**Fehlerbehebungen**

- **Dashboard**: Darstellung der Werte auf dem Dashboard korrigiert

---

# 2.0.0

_Veröffentlicht am 2023-06-13_

**Neue Funktionen**

- **Shopware 6.5**: Unterstützung für Shopware 6.5

---

# 1.0.5

_Veröffentlicht am 2022-10-13_

**Verbesserungen**

- **Dashboard**: Überarbeitete Darstellung auf dem Dashboard

---

# 1.0.4

_Veröffentlicht am 2022-10-12_

**Verbesserungen**

- **Verkaufskanäle**: Verbesserte Auswahl der geprüften Verkaufskanäle

---

# 1.0.3

_Veröffentlicht am 2022-10-10_

**Verbesserungen**

- **Verkaufskanäle**: Verbesserte Auswahl der geprüften Verkaufskanäle

---

# 1.0.2

_Veröffentlicht am 2022-10-10_

**Neue Funktionen**

- **API-Key testen**: Button zum Prüfen des API-Keys in der Konfiguration

---

# 1.0.1

_Veröffentlicht am 2022-10-07_

**Verbesserungen**

- **Verkaufskanäle**: Verbesserte Auswahl der geprüften Verkaufskanäle

---

# 1.0.0

_Veröffentlicht am 2022-10-06_

**Neue Funktionen**

- **Erste Version**: Lighthouse-Werte je Verkaufskanal auf dem Dashboard
