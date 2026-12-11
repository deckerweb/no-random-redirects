# No Random Redirects

![No Random Redirects — No URL Roulette](assets/banner-github-en-1280x640.png)

[Deutsch](README-de.md)

## About

**Your website. No URL roulette.** WordPress 7.2 adds a native endpoint that sends visitors to a randomly selected published post. No Random Redirects disables it through the official WordPress filter.

Version **0.1.0** · Plugin requirements **WordPress 7.0+**, **PHP 8.3+** · Redirect feature **WordPress 7.2+**

Successfully tested with WordPress 7.2.

[Website](https://deckerwebplugins.com/en/bonus/no-random-redirects/) · [Wiki](https://github.com/deckerweb/no-random-redirects/wiki) · [GitHub Releases](https://github.com/deckerweb/no-random-redirects/releases)

- [Downloads](#downloads)
- [Installation](#installation)
- [Video walkthrough](#video-walkthrough)
- [FAQ](#faq)
- [Changelog](#changelog)

## At a glance

- Turn off the native random endpoint and its archive variants.
- Install as a regular plugin, must-use plugin, or snippet.
- No settings screen. Updates are manual.

## Downloads

- [Plugin ZIP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-0.1.0.zip)
- [Standalone MU plugin](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects.php)
- [Snippet bundle](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-0.1.0-snippets.zip)

| Snippet manager | PHP | JSON import |
| --- | --- | --- |
| Code Snippets | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.json) |
| FluentSnippets | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-fluent-snippets.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-fluent-snippets.json) |
| WPCode Lite | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcode-lite.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcode-lite.json) |
| WPCodeBox 2 | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-wpcodebox-2.php) | — |
| Scripts Organizer | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-scripts-organizer.php) | — |
| Advanced Scripts | [PHP](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-advanced-scripts.php) | [JSON](https://github.com/deckerweb/no-random-redirects/releases/download/v0.1.0/no-random-redirects-code-snippets.json) |

## Installation

Choose one edition. Install and activate the plugin ZIP, place the MU file directly in `wp-content/mu-plugins/`, or use the download for your snippet manager. Then save permalinks once per affected site. [Installation for all editions](INSTALLATION.md#english)

## How it works

The plugin registers the core filter early in the request. The filter also stops WordPress from generating new random rewrite rules and hides the random-base field in Permalink Settings.

## Video walkthrough

[![Watch the English video on YouTube](https://i.ytimg.com/vi/ealDKMl2ybw/hqdefault.jpg)](https://www.youtube.com/watch?v=ealDKMl2ybw)

## FAQ

### What happens to /random/?

WordPress stops using the native endpoint, including a translated or customized random base and its archive variants. If a normal page or a separate redirect uses the same address, it can still respond.

### Why save permalinks?

WordPress keeps generated URL rules in the database. Go to **Settings → Permalinks → Save Changes** after enabling or removing the plugin or snippet. Keep your existing structure. In Multisite, do this on each affected site.

### What changes in WordPress before 7.2?

The native random redirect feature was introduced in 7.2. Earlier versions do not use the filter this plugin registers.

### How do I update?

Get the matching file from GitHub Releases. Upload the replacement plugin ZIP, replace the MU file, or update your existing snippet.

### What if I already use Site Essentials?

Site Essentials includes a setting for native random redirects from version 1.3.0. Use that setting if Site Essentials is already active. [Site Essentials](https://deckerwebplugins.com/en/plugins/site-essentials/)

[FAQ by topic](https://github.com/deckerweb/no-random-redirects/wiki/User-guide)

## Changelog

### 0.1.0

- **New:** Turn off native random content redirects through the WordPress filter. Available as a regular plugin, a must-use plugin and separate snippets.

## Project and support

A free WordPress bonus by David Decker – DECKERWEB. For suspected vulnerabilities use the private reporting form.

[Report a bug](https://github.com/deckerweb/no-random-redirects/issues) · [Discuss](https://github.com/deckerweb/no-random-redirects/discussions) · [Security](SECURITY.md) · [Newsletter](https://deckerwebplugins.com/newsletter/?source=no-random-redirects&platform=github&lang=en) · [Ko-fi](https://ko-fi.com/deckerweb)

© 2026 David Decker – DECKERWEB. Plugin license [GPL v2 or later](LICENSE.txt).
