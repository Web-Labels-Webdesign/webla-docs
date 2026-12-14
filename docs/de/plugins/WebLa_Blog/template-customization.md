# Storefront-Templates anpassen

Alle Storefront-Templates von WebLa Blog sind in Twig-Blöcke gegliedert. Ein Theme oder Plugin kann einen einzelnen Bereich ändern, indem es nur dessen Block überschreibt, statt das ganze Template zu kopieren. Plugin-Updates kommen dann weiterhin in allen Bereichen an, die nicht überschrieben wurden.

## Einen Block überschreiben

Lege in deinem Theme oder Plugin ein Template mit demselben Pfad an, erweitere das Original mit `sw_extends` und überschreibe nur den Block, den du brauchst. Mit `{{ parent() }}` bleibt die ursprüngliche Ausgabe erhalten.

`Resources/views/storefront/page/blog/_card.html.twig`:

```twig
{% sw_extends '@WebLa_Blog/storefront/page/blog/_card.html.twig' %}

{% block component_webla_blog_card_meta_author %}
    {% if post.author %}<span class="webla-blog-card-author">von {{ post.author }}</span>{% endif %}
{% endblock %}
```

## Templates und Blöcke

### Blog-Übersicht und Kategorieseite: `page/blog/index.html.twig`

| Block | Inhalt |
|---|---|
| `page_webla_blog_index_structured_data` | JSON-LD (CollectionPage, BreadcrumbList) |
| `page_webla_blog_index_title` | Seitenüberschrift |
| `page_webla_blog_index_description` | Kategoriebeschreibung |
| `page_webla_blog_index_categories` | Kategorie-Navigation, mit `…_categories_all` und `…_categories_item` |
| `page_webla_blog_index_posts` | Beitragsraster, mit `…_posts_item` (eine Karte) |
| `page_webla_blog_index_empty` | Hinweis, wenn es keine Beiträge gibt |

### Beitragsseite: `page/blog/detail.html.twig`

| Block | Inhalt |
|---|---|
| `page_webla_blog_detail_structured_data` | JSON-LD (BlogPosting, BreadcrumbList) |
| `page_webla_blog_detail_hero` | Headerbild, Kategorie (Einstellung „Position der Kategorie“ = Headerbild) und Titel, mit `…_hero_image`, `…_hero_category`, `…_hero_title` |
| `page_webla_blog_detail_meta` | Datum und Autor, mit `…_meta_date` und `…_meta_author` |
| `page_webla_blog_detail_category` | Kategorie-Link unter Datum und Autor (Einstellung „Position der Kategorie“ = unter Datum und Autor) |
| `page_webla_blog_detail_content` | Einleitungstext |
| `page_webla_blog_detail_builder` | Inline-Content-Builder |
| `page_webla_blog_detail_cms` | Zugewiesene Erlebniswelt |
| `page_webla_blog_detail_gallery` | Bildergalerie, mit `…_gallery_title` und `…_gallery_content` |
| `page_webla_blog_detail_products` | Produkte, mit `…_products_title` und `…_products_content` (Raster oder Slider, Einstellung „Darstellung der Produkte“) |
| `page_webla_blog_detail_back` | Link „Zurück zur Übersicht“ |

### Beitragskarte: `page/blog/_card.html.twig`

Wird von der Übersicht, den Kategorieseiten und den Elementen Listing, Slider und Portal verwendet.

| Block | Inhalt |
|---|---|
| `component_webla_blog_card` | Ganze Karte |
| `component_webla_blog_card_image` | Vorschaubild |
| `component_webla_blog_card_category` | Kategorie (auf dem Bild, oder im Text, wenn der Beitrag kein Vorschaubild hat) |
| `component_webla_blog_card_body` | Textbereich |
| `component_webla_blog_card_title` | Titel |
| `component_webla_blog_card_teaser` | Teaser |
| `component_webla_blog_card_meta` | Datum und Autor, mit `…_meta_date` und `…_meta_author` |

Parameter: `post`, `showDate` (Standard `true`), `showAuthor` (Standard `true`), `showTeaser` (Standard `true`), `compact` (Standard `false`), `headingTag` (Standard `h3`).

### Inline-Content-Builder: `page/blog/_content-builder.html.twig`

| Block | Inhalt |
|---|---|
| `component_webla_blog_builder` | Gesamte Ausgabe des Builders |
| `component_webla_blog_builder_row` | Eine Zeile |
| `component_webla_blog_builder_column` | Eine Spalte |
| `component_webla_blog_builder_widget` | Das Widget in einer Spalte |

Jeder Widget-Typ hat ein eigenes Template unter `component/webla-blog/builder/<typ>.html.twig` (`text`, `image`, `gallery`, `faq`, `table`) mit dem Block `component_webla_blog_builder_<typ>`. Ein Plugin kann einen weiteren Widget-Typ ausgeben, indem es ein Template unter diesem Pfad mitbringt. Das Template erhält `cell` (mit `cell.config`) und `blockMedia`.

### Gemeinsame Komponenten: `component/webla-blog/`

| Template | Blöcke |
|---|---|
| `gallery.html.twig` | `component_webla_blog_gallery`, `…_gallery_item`, `…_gallery_item_image` |
| `faq-items.html.twig` | `component_webla_blog_faq_items`, `…_faq_item`, `…_faq_item_question`, `…_faq_item_answer` |
| `table.html.twig` | `component_webla_blog_table`, `…_table_head`, `…_table_body`, `…_table_row` |
| `product-grid.html.twig` | `component_webla_blog_product_grid`, `…_product_grid_item` |
| `product-slider.html.twig` | `component_webla_blog_product_slider`, `…_product_slider_items`, `…_product_slider_item`, `…_product_slider_controls` |
| `more-link.html.twig` | `component_webla_blog_more_link` |
| `empty.html.twig` | `component_webla_blog_empty` |

### Erlebniswelt-Elemente: `element/`

| Template | Blöcke |
|---|---|
| `cms-element-webla-blog-listing.html.twig` | `element_webla_blog_listing`, `…_headline`, `…_grid`, `…_item`, `…_more`, `…_empty` |
| `cms-element-webla-blog-slider.html.twig` | `element_webla_blog_slider`, `…_headline`, `…_content`, `…_item`, `…_controls`, `…_more`, `…_empty` |
| `cms-element-webla-blog-portal.html.twig` | `element_webla_blog_portal`, `…_headline`, `…_top`, `…_featured` (mit `…_featured_image`, `…_featured_category`, `…_featured_title`, `…_featured_teaser`, `…_featured_meta`), `…_secondary`, `…_secondary_item`, `…_sections`, `…_section`, `…_section_head`, `…_section_item`, `…_empty` |
| `cms-element-webla-blog-faq.html.twig` | `element_webla_blog_faq`, `…_headline`, `…_items` |
| `cms-element-webla-table.html.twig` | `element_webla_table`, `…_headline`, `…_content` |

`…` steht für das Präfix der Blöcke des Templates: `page_webla_blog_index`, `page_webla_blog_detail`, `component_webla_blog` oder den Element-Block (z. B. `element_webla_blog_listing_headline`).
