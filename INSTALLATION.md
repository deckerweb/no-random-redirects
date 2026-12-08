# No Random Redirects

[Deutsch](#deutsch)

## English

No Random Redirects turns off the native random content redirects introduced in WordPress 7.2. The regular plugin declares WordPress 7.0 and PHP 8.3 as minimum versions. The redirect feature only exists from WordPress 7.2 onward.

Choose one installation method.

- **Plugin** — In WordPress, go to **Plugins → Add Plugin → Upload Plugin**, select the plugin ZIP and activate No Random Redirects. Use network activation to apply it throughout a multisite network.
- **Must-use plugin** — Copy the complete standalone `no-random-redirects.php` directly into `wp-content/mu-plugins/`. Create the directory if needed. WordPress loads the file automatically across the installation. Check the PHP and WordPress requirements before copying it.
- **Snippet** — Extract the snippet archive, open the PHP file for your manager and paste its contents into a new PHP snippet. Leave out the opening `<?php` line when the editor supplies it. Use the site-wide PHP scope below and activate the snippet. Keep scheduling and conditional rules off. In multisite, verify that the snippet runs on every intended site.

| Manager | PHP execution setting |
| --- | --- |
| Code Snippets | Functions (PHP), Run snippet everywhere |
| FluentSnippets | Functions, Run Everywhere |
| WPCode Lite | PHP Snippet, Auto Insert, Run Everywhere |
| WPCodeBox 2 | PHP, automatic execution, Run Everywhere |
| Scripts Organizer | PHP, Everywhere trigger |
| Advanced Scripts | PHP, an early site-wide trigger such as `plugins_loaded` if offered by your version |

Code Snippets, FluentSnippets and WPCode Lite also have dedicated JSON imports. In Advanced Scripts, use the Code Snippets JSON with its Code Snippets importer. Review the site-wide execution setting and activate the snippet after importing.

After enabling or removing the plugin or snippet, go to **Settings → Permalinks → Save Changes** on each affected site. Keep your existing permalink structure. This regenerates stored rewrite rules. Purge any page or CDN cache that still serves a previous redirect. Ordinary pages and redirects from other plugins may still respond at the same URLs.

Updates are manual. Upload the replacement plugin ZIP, replace the MU file, or update your existing snippet with the matching download from GitHub Releases. To restore the WordPress feature, deactivate the regular plugin or snippet, or remove the MU file, then save permalinks again.

## Deutsch

No Random Redirects deaktiviert die nativen Zufallsweiterleitungen ab WordPress 7.2. Das reguläre Plugin setzt laut Metadaten WordPress 7.0 und PHP 8.3 voraus. Die Zufallsweiterleitungen gibt es erst ab WordPress 7.2.

Wähle eine Installationsart.

- **Plugin** — Öffne **Plugins → Plugin hinzufügen → Plugin hochladen**, wähle das Plugin-ZIP und aktiviere No Random Redirects. Mit der Netzwerkaktivierung gilt es im gesamten Multisite-Netzwerk.
- **MU-Plugin** — Kopiere die vollständige Einzeldatei `no-random-redirects.php` direkt nach `wp-content/mu-plugins/`. Lege den Ordner bei Bedarf an. WordPress lädt die Datei automatisch für die gesamte Installation. Prüfe vor dem Kopieren die PHP- und WordPress-Version.
- **Snippet** — Entpacke das Snippet-Archiv, öffne die PHP-Datei für deinen Manager und kopiere den Inhalt in ein neues PHP-Snippet. Lass die erste Zeile `<?php` weg, wenn der Editor sie bereits vorgibt. Verwende den unten genannten websiteweiten PHP-Modus und aktiviere das Snippet. Lass Zeitpläne und Bedingungen ausgeschaltet. Prüfe bei Multisite den Ausführungsbereich für jede vorgesehene Website.

| Manager | Ausführungsbereich für PHP |
| --- | --- |
| Code Snippets | Functions (PHP), Snippet überall ausführen |
| FluentSnippets | Functions, Run Everywhere |
| WPCode Lite | PHP Snippet, Auto Insert, Run Everywhere |
| WPCodeBox 2 | PHP, automatische Ausführung, Run Everywhere |
| Scripts Organizer | PHP, Trigger Everywhere |
| Advanced Scripts | PHP, früher websiteweiter Trigger wie `plugins_loaded`, sofern in deiner Version verfügbar |

Für Code Snippets, FluentSnippets und WPCode Lite gibt es auch eigene JSON-Importdateien. In Advanced Scripts verwendest du die Code-Snippets-Datei über dessen Code-Snippets-Import. Prüfe danach den websiteweiten Ausführungsbereich und aktiviere das Snippet.

Öffne nach dem Aktivieren oder Entfernen auf jeder betroffenen Website **Einstellungen → Permalinks → Änderungen speichern**. Behalte deine bisherige Linkstruktur bei. WordPress baut so die gespeicherten Rewrite-Regeln neu auf. Leere den Seiten- oder CDN-Cache, falls er eine frühere Weiterleitung ausliefert. Normale Seiten und Weiterleitungen anderer Plugins können unter denselben Adressen weiterhin erreichbar sein.

Updates installierst du manuell über GitHub-Releases. Lade das neue Plugin-ZIP hoch, ersetze die MU-Datei oder aktualisiere das vorhandene Snippet mit der passenden Datei. Zum Wiedereinschalten der WordPress-Funktion deaktiviere das Plugin oder Snippet oder entferne die MU-Datei. Speichere danach erneut die Permalinks.
