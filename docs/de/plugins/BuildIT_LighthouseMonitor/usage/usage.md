# Nutzungsanleitung

Diese Anleitung behandelt alle Funktionen von Lighthouse Monitor.

---

## Admin-Funktionen

### Lighthouse-Ergebnisse im Dashboard

#### Was sie bewirkt

Auf dem Dashboard der Administration erscheint unterhalb der Begrüßung der Bereich **Lighthouse-Ergebnisse**. Er zeigt das letzte Prüfergebnis eines Verkaufskanals:

- je eine Kachel für **Leistung**, **SEO**, **Best Practices** und **Barrierefreiheit** mit einem Wert von 0 bis 100
- unter jedem Wert einen Pfeil: grün nach oben, wenn der Wert seit der vorherigen Prüfung gestiegen ist, rot nach unten, wenn er gefallen ist, grau nach rechts, wenn er gleich geblieben ist
- darunter Datum und Uhrzeit der letzten Prüfung

**Ort**: Dashboard → Lighthouse-Ergebnisse

Der Bereich erscheint erst, wenn mindestens ein Ergebnis gespeichert ist.

#### Verkaufskanal wechseln

1. Öffnen Sie das Dashboard
2. Klicken Sie im Bereich **Lighthouse-Ergebnisse** auf die Auswahl über den Kacheln
3. Wählen Sie den Verkaufskanal, dessen Ergebnisse Sie sehen möchten

Beim Öffnen des Dashboards ist der erste Verkaufskanal ausgewählt, für den Ergebnisse vorliegen.

#### Hinweise zu den Werten

- Kategorien, die Sie unter **Durchzuführende Tests** nicht ausgewählt haben, zeigen den Wert 0.
- Schlägt eine Anfrage an Google fehl (zum Beispiel weil das Kontingent ausgeschöpft ist), speichert das Plugin für diese Kategorie den Wert 0 und schreibt einen Eintrag ins Shopware-Log. Ein API-Key in der Fehlermeldung wird dabei unkenntlich gemacht.
- Lighthouse-Werte schwanken von Messung zu Messung um einige Punkte. Ein einzelner Pfeil nach unten ist noch kein Grund zur Sorge. Achten Sie auf Werte, die über mehrere Prüfungen fallen.

---

### API-Key testen

#### Was sie bewirkt

Der Button **API Key testen** in der Plugin-Konfiguration schickt eine Testanfrage an Google und meldet, ob der eingetragene Key gültig ist.

#### So verwenden Sie die Funktion

1. Öffnen Sie **Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren**
2. Tragen Sie unter **Erweiterte Einstellungen** den Key ein
3. Klicken Sie auf **API Key testen**
4. Oben rechts erscheint **API-Key ist gültig** oder **API-Key ist ungültig**
5. Klicken Sie auf **Speichern**

Die Testanfrage kann bis zu einer Minute dauern.

---

## Automatisierte Abläufe

### Regelmäßige Prüfung

Das Plugin registriert die geplante Aufgabe `buildit.monitor_task`, die alle 25 Minuten läuft. Bei jedem Lauf prüft sie für jeden aktiven Verkaufskanal, ob das eingestellte **Prüfintervall** seit der letzten Prüfung vergangen ist. Nur dann fragt sie Google erneut an.

Getestet wird die erste Domain des Verkaufskanals, in der Regel also die Startseite. Headless-Verkaufskanäle und Kanäle ohne Domain werden übersprungen. Google muss die Domain aus dem Internet erreichen können.

Damit die Prüfung läuft, müssen in Ihrem Shop Scheduled Tasks und die Message Queue verarbeitet werden.

### Aufräumen alter Ergebnisse

Vor jeder Prüfung löscht das Plugin ältere Ergebnisse, sodass je Verkaufskanal nur so viele erhalten bleiben, wie unter **Wie viele Aufzeichnungen aus der Vergangenheit sollten aufbewahrt werden?** eingestellt ist.

### Deinstallation

Wenn Sie das Plugin deinstallieren, ohne **Daten behalten** zu wählen, löscht das Plugin alle gespeicherten Ergebnisse.
