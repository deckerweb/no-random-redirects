"""Build the plugin ZIP, standalone MU file, and six paste-ready PHP sources."""

import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "no-random-redirects"
PHP = f"{PLUGIN}.php"
MANAGERS = {
    "code-snippets": ("Code Snippets", 'Choose Functions (PHP) and "Run snippet everywhere".'),
    "fluent-snippets": ("FluentSnippets", 'Choose Functions and "Run Everywhere".'),
    "wpcode-lite": ("WPCode Lite", 'Choose PHP Snippet, Auto Insert, and "Run Everywhere".'),
    "wpcodebox-2": ("WPCodeBox 2", 'Choose PHP, automatic execution, and "Run Everywhere".'),
    "scripts-organizer": ("Scripts Organizer", 'Choose PHP and the "Everywhere" trigger.'),
    "advanced-scripts": ("Advanced Scripts", "Choose PHP and an early site-wide trigger."),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    destination = parser.parse_args().destination
    destination.mkdir(parents=True, exist_ok=True)

    source = (ROOT / PHP).read_text(encoding="utf-8")
    header, delimiter, body = source.partition(" */\n\n")
    version = re.search(r"^ \* Version: (\S+)$", header, re.MULTILINE)
    if not delimiter or not version or not body.startswith("defined( 'ABSPATH' )"):
        raise ValueError(f"Unexpected plugin source format in {PHP}")

    stem = f"{PLUGIN}-{version[1]}"
    with ZipFile(destination / f"{stem}.zip", "w", ZIP_DEFLATED) as archive:
        for name in (PHP, "LICENSE.txt"):
            archive.write(ROOT / name, f"{PLUGIN}/{name}")

    (destination / PHP).write_bytes((ROOT / PHP).read_bytes())
    with ZipFile(destination / f"{stem}-snippets.zip", "w", ZIP_DEFLATED) as archive:
        for slug, (manager, instructions) in MANAGERS.items():
            snippet = (
                "<?php\n"
                "/**\n"
                f" * No Random Redirects for {manager}\n"
                f" * {instructions}\n"
                " * Paste into the PHP editor without the opening PHP tag.\n"
                " * After enabling or removing it, save Permalinks once per site.\n"
                " *\n"
                f" * @version {version[1]}\n"
                " * @author David Decker – DECKERWEB\n"
                " * @license GPL-2.0-or-later\n"
                " */\n\n"
                f"{body}"
            )
            archive.writestr(f"{PLUGIN}-{slug}.php", snippet)
        archive.write(ROOT / "LICENSE.txt", "LICENSE.txt")
        archive.write(ROOT / "INSTALLATION.md", "INSTALLATION.md")


if __name__ == "__main__":
    main()
