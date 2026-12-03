# Lighthouse Monitor

> Überwacht automatisch die Google-Lighthouse-Werte (Performance, SEO, Barrierefreiheit, Best Practices) jedes Verkaufskanals und zeigt Werte und Trends direkt im Admin-Dashboard.

## Übersicht

Lighthouse Monitor prüft Ihre Verkaufskanäle in festen Abständen mit der Google PageSpeed Insights API. Die Ergebnisse erscheinen auf dem Dashboard der Administration: ein Wert von 0 bis 100 je Kategorie und daneben ein Pfeil, der zeigt, ob sich der Wert seit der vorherigen Prüfung verbessert oder verschlechtert hat.

Sie müssen dafür keine externen Tools öffnen. Wenn ein Theme-Update oder ein neues Plugin die Ladezeit Ihres Shops verschlechtert, sehen Sie es beim nächsten Blick aufs Dashboard.

## Hauptfunktionen

- **Vier Lighthouse-Kategorien**: Performance, SEO, Best Practices und Barrierefreiheit
- **Trend je Wert**: Ein Pfeil zeigt die Änderung gegenüber der letzten Prüfung
- **Pro Verkaufskanal**: Jeder aktive Verkaufskanal mit Domain wird einzeln geprüft und lässt sich im Dashboard auswählen
- **Automatische Prüfung**: Läuft als Scheduled Task im gewählten Intervall, von alle 6 Stunden bis alle zwei Wochen
- **Mobil oder Desktop**: Sie bestimmen, welche Ansicht Google bewertet
- **Eigener API-Key**: Optionaler Google-API-Key mit Test-Button in der Konfiguration

## Voraussetzungen

- Shopware Version: 6.6 oder 6.7
- PHP Version: gemäß Ihrer Shopware-Version (ab 8.2)
- Laufende Scheduled Tasks und Message Queue
- Mindestens ein aktiver Verkaufskanal mit Domain (Headless-Kanäle werden nicht geprüft)
- Empfohlen: ein kostenloser API-Key für die Google PageSpeed Insights API

## Kompatibilität

Dieses Plugin unterstützt mehrere Shopware-Versionen aus einer Codebasis:

| Shopware-Version | Status         | Hinweise |
| ---------------- | -------------- | -------- |
| 6.6.x            | ✅ Unterstützt | –        |
| 6.7.x            | ✅ Unterstützt | –        |

## Schnellstart

1. Installieren Sie das Plugin über den Shopware Store oder per ZIP-Upload
2. Aktivieren Sie das Plugin unter **Erweiterungen → Meine Erweiterungen**
3. Öffnen Sie **Erweiterungen → Meine Erweiterungen → Lighthouse Monitor → Konfigurieren**
4. Wählen Sie unter **Durchzuführende Tests** die Kategorien aus. Ohne Auswahl findet keine Prüfung statt.
5. Tragen Sie unter **Erweiterte Einstellungen** Ihren API-Key ein und prüfen Sie ihn mit **API Key testen**

Nach der ersten Prüfung erscheint auf dem Dashboard der Bereich **Lighthouse-Ergebnisse**.

## Dokumentationsinhalt

- [Konfigurationseinstellungen](configuration/settings.md) - Alle verfügbaren Einstellungen erklärt
- [Nutzungsanleitung](usage/usage.md) - So nutzen Sie alle Plugin-Funktionen
- [Anleitungen](how_to.md) - Schritt-für-Schritt-Workflows
- [Änderungsprotokoll](changelog.md) - Versionshistorie und Updates

## Support

Bei Fragen oder Problemen besuchen Sie unsere Dokumentation unter [docs.web-labels.de](https://docs.web-labels.de).
