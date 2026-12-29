# Konfigurationseinstellungen

Diese Seite beschreibt die Plugin-Konfiguration und die Felder am Tag.

**Navigation**: Erweiterungen → Meine Erweiterungen → Menü **⋯** beim Plugin → Konfigurieren

---

## Allgemein

Alle Einstellungen können Sie für alle Verkaufskanäle oder für einen einzelnen Verkaufskanal festlegen. Wählen Sie dazu oben auf der Seite den Verkaufskanal aus.

### Position des Tag-Cross-Sellings

| Eigenschaft      | Wert                |
| ---------------- | ------------------- |
| **Typ**          | Auswahl             |
| **Standard**     | Als separater Tab   |
| **Erforderlich** | Nein                |

**Beschreibung**: Legt fest, wo die Tag-Cross-Sellings auf der Produktseite erscheinen.

**Optionen**:

- `Über dem Cross-Selling`: Eigene Slider vor dem Shopware-Cross-Selling.
- `Unter dem Cross-Selling`: Eigene Slider nach dem Shopware-Cross-Selling.
- `Als separater Tab`: Zusätzliche Tabs neben den Shopware-Cross-Sellings.

**Anwendungsbeispiel**: Wählen Sie `Über dem Cross-Selling`, wenn Ihre Tag-Empfehlungen ohne Klick auf einen Tab sichtbar sein sollen.

### Shopware- und Tag-Cross-Selling-Tabs gemeinsam nach Position sortieren

| Eigenschaft      | Wert          |
| ---------------- | ------------- |
| **Typ**          | Checkbox      |
| **Standard**     | Deaktiviert   |
| **Erforderlich** | Nein          |

**Beschreibung**: Sortiert die Tabs der Shopware-Cross-Sellings und der Tag-Cross-Sellings gemeinsam nach **Position**. Ist die Einstellung deaktiviert, stehen die Shopware-Tabs immer vor den Tag-Tabs.

**Gut zu wissen**:

- Die Einstellung wirkt nur bei der Position `Als separater Tab`.
- Bei gleicher Position steht das Shopware-Cross-Selling vorn.
- Bei Tag-Cross-Sellings aus Version 2.1.0 oder älter kann intern die Position `0` gespeichert sein, obwohl das Feld `1` zeigt. Diese stehen dann vorn. Tragen Sie eine andere Position ein, um das zu ändern.

### Produktreihenfolge in den Tag-Cross-Sellings randomisieren

| Eigenschaft      | Wert          |
| ---------------- | ------------- |
| **Typ**          | Checkbox      |
| **Standard**     | Deaktiviert   |
| **Erforderlich** | Nein          |

**Beschreibung**: Mischt die Produkte in allen Tag-Cross-Sellings bei jedem Seitenaufruf neu. Das funktioniert auch bei aktivem HTTP-Cache, weil die Produkte nach dem Laden der Seite erneut abgerufen werden.

**Gut zu wissen**:

- Die am Tag eingestellte Sortierung und die manuelle Reihenfolge werden nicht verwendet.
- Das Produktlimit einer dynamischen Produktgruppe gilt weiterhin. Kunden sehen dadurch bei jedem Aufruf eine andere Auswahl.
- Bei Produktgruppen mit mehr als 500 Produkten wird pro Aufruf aus einem zufälligen Ausschnitt von 500 Produkten gewählt.

---

## Einstellungen am Tag

**Navigation**: Einstellungen → Tags → Tag bearbeiten → Cross-Selling

| Feld              | Sichtbar bei Typ             | Standard                    | Beschreibung |
| ----------------- | ---------------------------- | --------------------------- | ------------ |
| **Titel**         | allen                        | leer                        | Pflichtfeld. Überschrift des Tabs oder Sliders im Shop. |
| **Aktiv**         | allen                        | eingeschaltet               | Blendet dieses Cross-Selling ein oder aus. |
| **Typ**           | allen                        | Dynamische Produktgruppe    | Bestimmt, woher die Produkte kommen. |
| **Position**      | allen                        | 1                           | Reihenfolge bei mehreren Tags am Produkt, auf Wunsch auch gegenüber den Shopware-Cross-Sellings. Die niedrigste Zahl steht vorn. |
| **Produktstream** | Dynamische Produktgruppe     | leer                        | Die Produktgruppe, deren Produkte angezeigt werden. |
| **Sortierung**    | Dynamische Produktgruppe     | Name                        | Preis auf- oder absteigend, Name, Erscheinungsdatum auf- oder absteigend. |
| **Produktlimit**  | Dynamische Produktgruppe     | 12                          | Höchstzahl der Produkte. `0` bedeutet ohne Limit. |
| **Produkt**       | Manuelle Zuweisung           | leer                        | Produkte suchen und zur Liste hinzufügen. |

!!! note "Abweichende Bezeichnungen"
    Je nach Shopware-Version heißen die Typen **Dynamische Produktgruppe** und **Manuelle Zuweisung** oder **Produktstream** und **Produktliste**. Auch andere Feldnamen können leicht abweichen. Die Funktion ist dieselbe.
