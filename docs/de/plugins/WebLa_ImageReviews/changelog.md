**Änderungsprotokoll — Bilder in Produktbewertungen**

Alle wichtigen Änderungen für Endbenutzer.

---

# 3.2.1

_Veröffentlicht am 2026-12-28_

**Fehlerbehebungen**

- Das Upload-Icon in der Bewertungsgalerie ist jetzt direkt in die Seite eingebettet und wird nicht mehr als separate Datei geladen, wie es der Shopware Store verlangt.

---

# 3.2.0

_Veröffentlicht am 2026-12-28_

**Fehlerbehebungen**

- Kunden können nur noch Bilder aus ihren eigenen Bewertungen löschen.
- Ungültige Bilddateien führen jetzt zu einem Hinweis im Bewertungsformular statt zu einem Serverfehler.
- Alle mit einer Bewertung hochgeladenen Bilder werden jetzt der Bewertung zugeordnet.
- Geänderte Plugin-Einstellungen, zum Beispiel die Galerie-Bilder, wirken sich jetzt sofort in der Storefront aus. Unter Shopware 6.7 wurden sie bisher erst verzögert sichtbar.
- Die Schaltflächen „Alle anzeigen" und „Weniger anzeigen" in der Galerie sind jetzt auch auf Englisch übersetzt.
- Deutsche Unterüberschrift der Galerie korrigiert.

**Verbesserungen**

- Die Einstellungen für die beiden Galerie-Bilder haben jetzt klarere Bezeichnungen und Hilfetexte, die erklären, wo und wann das jeweilige Bild erscheint.

**Wichtige Änderungen**

- CMS-Block und CMS-Element heißen jetzt `webla-image-reviews` statt `image-reviews`, und die Storefront-Textbausteine des Plugins beginnen mit `webla-image-reviews`. Bestehende Layouts und angepasste Textbausteine werden beim Update automatisch umgestellt.
- Themes, die die Templates `cms-block-image-reviews.html.twig` oder `cms-element-image-reviews.html.twig` überschreiben oder die bisherigen Textbausteine `review.*` und `reviews.*` des Plugins verwenden, müssen auf die neuen Namen angepasst werden.

---

# 3.1.3

_Veröffentlicht am 2026-06-10_

**Fehlerbehebungen**

- Die Bewertungs-Bildergalerie – inklusive des konfigurierten Werbebilds „Bewertung hinzufügen" und des Bilds „Noch keine Bewertungen" – wird jetzt auf der Standard-Produktdetailseite angezeigt. Zuvor hatten diese Einstellungen im Standard-Layout von Shopware 6.6 / 6.7 keine Wirkung.
- Kompatibilität mit Shopware 6.7 wiederhergestellt, wo die Galerie die Bewertungen auf der Produktseite nicht laden konnte.

**Verbesserungen**

- Abstände der Galerie-Überschrift verbessert.

---

# 3.1.2

_Veröffentlicht am 2026-04-24_

**Verbesserungen**

- **Technischer Plugin-Name vereinheitlicht**: Der technische Name lautet nun `WebLa_ImageReviews`, einheitlich mit den übrigen Web-Labels-Erweiterungen.
- **Storefront-Asset-URL korrigiert**: Das Upload-Icon in der Bewertungsgalerie verweist jetzt auf den korrekten, kleingeschriebenen Bundle-Pfad und wird zuverlässig angezeigt.

**Wichtige Änderungen**

- Der technische Plugin-Name hat sich von `WebLaImageReviews` zu `WebLa_ImageReviews` geändert. Shopware behandelt dies als neues Plugin, daher sind bestehende Installationen neu zu installieren und neu zu konfigurieren (Medienordner, Werbe-Bilder, Varianten-Galerie-Schalter).

**Upgrade auf 3.1.2**

1. Vorherige Version deinstallieren (Option *Nutzerdaten behalten* wählen, falls bereits vorhandene Bewertungsbilder erhalten bleiben sollen).
2. Neue Version aus dem Shopware Store installieren und aktivieren.
3. Plugin-Einstellungen (Medienordner-Override, Werbe-Bilder, Galerie-Varianten-Schalter) erneut eintragen – sie hängen an der neuen Plugin-Identität.
4. Cache leeren.

---

# 3.1.1

_Veröffentlicht am 2026-04-15_

**Verbesserungen**

- **Eigener Medienordner „Image Reviews"**: Bei der Installation legt das Plugin nun einen eigenen Standard-Medienordner mit sinnvollen Thumbnail- und Seitenverhältnis-Einstellungen an. Bewertungs-Uploads landen automatisch dort und halten die Medienverwaltung übersichtlich.
- **Sauberes Deinstallieren**: Ist die Option *Nutzerdaten behalten* deaktiviert, entfernt das Plugin jetzt tatsächlich seinen Medienordner-Eintrag und löscht die zugehörige Datentabelle. Vorher blieb der Aufräumschritt wirkungslos.
- **Barrierefreiheit im Storefront**: Der Upload-Link und das Upload-Icon in der Galerie haben jetzt passende `title`- und `alt`-Attribute – besser für Screenreader.
- **Shopware Store Installationsanleitung**: Versehentlich enthaltene `<code>`-Tags und das `→`-HTML-Entity, die in manchen Store-Ansichten fehlerhaft dargestellt wurden, wurden entfernt.

**Migration von 3.1.0**

Keine Aktion nötig. Der Medienordner wird beim Update automatisch angelegt. Vorhandene Uploads funktionieren unverändert weiter; die bisherige Plugin-Einstellung `mediaFolderId` bleibt als optionale Überschreibung erhalten.

**Upgrade auf 3.1.1**

1. Plugin über den Shopware Store aktualisieren.
2. Cache leeren.
3. Keine weiteren Schritte nötig – der Medienordner „Image Reviews" wird automatisch angelegt.

---

# 3.1.0

_Veröffentlicht am 2026-04-15_

**Neue Funktionen**

- **Eine Version für Shopware 6.6 und 6.7**: Ab sofort deckt ein einziges Plugin-Paket beide Shopware-Hauptversionen ab. Kein Wechsel zwischen getrennten Branches mehr nötig.

**Verbesserungen**

- **Admin-Konfiguration in Erlebniswelten**: Die Medienauswahl im CMS-Element-Konfigurator wurde auf die aktuelle Shopware-Administrationstechnik (Vue 3) angepasst. Das Element lässt sich wieder zuverlässig konfigurieren und speichern.
- **Automatisierte Release-Pipeline**: Neue Veröffentlichungen landen direkt im Shopware Store ohne manuelle Zwischenschritte.

**Wichtige Änderungen**

- **Keine getrennten Distributionen mehr**: Der frühere Branch `sw66` entfällt. Nutzer der Version 2.0.x unter Shopware 6.6 werden gebeten, direkt auf 3.1.x zu aktualisieren.

**Migration von 3.0.x / 2.0.x**

Keine Konfigurationsänderungen erforderlich. Vorhandene Einstellungen und Bewertungsmedien bleiben erhalten. Ein einziges ZIP deckt nun Shopware 6.6 und 6.7 ab.

**Upgrade auf 3.1.0**

1. Plugin über den Shopware Store aktualisieren.
2. Cache leeren.
3. Keine weiteren Schritte nötig – Einstellungen und Daten bleiben erhalten.

---

**Versionsübersicht**

| Version | Veröffentlichung | Highlights                                          |
| ------- | ---------------- | --------------------------------------------------- |
| 3.2.1   | 2026-12-28       | Upload-Icon in die Galerie eingebettet              |
| 3.2.0   | 2026-12-28       | Upload- und Lösch-Fixes, CMS-Namen mit Präfix       |
| 3.1.3   | 2026-06-10       | Galerie auf der Standard-Produktseite               |
| 3.1.2   | 2026-04-24       | Technischer Name vereinheitlicht, Asset-URL-Fix     |
| 3.1.1   | 2026-04-15       | Eigener Medienordner, sauberes Uninstall, a11y      |
| 3.1.0   | 2026-04-15       | Vereinheitlichung Shopware 6.6 + 6.7                |

**Kompatibilität**

| Plugin-Version | Shopware 6.6 | Shopware 6.7 | PHP   |
| -------------- | ------------ | ------------ | ----- |
| 3.2.x          | ja           | ja           | ≥ 8.2 |
| 3.1.x          | ja           | ja           | ≥ 8.2 |
| 3.0.x (legacy) | nein         | ja           | ≥ 8.2 |
| 2.0.x (legacy) | ja           | nein         | ≥ 8.2 |
