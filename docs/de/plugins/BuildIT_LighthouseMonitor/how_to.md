# Anleitungen

Schritt-für-Schritt-Anleitungen für typische Aufgaben mit Lighthouse Monitor.

---

## Monitoring zum ersten Mal einrichten

**Ziel**: Ihr Shop wird täglich geprüft und die Werte erscheinen auf dem Dashboard.

1. Erstellen Sie einen kostenlosen API-Key für die PageSpeed Insights API: [Google PageSpeed Insights – API-Key](https://developers.google.com/speed/docs/insights/v5/get-started#APIKey)
2. Öffnen Sie **Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren**
3. Lassen Sie oben **Alle Verkaufskanäle** ausgewählt
4. Wählen Sie unter **Durchzuführende Tests** alle vier Kategorien aus
5. Stellen Sie **Prüfintervall** auf **Täglich** und **Geräte-Strategie** auf **Mobil** oder **Desktop**
6. Tragen Sie unter **Erweiterte Einstellungen** den API-Key ein und klicken Sie auf **API Key testen**
7. Klicken Sie auf **Speichern**

**Ergebnis**: Spätestens beim nächsten Lauf der geplanten Aufgabe (alle 25 Minuten) wird jeder aktive Verkaufskanal geprüft. Danach erscheint auf dem Dashboard der Bereich **Lighthouse-Ergebnisse**.

---

## Einen Verkaufskanal von der Prüfung ausnehmen

**Ziel**: Ein Test- oder Staging-Kanal soll nicht geprüft werden.

1. Öffnen Sie **Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren**
2. Wählen Sie oben den Verkaufskanal aus
3. Schalten Sie **Aktiv für diesen Verkaufskanal** aus
4. Klicken Sie auf **Speichern**

**Ergebnis**: Für diesen Verkaufskanal schickt das Plugin keine Anfragen mehr an Google und speichert keine neuen Ergebnisse.

---

## Einen Verkaufskanal mobil, die anderen am Desktop prüfen

**Ziel**: Unterschiedliche Strategien je Verkaufskanal, zum Beispiel Mobil für den B2C-Shop und Desktop für ein B2B-Portal.

1. Öffnen Sie **Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren**
2. Stellen Sie unter **Alle Verkaufskanäle** die **Geräte-Strategie** auf **Desktop** und speichern Sie
3. Wählen Sie oben den B2C-Verkaufskanal aus
4. Stellen Sie dort die **Geräte-Strategie** auf **Mobil** und speichern Sie

**Ergebnis**: Der B2C-Kanal wird mobil geprüft, alle anderen am Desktop.

---

## Fehlerbehebung: Alle Werte stehen auf 0

**Ziel**: Herausfinden, warum keine echten Werte ankommen.

1. Prüfen Sie unter **Durchzuführende Tests**, ob die Kategorien ausgewählt sind. Nicht ausgewählte Kategorien zeigen immer 0.
2. Testen Sie den API-Key mit **API Key testen**. Ohne gültigen Key ist das gemeinsame Kontingent bei Google häufig ausgeschöpft.
3. Prüfen Sie, ob Google die erste Domain des Verkaufskanals erreichen kann. Lokale Adressen (`localhost`), interne Hosts oder passwortgeschützte Shops kann Google nicht testen.
4. Sehen Sie im Shopware-Log nach Fehlern mit dem Text `runPagespeed`. Die Meldung von Google nennt meist die Ursache.

**Ergebnis**: Nach der Korrektur zeigt die nächste Prüfung echte Werte. Sie kommt, sobald das Prüfintervall seit der letzten Prüfung vergangen ist.
