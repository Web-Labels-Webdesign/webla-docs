"""Write the awesome-pages .pages files for all plugin docs from data/plugins.yml.

Run after syncing plugin docs (the sync workflow does this) or after editing
categories or nav names:

    python scripts/generate_nav.py
"""

from __future__ import annotations

import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "plugins.yml"
LANGUAGES = ("de", "en")
# Sidebar labels are fixed here, so they read the same for every plugin whatever
# headings the synced pages use.
SUBFOLDER_TITLES = {
    "configuration": {"de": "Einstellungen", "en": "Settings"},
    "usage": {"de": "Nutzung", "en": "Usage"},
}
PAGE_TITLES = {
    "how_to.md": {"de": "Anleitungen", "en": "Guides"},
    "how-to.md": {"de": "Anleitungen", "en": "Guides"},
    "changelog.md": {"de": "Änderungsprotokoll", "en": "Changelog"},
}
# Pages inside a plugin folder, in reading order. Anything else goes before the changelog.
LEADING_ENTRIES = ("index.md", "configuration", "usage", "how_to.md", "how-to.md")
TRAILING_ENTRIES = ("changelog.md",)
FOLDER_LEADING_ENTRIES = {"usage": ("usage.md",), "configuration": ("settings.md",)}


def sort_key(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(character for character in decomposed if not unicodedata.combining(character))


def write_pages_file(path: Path, content: dict) -> None:
    text = yaml.safe_dump(content, allow_unicode=True, sort_keys=False, width=1000)
    path.write_text(text, encoding="utf-8")


def ordered_nav(folder: Path, leading: tuple[str, ...], trailing: tuple[str, ...], lang: str) -> list:
    existing = {entry.name for entry in folder.iterdir() if not entry.name.startswith(".")}

    def entry(name: str):
        return {PAGE_TITLES[name][lang]: name} if name in PAGE_TITLES else name

    nav = [entry(name) for name in leading if name in existing]
    nav.append("...")
    nav.extend(entry(name) for name in trailing if name in existing)
    return nav


def write_plugin_folder(folder: Path, nav_title: str, lang: str) -> None:
    write_pages_file(folder / ".pages", {"title": nav_title, "nav": ordered_nav(folder, LEADING_ENTRIES, TRAILING_ENTRIES, lang)})
    for subfolder_name, titles in SUBFOLDER_TITLES.items():
        subfolder = folder / subfolder_name
        if not subfolder.is_dir():
            continue
        pages = sorted(page.name for page in subfolder.glob("*.md"))
        if len(pages) == 1:
            # A single page replaces its folder in the sidebar and takes the folder's label.
            content = {"title": titles[lang], "collapse": True, "nav": [{titles[lang]: pages[0]}]}
        else:
            content = {"title": titles[lang], "nav": ordered_nav(subfolder, FOLDER_LEADING_ENTRIES.get(subfolder_name, ()), (), lang)}
        write_pages_file(subfolder / ".pages", content)


def main() -> int:
    data = yaml.safe_load(DATA_FILE.read_text(encoding="utf-8"))
    plugins = data["plugins"]
    problems = []

    for lang in LANGUAGES:
        plugins_dir = ROOT / "docs" / lang / "plugins"
        folders = {entry.name for entry in plugins_dir.iterdir() if entry.is_dir()}

        sections = []
        for category in data["categories"]:
            members = [plugin for plugin in plugins if plugin.get("category") == category["id"] and plugin["id"] in folders]
            members.sort(key=lambda plugin: sort_key(plugin["nav"][lang]))
            if members:
                sections.append({category["label"][lang]: [plugin["id"] for plugin in members]})
        # Folders without a category still show up, after the categories.
        write_pages_file(plugins_dir / ".pages", {"title": "Plugins", "nav": sections + ["..."]})

        for plugin in plugins:
            folder = plugins_dir / plugin["id"]
            if not folder.is_dir():
                problems.append(f"{lang}: no docs folder for {plugin['id']}")
                continue
            write_plugin_folder(folder, plugin["nav"][lang], lang)

        for folder_name in sorted(folders - {plugin["id"] for plugin in plugins}):
            problems.append(f"{lang}: docs/{lang}/plugins/{folder_name} has no entry in data/plugins.yml")

    for problem in problems:
        print(f"warning: {problem}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
