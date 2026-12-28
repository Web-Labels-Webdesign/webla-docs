**Änderungsprotokoll – UTM Source - Marketing Parameter**

Alle wichtigen Änderungen an UTM Source - Marketing Parameter für Endbenutzer.

---

# 5.1.0

_Veröffentlicht am 2026-12-28_

**Neue Funktionen**

- Neue Einstellung „Cookie-Laufzeit (Tage)“: Die Laufzeit des Tracking-Cookies lässt sich pro Verkaufskanal auf 1 bis 400 Tage festlegen (Standard: 30 Tage)

**Fehlerbehebungen**

- Aufrufe aus dem eigenen Shop werden nicht mehr als Referrer gespeichert und verhindern nicht mehr, dass ein späterer Klick auf eine Anzeige erfasst wird
- Der erste Kontakt bleibt erhalten, wenn Kunden der erneuten Cookie-Abfrage zustimmen

**Hinweis**

- Ab Shopware 6.7.3 löst eine Änderung der Cookie-Laufzeit bei allen Besuchern eine neue Cookie-Abfrage aus

---

# 5.0.1

_Veröffentlicht am 2026-11-30_

**Fehlerbehebungen**

- Der Cookie-freie Modus erfasst jetzt den Referrer externer Traffic-Quellen; Aufrufe aus dem eigenen Shop werden ignoriert
- Ein fehlgeschlagener Kunden-Login speichert keine E-Mail-Adresse mehr, und sein Referrer landet nicht mehr in der Bestellung eines anderen Kunden
- Die Bestellbestätigung bricht nicht mehr ab, wenn das Tracking-Cookie ungültige Daten enthält
- Die Einstellung „Aufzeichnung des Referrers, ohne einen Cookie zu setzen“ wird jetzt pro Verkaufskanal angewendet
- Destruktive Datenbank-Migrationen versuchen nicht mehr, die Plugin-Tabellen zu löschen
- Texte in der Administration korrigiert (englische Spalte „Title“, „Betriebssystem“)

**Verbesserungen**

- Schnellere Storefront-Seitenaufrufe: Session-Abfragen nutzen neue Datenbank-Indizes, Bots und Hintergrund-Anfragen werden übersprungen
- Das Tracking-Cookie wird mit SameSite=Lax und unter HTTPS mit dem Secure-Flag gesetzt
- Service-Konfiguration auf YAML umgestellt und für Shopware 6.8 veraltete Schnittstellen ersetzt
- Code nach den Shopware-Coding-Standards formatiert

---

# 5.0.0

_Veröffentlicht am 2026-02-02_

**Neue Funktionen**

- **Unified Branch Struktur**: Migration zu einer vereinfachten Code-Struktur für bessere Wartbarkeit
- **UTM Handler Kernfunktionalität**: Vollständige Session-Verwaltung und automatische Bereinigungsaufgaben

**Verbesserungen**

- **Plug-and-Play JavaScript**: Verbesserte JS-Kompatibilität über Shopware 6.5, 6.6 und 6.7 hinweg
- **Sicherheitsverbesserungen**: Behebung kritischer Sicherheits- und Stabilitätsprobleme

---

# 4.0.1

_Veröffentlicht am 2025-08-04_

**Fehlerbehebungen**

- **Session-Verwaltung**: Verbesserungen bei der Session-Verwaltung und der Bereinigungsaufgabe

---

# 4.0.0

_Veröffentlicht am 2025-07-21_

**Wichtige Änderungen**

- **Shopware 6.7 Unterstützung**: Vollständige Kompatibilität mit Shopware 6.7

---

# 3.0.2

**Änderungen**

- **Shopware 6.6 Unterstützung**: Legacy-Branch für Shopware 6.6

---

# 2.0.1

_Veröffentlicht am 2023-08-01_

**Fehlerbehebungen**

- **Null-Werte**: Verhindert das Speichern von "null"-Werten in der Datenbank

---

# 2.0.0

_Veröffentlicht am 2023-06-09_

**Neue Funktionen**

- **Shopware 6.5 Unterstützung**: Kompatibilität mit Shopware 6.5 hinzugefügt

---

# 1.1.30

_Veröffentlicht am 2023-02-14_

**Änderungen**

- **Cookie-Gültigkeit**: Cookie-Ablaufzeit auf 30 Tage erhöht für bessere Erfassung bei längeren Kaufentscheidungen

---

# 1.1.29

_Veröffentlicht am 2022-11-24_

**Fehlerbehebungen**

- **Doppelte Einträge**: Problem mit doppelten Datenbankeinträgen behoben

---

# 1.1.28

_Veröffentlicht am 2022-11-08_

**Fehlerbehebungen**

- **Bearbeitungsprobleme**: Hotfix für Probleme beim Bearbeiten von Einträgen

---

# 1.1.27

_Veröffentlicht am 2022-11-08_

**Fehlerbehebungen**

- **Bearbeitungsprobleme**: Hotfix für Probleme beim Bearbeiten von Einträgen

---

# 1.1.26

_Veröffentlicht am 2022-11-03_

**Fehlerbehebungen**

- **String-Vergleich**: Hotfix für String-Vergleich beim Speichern

---

# 1.1.25

_Veröffentlicht am 2022-10-29_

**Änderungen**

- **Vererbungsreihenfolge**: Geänderte Reihenfolge zwischen Bestellung und UTM-Daten

---

# 1.1.24

_Veröffentlicht am 2022-10-15_

**Neue Funktionen**

- **Geräteerkennung**: Erfassung von Gerätetyp, Browser und Betriebssystem hinzugefügt

---

# 1.1.22

_Veröffentlicht am 2022-08-22_

**Fehlerbehebungen**

- **Referrer bei Login**: Falscher Referrer bei Registrierung oder Anmeldung des Benutzers behoben

---

# 1.1.21

_Veröffentlicht am 2022-07-14_

**Neue Funktionen**

- **Session-Tabelle**: Neue Tabelle zur Speicherung von Referrern ohne Cookie
- **Geplante Aufgabe**: Automatische Bereinigung alter Einträge in der Session-Tabelle
- **Konfigurationsoptionen**: Einstellungen für Session-Handling und Bereinigungsintervall

---

# 1.1.20

_Veröffentlicht am 2022-07-13_

**Änderungen**

- **Template-Vererbung**: 'extends' durch 'sw_extends' ersetzt für bessere Shopware-Kompatibilität

---

# 1.1.19

_Veröffentlicht am 2022-06-22_

**Erstveröffentlichung**

- Initiale Version des Plugins

---

**Versionsübersicht**

| Version | Veröffentlichung | Highlights                                |
| ------- | ---------------- | ----------------------------------------- |
| 5.1.0   | 2026-12-28   | Einstellbare Cookie-Laufzeit, Referrer-Fehlerbehebung |
| 5.0.1   | 2026-11-30   | Fehlerbehebungen, Cookie-freier Referrer, Indizes |
| 5.0.0   | 2026-02-02       | Unified Branch, SW 6.5-6.7 Kompatibilität |
| 4.0.1   | 2025-08-04       | Session-Verwaltung verbessert             |
| 4.0.0   | 2025-07-21       | Shopware 6.7 Unterstützung                |
| 3.0.2   | -                | Shopware 6.6 Unterstützung                |
| 2.0.0   | 2023-06-09       | Shopware 6.5 Unterstützung                |
| 1.1.24  | 2022-10-15       | Geräteerkennung hinzugefügt               |
| 1.1.21  | 2022-07-14       | Cookie-loses Tracking eingeführt          |

---

**Upgrade-Hinweise**

**Upgrade auf 5.0.0**

Diese Version vereinheitlicht die Code-Basis für alle unterstützten Shopware-Versionen (6.5, 6.6, 6.7). Ein direktes Upgrade von vorherigen Versionen ist möglich. Nach dem Update:

1. Cache leeren
2. Plugin-Einstellungen überprüfen
3. Testbestellung durchführen

**Kompatibilität**

| Plugin-Version | Shopware-Version | PHP-Version |
| -------------- | ---------------- | ----------- |
| 5.1.x          | 6.5.0 - 6.7.x    | 8.1+        |
| 5.0.x          | 6.5.0 - 6.7.x    | 8.1+        |
| 4.0.x          | 6.7.x            | 8.1+        |
| 3.0.x          | 6.6.x            | 8.1+        |
| 2.0.x          | 6.5.x            | 8.1+        |
