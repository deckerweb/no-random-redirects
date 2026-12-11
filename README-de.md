# No Random Redirects

![No Random Redirects – Kein URL-Roulette](assets/banner-github-de-1280x640.png)

[English](README.md)

## Kurzvorstellung

**Deine Website. Kein URL-Roulette.** WordPress 7.2 bringt einen nativen Endpunkt, der Besucher zu einem zufällig ausgewählten veröffentlichten Beitrag weiterleitet. No Random Redirects schaltet ihn über den offiziellen WordPress-Filter ab.

Version **0.1.0** · Plugin-Voraussetzungen **WordPress 7.0+**, **PHP 8.3+** · Zufallsweiterleitungen **ab WordPress 7.2**

Erfolgreich mit WordPress 7.2 getestet.

[Website](https://deckerwebplugins.com/de/bonus/no-random-redirects/) · [Wiki](https://github.com/deckerweb/no-random-redirects/wiki) · [GitHub Releases](https://github.com/deckerweb/no-random-redirects/releases)

- [Downloads](#downloads)
- [Installation](#installation)
- [Video-Anleitung](#video-anleitung)
- [Häufige Fragen](#häufige-fragen)
- [Changelog](#changelog)

## Auf einen Blick

- Schalte den nativen Zufalls-Endpunkt und seine Archivvarianten ab.
- Installiere den Helfer als Plugin, MU-Plugin oder Snippet.
- Keine Einstellungsseite. Updates installierst du manuell.

## Downloads

- [Plugin-ZIP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-0.1.0.zip)
- [MU-Einzeldatei](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects.php)
- [Snippet-Paket](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-0.1.0-snippets.zip)

| Snippet-Manager | PHP | JSON-Import |
| --- | --- | --- |
| Code Snippets | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.json) |
| FluentSnippets | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-fluent-snippets.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-fluent-snippets.json) |
| WPCode Lite | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcode-lite.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcode-lite.json) |
| WPCodeBox 2 | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcodebox-2.php) | — |
| Scripts Organizer | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-scripts-organizer.php) | — |
| Advanced Scripts | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-advanced-scripts.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.json) |

## Installation

Wähle eine Variante. Installiere und aktiviere das Plugin-ZIP, lege die MU-Datei direkt in `wp-content/mu-plugins/` ab oder verwende den Download für deinen Snippet-Manager. Speichere danach einmal die Permalinks auf jeder betroffenen Website. [Anleitung für alle Varianten](INSTALLATION.md#deutsch)

## So funktioniert es

Das Plugin registriert den Core-Filter früh beim Laden von WordPress. Der Filter verhindert auch, dass WordPress neue Random-Regeln erzeugt, und blendet das Feld für die Random-Basis in den Permalink-Einstellungen aus.

## Video-Anleitung

[![Deutsche Video-Anleitung auf YouTube ansehen](https://i.ytimg.com/vi/zfI9spHxWew/hqdefault.jpg)](https://www.youtube.com/watch?v=zfI9spHxWew)

## Häufige Fragen

### Was passiert mit /random/?

WordPress verwendet den nativen Zufalls-Endpunkt nicht mehr. Das gilt auch für eine übersetzte oder angepasste Random-Basis und ihre Archivvarianten. Eine normale Seite oder eine separate Weiterleitung kann unter derselben Adresse weiterhin erreichbar sein.

### Warum muss ich die Permalinks speichern?

WordPress speichert die erzeugten URL-Regeln in der Datenbank. Öffne nach der Aktivierung oder Entfernung **Einstellungen → Permalinks → Änderungen speichern**. Behalte deine bisherige Struktur bei. Wiederhole das in einer Multisite-Installation für jede betroffene Website.

### Was ändert sich in WordPress vor 7.2?

Die nativen Zufallsweiterleitungen gibt es seit 7.2. Ältere Versionen verwenden den Filter dieses Plugins noch nicht.

### Wie installiere ich Updates?

Hole dir die passende Datei aus GitHub Releases. Lade das neue Plugin-ZIP hoch, ersetze die MU-Datei oder aktualisiere das vorhandene Snippet.

### Was gilt, wenn ich Site Essentials schon verwende?

Site Essentials enthält seit Version 1.3.0 eine Einstellung für native Zufallsweiterleitungen. Verwende diese Einstellung, falls Site Essentials bereits aktiv ist. [Site Essentials](https://deckerwebplugins.com/de/plugins/site-essentials/)

[Fragen nach Themen](https://github.com/deckerweb/no-random-redirects/wiki/Anleitung)

## Changelog

### 0.1.0

- **Neu:** Native Zufallsweiterleitungen über den WordPress-Filter abschalten. Verfügbar als reguläres Plugin, MU-Plugin und separate Snippets.

## Projekt und Hilfe

Ein kostenloser WordPress-Bonus von David Decker – DECKERWEB. Melde mögliche Sicherheitslücken über das vertrauliche Formular.

[Fehler melden](https://github.com/deckerweb/no-random-redirects/issues) · [Austausch](https://github.com/deckerweb/no-random-redirects/discussions) · [Sicherheit](SECURITY.md) · [Newsletter](https://deckerwebplugins.com/newsletter/?source=no-random-redirects&platform=github&lang=de) · [Ko-fi](https://ko-fi.com/deckerweb)

© 2026 David Decker – DECKERWEB. Plugin-Lizenz [GPL v2 or later](LICENSE.txt).
