"""Build hooks for docs.web-labels.de.

- Loads data/plugins.yml and hands the plugin directory to the homepage template.
- Adds an info bar (version, compatibility, technical name) to each plugin overview.
- Adds a support box with a pre-filled email to every plugin page.
  Both blocks carry data-search-exclude, so search results show page content only.
- Points category breadcrumbs at the filtered directory and names the plugin in
  footer links that lead to another plugin.
"""

from __future__ import annotations

import html
import logging
import re
import unicodedata
from pathlib import Path
from urllib.parse import quote

import yaml
from mkdocs.utils import get_relative_url

log = logging.getLogger("mkdocs.hooks.webla_docs")

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "plugins.yml"
SUPPORT_EMAIL = "plugins@web-labels.de"
STORE_URL = "https://store.shopware.com/web-labels-webdesign-gmbh.html"
SHORT_TEXT_LIMIT = 120
FALLBACK_CATEGORY_ID = "other"
HOME_TEMPLATE = "home.html"
SUPPORT_BOX_ID = "webla-support"

# Lowest PHP version each Shopware minor release runs on.
PHP_MINIMUM_FOR_SHOPWARE = {(6, 5): (8, 1), (6, 6): (8, 2), (6, 7): (8, 2)}

PLUGIN_PAGE_PATTERN = re.compile(r"^(?:[a-z]{2}/)?plugins/(?P<plugin_id>[^/]+)/(?P<rest>.+)$")
RAW_TAG_LINE_PATTERN = re.compile(r"^[ \t]*\{%-?\s*(?:raw|endraw)\s*-?%\}[ \t]*\n?", re.MULTILINE)

TEXTS = {
    "de": {
        "filter_label": "Plugin finden",
        "filter_placeholder": "z. B. Steuer, Warenkorb oder WebLa_UTMHandler",
        "category_filter_label": "Nach Kategorie filtern",
        "all": "Alle",
        "count_all": "{total} Plugins",
        "count_filtered": "{count} von {total} Plugins",
        "no_results_title": "Kein Plugin gefunden",
        "no_results_text": "Vielleicht steht es in einer Anleitung:",
        "fulltext_link": "In allen Anleitungen nach „{query}“ suchen",
        "reset_filter": "Filter zurücksetzen",
        "shopware": "Shopware",
        "version": "Version",
        "php": "PHP",
        "technical_name": "Technischer Name",
        "plugin_details": "Plugin-Details",
        "changelog": "Änderungsprotokoll",
        "ask_support": "Support anfragen",
        "service_title": "Persönlicher Support",
        "service_text": "Sie kommen mit der Dokumentation nicht weiter? Schreiben Sie uns – wir antworten persönlich.",
        "service_checklist_title": "Damit wir schnell helfen können:",
        "service_checklist": [
            "Plugin und Plugin-Version",
            "Shopware-Version",
            "Was Sie erwartet haben und was passiert ist, gern mit Screenshot",
        ],
        "service_email_button": "E-Mail an den Support",
        "service_store_button": "Zum Shopware Store",
        "support_box_title": "Noch Fragen zu {plugin}?",
        "support_box_text": "Wir helfen persönlich weiter. Die E-Mail ist schon mit Plugin und Version ausgefüllt.",
        "fallback_text": "Kein E-Mail-Programm eingerichtet? Schreiben Sie an",
        "copy_address": "Adresse kopieren",
        "copy_template": "Vorlage kopieren",
        "copied": "Kopiert",
        "copy_failed": "Kopieren nicht möglich",
        "subject_label": "Betreff",
        "mail_subject": "{plugin} {version}: Frage zum Plugin",
        "mail_body": (
            "Plugin: {plugin} ({plugin_id})\n"
            "Plugin-Version: {version}\n"
            "Shopware-Version: \n"
            "Shop-URL: \n\n"
            "Ihre Frage oder Fehlerbeschreibung:\n\n\n"
            "Gefunden auf: {page_url}\n"
        ),
        "general_mail_subject": "Frage zu einem Plugin",
        "general_mail_body": (
            "Plugin: \n"
            "Plugin-Version: \n"
            "Shopware-Version: \n"
            "Shop-URL: \n\n"
            "Ihre Frage oder Fehlerbeschreibung:\n"
        ),
        "other_category": "Weitere Plugins",
        "other_category_hint": "Noch keiner Kategorie zugeordnet",
        "single_minor": "{minor}",
        "single_minor_from_patch": "{minor} (ab {lower})",
        "version_range": "{lower} – {upper}",
        "php_minimum": "{version}+",
    },
    "en": {
        "filter_label": "Find a plugin",
        "filter_placeholder": "e.g. tax, cart or WebLa_UTMHandler",
        "category_filter_label": "Filter by category",
        "all": "All",
        "count_all": "{total} plugins",
        "count_filtered": "{count} of {total} plugins",
        "no_results_title": "No plugin found",
        "no_results_text": "It may be covered in a guide:",
        "fulltext_link": "Search all guides for “{query}”",
        "reset_filter": "Reset filter",
        "shopware": "Shopware",
        "version": "Version",
        "php": "PHP",
        "technical_name": "Technical name",
        "plugin_details": "Plugin details",
        "changelog": "Changelog",
        "ask_support": "Contact support",
        "service_title": "Personal support",
        "service_text": "Stuck with the documentation? Write to us – a real person will answer.",
        "service_checklist_title": "To help you quickly, please include:",
        "service_checklist": [
            "Plugin and plugin version",
            "Shopware version",
            "What you expected and what happened, ideally with a screenshot",
        ],
        "service_email_button": "Email support",
        "service_store_button": "Visit the Shopware Store",
        "support_box_title": "Questions about {plugin}?",
        "support_box_text": "We are happy to help. The email is already filled in with the plugin and its version.",
        "fallback_text": "No email app set up? Write to",
        "copy_address": "Copy address",
        "copy_template": "Copy template",
        "copied": "Copied",
        "copy_failed": "Copying failed",
        "subject_label": "Subject",
        "mail_subject": "{plugin} {version}: question about the plugin",
        "mail_body": (
            "Plugin: {plugin} ({plugin_id})\n"
            "Plugin version: {version}\n"
            "Shopware version: \n"
            "Shop URL: \n\n"
            "Your question or description of the problem:\n\n\n"
            "Found on: {page_url}\n"
        ),
        "general_mail_subject": "Question about a plugin",
        "general_mail_body": (
            "Plugin: \n"
            "Plugin version: \n"
            "Shopware version: \n"
            "Shop URL: \n\n"
            "Your question or description of the problem:\n"
        ),
        "other_category": "More plugins",
        "other_category_hint": "Not assigned to a category yet",
        "single_minor": "{minor}",
        "single_minor_from_patch": "{minor} ({lower} or later)",
        "version_range": "{lower} – {upper}",
        "php_minimum": "{version}+",
    },
}

_categories: list[dict] = []
_plugins_by_id: dict[str, dict] = {}


# --- Version constraints -------------------------------------------------


def _parse_version(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", text))


def _shopware_bounds(constraint: str) -> tuple[tuple[int, ...], tuple[int, int]] | None:
    """Return (lowest supported version, highest supported minor) for a composer constraint."""
    lowest: tuple[int, ...] | None = None
    highest_minor: tuple[int, int] | None = None
    normalized = re.sub(r"(>=|<=|>|<|~|\^)\s+", r"\1", constraint)
    for alternative in normalized.split("||"):
        for token in alternative.replace(",", " ").split():
            operator, version_text = re.match(r"^(>=|<=|>|<|~|\^)?v?(.+)$", token).groups()
            version = _parse_version(version_text)
            if len(version) < 2:
                continue
            if operator in (None, ">=", ">", "~", "^"):
                lowest = version if lowest is None else min(lowest, version)
            if operator == "<":
                minor = (version[0], version[1] - 1) if version[2:3] in ((), (0,)) else version[:2]
            elif operator in ("<=", None):
                minor = version[:2]
            elif operator == "~" and len(version) >= 3:
                minor = version[:2]
            else:
                continue
            highest_minor = minor if highest_minor is None else max(highest_minor, minor)
    if lowest is None or highest_minor is None:
        return None
    return lowest, highest_minor


def _format_version(version: tuple[int, ...]) -> str:
    significant = list(version)
    while len(significant) > 2 and significant[-1] == 0:
        significant.pop()
    return ".".join(str(part) for part in significant)


def _format_shopware(constraint: str | None, texts: dict) -> str | None:
    bounds = _shopware_bounds(constraint) if constraint else None
    if bounds is None:
        return None
    lowest, highest_minor = bounds
    lower = _format_version(lowest)
    upper = _format_version(highest_minor)
    if tuple(lowest[:2]) == highest_minor:
        if lower == upper:
            return texts["single_minor"].format(minor=upper)
        return texts["single_minor_from_patch"].format(minor=upper, lower=lower)
    return texts["version_range"].format(lower=lower, upper=upper)


def _format_php(php_constraint: str | None, shopware_constraint: str | None, texts: dict) -> str | None:
    candidates = []
    if php_constraint:
        explicit = _parse_version(php_constraint)
        if len(explicit) >= 2:
            candidates.append(explicit[:2])
    bounds = _shopware_bounds(shopware_constraint) if shopware_constraint else None
    if bounds and tuple(bounds[0][:2]) in PHP_MINIMUM_FOR_SHOPWARE:
        candidates.append(PHP_MINIMUM_FOR_SHOPWARE[tuple(bounds[0][:2])])
    if not candidates:
        return None
    return texts["php_minimum"].format(version=_format_version(max(candidates)))


# --- Data loading ---------------------------------------------------------


def _sort_key(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(character for character in decomposed if not unicodedata.combining(character))


def _localized(value, lang: str):
    if isinstance(value, dict):
        return value.get(lang) or value.get("de") or next(iter(value.values()), "")
    return value


def on_config(config, **kwargs):
    global _categories, _plugins_by_id
    data = yaml.safe_load(DATA_FILE.read_text(encoding="utf-8"))
    _categories = data.get("categories", [])
    known_categories = {category["id"] for category in _categories}
    _plugins_by_id = {}
    for plugin in data.get("plugins", []):
        plugin_id = plugin["id"]
        if plugin.get("category") not in known_categories:
            log.warning("plugins.yml: %s has no known category, listing it under '%s'", plugin_id, FALLBACK_CATEGORY_ID)
            plugin["category"] = FALLBACK_CATEGORY_ID
        if not plugin.get("nav"):
            log.warning("plugins.yml: %s has no nav name, using its full name", plugin_id)
            plugin["nav"] = plugin.get("name", {})
        for lang, text in (plugin.get("short") or {}).items():
            if len(text) > SHORT_TEXT_LIMIT:
                log.warning("plugins.yml: %s short.%s has %d characters (limit %d)", plugin_id, lang, len(text), SHORT_TEXT_LIMIT)
        if not plugin.get("shopware"):
            log.warning("plugins.yml: %s has no Shopware constraint", plugin_id)
        _plugins_by_id[plugin_id] = plugin
    return config


def _page_language(page, config) -> str:
    lang = getattr(page.file, "locale", None) or config["theme"]["language"]
    return lang if lang in TEXTS else "de"


def _directory(lang: str) -> dict:
    texts = TEXTS[lang]
    categories = [
        {"id": category["id"], "label": _localized(category["label"], lang), "hint": _localized(category["hint"], lang)}
        for category in _categories
    ]
    if any(plugin["category"] == FALLBACK_CATEGORY_ID for plugin in _plugins_by_id.values()):
        categories.append({"id": FALLBACK_CATEGORY_ID, "label": texts["other_category"], "hint": texts["other_category_hint"]})
    labels_by_category = {category["id"]: category["label"] for category in categories}
    for category in categories:
        plugins = []
        for plugin in _plugins_by_id.values():
            if plugin["category"] != category["id"]:
                continue
            nav = _localized(plugin["nav"], lang)
            name = _localized(plugin.get("name", plugin["nav"]), lang)
            short = _localized(plugin.get("short", ""), lang)
            plugins.append({
                "id": plugin["id"],
                "nav": nav,
                "short": short,
                "version": plugin.get("version", ""),
                "shopware": _format_shopware(plugin.get("shopware"), texts),
                "search": " ".join([nav, name, short, plugin["id"], labels_by_category[category["id"]]]),
            })
        category["plugins"] = sorted(plugins, key=lambda entry: _sort_key(entry["nav"]))
    categories = [category for category in categories if category["plugins"]]
    return {
        "lang": lang,
        "texts": texts,
        "categories": categories,
        "total": sum(len(category["plugins"]) for category in categories),
        "support_mailto": _mailto(texts["general_mail_subject"], texts["general_mail_body"]),
        "support_fallback": _mail_fallback(texts, texts["general_mail_subject"], texts["general_mail_body"]),
        "store_url": STORE_URL,
    }


def on_page_context(context, page, config, nav, **kwargs):
    lang = _page_language(page, config)
    if page.meta.get("template") == HOME_TEMPLATE:
        context["webla"] = _directory(lang)
    context["webla_breadcrumb_links"] = _breadcrumb_links(page, nav, lang)
    context["webla_footer_labels"] = {
        "previous": _footer_label(page.previous_page, page, lang),
        "next": _footer_label(page.next_page, page, lang),
    }
    return context


def _breadcrumb_links(page, nav, lang: str) -> dict:
    """Breadcrumb targets by section title; None hides the section."""
    homepage_url = nav.homepage.url if nav.homepage else ""
    directory_href = get_relative_url(homepage_url or ".", page.url or ".").rstrip("/") + "/"
    links = {"Plugins": None}
    for category in _categories:
        links[_localized(category["label"], lang)] = f"{directory_href}?category={quote(category['id'])}"
    return links


def _plugin_id(page) -> str | None:
    match = PLUGIN_PAGE_PATTERN.match(page.file.src_uri) if page else None
    return match["plugin_id"] if match else None


def _footer_label(target, page, lang: str) -> str | None:
    target_plugin_id = _plugin_id(target)
    plugin = _plugins_by_id.get(target_plugin_id) if target_plugin_id else None
    if plugin is None:
        return None
    nav = _localized(plugin["nav"], lang)
    if target.file.src_uri.endswith(f"{target_plugin_id}/index.md"):
        return nav
    if target_plugin_id == _plugin_id(page):
        return None
    return f"{nav} · {target.title}"


# --- Plugin pages ---------------------------------------------------------


def _mailto(subject: str, body: str) -> str:
    return f"mailto:{SUPPORT_EMAIL}?subject={quote(subject)}&body={quote(body)}"


def _mail_fallback(texts: dict, subject: str, body: str) -> str:
    """Address and copy buttons for visitors whose device has no mail app for mailto: links."""
    escape = html.escape
    template = f"{texts['subject_label']}: {subject}\n\n{body}"
    copy_attributes = (
        f'data-text-copied="{escape(texts["copied"])}" data-text-failed="{escape(texts["copy_failed"])}"'
    )
    return (
        '<p class="webla-mail-fallback" aria-live="polite">'
        f'{escape(texts["fallback_text"])} <strong>{escape(SUPPORT_EMAIL)}</strong> '
        f'<button type="button" class="webla-copy" data-copy="{escape(SUPPORT_EMAIL)}" {copy_attributes}>'
        f'{escape(texts["copy_address"])}</button> '
        f'<button type="button" class="webla-copy" data-copy="{escape(template)}" {copy_attributes}>'
        f'{escape(texts["copy_template"])}</button>'
        "</p>"
    )


def on_page_markdown(markdown, page, config, files, **kwargs):
    # Plugin docs were written while the macros plugin rendered every page, so some
    # wrap Twig samples in {% raw %} … {% endraw %}. Without macros those lines would
    # show up verbatim, so they are dropped here.
    if PLUGIN_PAGE_PATTERN.match(page.file.src_uri):
        return RAW_TAG_LINE_PATTERN.sub("", markdown)
    return markdown


def on_page_content(content, page, config, files, **kwargs):
    match = PLUGIN_PAGE_PATTERN.match(page.file.src_uri)
    if not match:
        return content
    plugin = _plugins_by_id.get(match["plugin_id"])
    if plugin is None:
        log.warning("Plugin folder %s has no entry in plugins.yml", match["plugin_id"])
        return content

    lang = _page_language(page, config)
    texts = TEXTS[lang]
    nav = _localized(plugin["nav"], lang)
    version = plugin.get("version", "")
    page_url = (config.get("site_url") or "") + page.url
    subject = texts["mail_subject"].format(plugin=nav, version=version)
    body = texts["mail_body"].format(plugin=nav, plugin_id=plugin["id"], version=version, page_url=page_url)

    if match["rest"] == "index.md":
        content = _insert_after_title(content, _info_bar(plugin, page, files, texts))
    return content + _support_box(nav, texts, _mailto(subject, body), _mail_fallback(texts, subject, body))


def _insert_after_title(content: str, block: str) -> str:
    title_end = content.find("</h1>")
    if title_end == -1:
        return block + content
    title_end += len("</h1>")
    return content[:title_end] + block + content[title_end:]


def _info_bar(plugin: dict, page, files, texts: dict) -> str:
    escape = html.escape
    details = [(texts["version"], escape(plugin.get("version", "")))]
    shopware = _format_shopware(plugin.get("shopware"), texts)
    if shopware:
        details.append((texts["shopware"], escape(shopware)))
    php = _format_php(plugin.get("php"), plugin.get("shopware"), texts)
    if php:
        details.append((texts["php"], escape(php)))
    details.append((texts["technical_name"], f"<code>{escape(plugin['id'])}</code>"))

    links = []
    changelog = files.get_file_from_path(page.file.src_uri.rsplit("/", 1)[0] + "/changelog.md")
    if changelog is not None:
        links.append(f'<a href="{escape(changelog.url_relative_to(page.file))}">{escape(texts["changelog"])}</a>')
    links.append(f'<a href="#{SUPPORT_BOX_ID}">{escape(texts["ask_support"])}</a>')

    items = "".join(f"<div><dt>{escape(label)}</dt><dd>{value}</dd></div>" for label, value in details)
    return (
        f'<aside class="webla-plugin-meta" aria-label="{escape(texts["plugin_details"])}" data-search-exclude>'
        f'<dl class="webla-plugin-meta__details">{items}</dl>'
        f'<p class="webla-plugin-meta__links">{"".join(links)}</p>'
        "</aside>"
    )


def _support_box(nav: str, texts: dict, mailto: str, fallback: str) -> str:
    escape = html.escape
    return (
        f'<aside class="webla-support-box" id="{SUPPORT_BOX_ID}" data-search-exclude>'
        f'<p class="webla-support-box__title">{escape(texts["support_box_title"].format(plugin=nav))}</p>'
        f'<p class="webla-support-box__text">{escape(texts["support_box_text"])}</p>'
        '<p class="webla-support-box__actions">'
        f'<a class="md-button md-button--primary" href="{escape(mailto)}">{escape(texts["service_email_button"])}</a>'
        f'<a class="md-button" href="{escape(STORE_URL)}">{escape(texts["service_store_button"])}</a>'
        "</p>"
        f"{fallback}"
        "</aside>"
    )
