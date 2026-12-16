**Changelog**

All notable changes to WebLa Blog for end users.

---

# 1.2.0

_Released 2026-12-15_

**New Features**

- Posts and categories can be duplicated: in the list via **Duplicate** in the context menu, in the detail view via **Save and duplicate**. The copy opens right away, is inactive at first and gets its slug from the final title or name on the next save. Posts are copied with all content, images, gallery, categories, products, sales channels and translations; for categories the assigned posts are not carried over.
- The matching products below a post can now be shown as a grid (as before) or as a slider. New settings in the **Post page** card: **Product display**, **Product slider autoplay** (every 5 seconds, pauses on hover) and **Minimum width per product box in px** (empty = 230 px).
- New post page settings: **Post page layout** (classic or uniform width), **Maximum width in px**, **Category position** (in the header image or below date and author) and **"Back to overview" alignment**. The defaults keep the previous look.

**Improvements**

- The image gallery on the post page now has a heading and is only shown when at least one image is set.
- Post cards in the overview show date and author; the slider and the news portal show the author.
- Headings without a configured font size now use the theme's heading styles. Configured sizes get a matching line height and scale down on small screens; long words in headings wrap.
- The separator between date and author is only shown when both exist.
- All storefront templates are split into Twig blocks, so themes and plugins can override single sections. Existing block names and template paths are unchanged.

**Bug Fixes**

- Fixed: on Shopware 6.6 the teaser and meta description of posts and the description and meta description of categories were not saved.

---

# 1.1.0

_Released 2026-11-25_

**New Features**

- The blog overview page now outputs hreflang links (one per language domain plus x-default), so search engines connect its language versions. Blog posts and blog categories already had them.

**Improvements**

- Code formatted to the current Shopware coding standard. No change in behaviour.

---

# 1.0.2

_Released 2026-11-18_

- Fixed: on Shopware 6.6 the create and edit pages of blog posts and blog categories stayed empty, and the language switch in the post and category lists had no effect. Both now work on Shopware 6.6 and 6.7.

---

# 1.0.1

_Released 2026-11-18_

- Fixed: the "Content Builder" In-App Purchase can now be purchased and unlocked in the administration. The plugin now requests it under its correct technical name.
- Fixed: the FAQ element used the CMS type `webla-faq` — the same type webla_richsnippets registers for its own FAQ element. In shops running both plugins, plugin load order alone decided which of the two FAQ elements actually rendered; the other stayed empty. The type is now `webla-blog-faq`, existing content is migrated automatically.
- Security: structured data on the post and listing pages now escapes angle brackets in the JSON-LD blocks (`JSON_HEX_TAG`).
- Changed: `mainEntityOfPage` in the BlogPosting schema now points at the page's WebPage entry (`#webpage`) instead of the bare URL — consistent with webla_richsnippets' WebPage schema, where installed.

---

# 1.0.0

- Initial release of WebLa Blog for Shopware 6.6. – 6.7.
- Blog posts and categories with multilingual translations; the storefront falls back to the main language for any field that isn't translated.
- SEO-friendly, language-aware URLs for posts and categories via Shopware's native SEO URL system: clean canonical paths per language (e.g. /blog/{category}/{post}), automatic (re)generation when content changes, redirects when a slug changes, SEO meta fields and an XML sitemap built from the canonical URLs.
- Inline content builder — a grid of text, image, gallery, FAQ and table widgets with reusable templates — offered as a Shopware In-App Purchase (gated in both the storefront and the administration); the rest of the blog stays free.
- CMS blocks and elements for shopping experiences: blog listing, blog news portal, blog slider, FAQ and table.
- Per-post product slider with manual selection, product stream or category source.
- Configurable theming: accent colour, font family and font sizes.
- Dedicated administration modules for blog posts and categories, modelled on the product list/detail: reload action, filter sidebar, scoped search, entity count, in-viewport pagination, and a language switch with parent-translation inheritance shown as field placeholders.
