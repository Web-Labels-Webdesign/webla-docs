# Anleitungen

Schritt-für-Schritt-Workflows für häufige Aufgaben mit Tag Cross-Selling.

---

## Wie das Plugin funktioniert

```
Kunde öffnet Produktseite → Plugin prüft die Tags des Produkts → Cross-Sellings dieser Tags erscheinen
```

---

## Häufige Workflows

### Anleitung: Cross-Selling für eine Produktserie einrichten

**Ziel**: Alle Geräte einer Serie zeigen dasselbe Zubehör.

**Voraussetzungen**: Eine dynamische Produktgruppe mit dem Zubehör ist vorhanden.

1. Öffnen Sie `Einstellungen → Tags`, legen Sie den Tag „Akkuschrauber 18V“ an und speichern Sie ihn.
2. Klicken Sie beim Tag auf **⋯ → Tag bearbeiten**.
3. Wählen Sie im Reiter **Zuweisungen** die Geräte der Serie aus.
4. Wechseln Sie in den Reiter **Cross-Selling** und tragen Sie den Titel „Passende Akkus“ ein.
5. Wählen Sie als Typ **Dynamische Produktgruppe** und danach die Produktgruppe mit dem Zubehör.
6. Legen Sie Sortierung und Produktlimit fest und klicken Sie auf **Speichern**.

**Ergebnis**: Jede Produktseite der Serie zeigt die Akkus. Neue Geräte benötigen nur noch den Tag.

---

### Anleitung: Einzelne Produkte in fester Reihenfolge empfehlen

**Ziel**: Sie bestimmen selbst, welche Produkte an welcher Stelle stehen.

1. Öffnen Sie den Tag unter `Einstellungen → Tags` und wechseln Sie in den Reiter **Cross-Selling**.
2. Wählen Sie als Typ **Manuelle Zuweisung**.
3. Suchen Sie die Produkte und fügen Sie sie hinzu.
4. Ordnen Sie sie in der Tabelle über die Pfeile in der Spalte **Position**.
5. Klicken Sie auf **Speichern**.

**Ergebnis**: Der Slider zeigt die Produkte in Ihrer Reihenfolge, solange die zufällige Reihenfolge deaktiviert ist.

---

### Anleitung: Mehrere Tag-Cross-Sellings sortieren

**Ziel**: Ein Produkt mit den Tags „Zubehör“ und „Pflege“ soll zuerst das Zubehör zeigen.

1. Tragen Sie beim Cross-Selling des Tags „Zubehör“ die **Position** `1` ein und speichern Sie.
2. Tragen Sie beim Tag „Pflege“ die **Position** `2` ein und speichern Sie.

**Ergebnis**: Das Zubehör steht vor den Pflegeprodukten.

---

### Anleitung: Einen Tag-Tab vor das Shopware-Cross-Selling stellen

**Ziel**: Der Tab des Tag-Cross-Sellings steht vor dem Cross-Selling, das direkt am Produkt hinterlegt ist.

1. Öffnen Sie `Erweiterungen → Meine Erweiterungen` und klicken Sie beim Plugin auf **⋯ → Konfigurieren**.
2. Wählen Sie als Position `Als separater Tab`.
3. Aktivieren Sie **Shopware- und Tag-Cross-Selling-Tabs gemeinsam nach Position sortieren** und klicken Sie auf **Speichern**.
4. Tragen Sie beim Cross-Selling des Tags die **Position** `1` ein und speichern Sie.
5. Tragen Sie beim Cross-Selling am Produkt die **Position** `2` ein und speichern Sie.

**Ergebnis**: Der Tag-Tab steht vorn und ist beim Öffnen der Produktseite ausgewählt.

---

### Anleitung: Empfehlungen bei jedem Aufruf mischen

**Ziel**: Aus einer großen Produktgruppe sehen Kunden immer wieder andere Produkte.

1. Öffnen Sie `Erweiterungen → Meine Erweiterungen` und klicken Sie beim Plugin auf **⋯ → Konfigurieren**.
2. Aktivieren Sie **Produktreihenfolge in den Tag-Cross-Sellings randomisieren**.
3. Klicken Sie auf **Speichern**.

**Ergebnis**: Die Produkte wechseln bei jedem Seitenaufruf. Die Einstellung gilt für alle Tag-Cross-Sellings des Verkaufskanals.

---

### Anleitung: Cross-Selling vorübergehend ausblenden

1. Öffnen Sie den Tag unter `Einstellungen → Tags` und wechseln Sie in den Reiter **Cross-Selling**.
2. Schalten Sie **Aktiv** aus und klicken Sie auf **Speichern**.

**Ergebnis**: Das Cross-Selling verschwindet aus dem Shop. Alle Einstellungen bleiben erhalten.

---

## Was Sie vermeiden sollten

- ❌ **Einen Tag löschen, um sein Cross-Selling auszublenden**: Das Cross-Selling wird dabei mitgelöscht. Schalten Sie stattdessen **Aktiv** aus.
- ❌ **Die getaggten Produkte in die eigene Produktgruppe aufnehmen**: Das angesehene Produkt empfiehlt sich dann selbst.
- ❌ **Bei der Deinstallation die Daten löschen, wenn Sie das Plugin später wieder nutzen möchten**: Alle Tag-Cross-Sellings gehen dabei verloren.
