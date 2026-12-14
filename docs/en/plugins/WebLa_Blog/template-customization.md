# Customising the storefront templates

All storefront templates of WebLa Blog are split into Twig blocks. A theme or plugin can change a single section by overriding its block, without copying the whole template. Plugin updates then still reach every section you did not override.

## Overriding a block

Create a template with the same path in your theme or plugin, extend the original with `sw_extends` and override only the block you need. Call `{{ parent() }}` to keep the original output.

`Resources/views/storefront/page/blog/_card.html.twig`:

```twig
{% sw_extends '@WebLa_Blog/storefront/page/blog/_card.html.twig' %}

{% block component_webla_blog_card_meta_author %}
    {% if post.author %}<span class="webla-blog-card-author">by {{ post.author }}</span>{% endif %}
{% endblock %}
```

## Templates and blocks

### Blog overview and category page: `page/blog/index.html.twig`

| Block | Content |
|---|---|
| `page_webla_blog_index_structured_data` | JSON-LD (CollectionPage, BreadcrumbList) |
| `page_webla_blog_index_title` | Page heading |
| `page_webla_blog_index_description` | Category description |
| `page_webla_blog_index_categories` | Category navigation, with `…_categories_all` and `…_categories_item` |
| `page_webla_blog_index_posts` | Post grid, with `…_posts_item` (one card) |
| `page_webla_blog_index_empty` | Notice when there are no posts |

### Post detail page: `page/blog/detail.html.twig`

| Block | Content |
|---|---|
| `page_webla_blog_detail_structured_data` | JSON-LD (BlogPosting, BreadcrumbList) |
| `page_webla_blog_detail_hero` | Header image, category (setting "Category position" = header image) and title, with `…_hero_image`, `…_hero_category`, `…_hero_title` |
| `page_webla_blog_detail_meta` | Date and author, with `…_meta_date` and `…_meta_author` |
| `page_webla_blog_detail_category` | Category link below date and author (setting "Category position" = below date and author) |
| `page_webla_blog_detail_content` | Intro text |
| `page_webla_blog_detail_builder` | Inline content builder |
| `page_webla_blog_detail_cms` | Assigned shopping experience |
| `page_webla_blog_detail_gallery` | Image gallery, with `…_gallery_title` and `…_gallery_content` |
| `page_webla_blog_detail_products` | Products, with `…_products_title` and `…_products_content` (grid or slider, setting "Product display") |
| `page_webla_blog_detail_back` | "Back to overview" link |

### Post card: `page/blog/_card.html.twig`

Used by the overview, the category pages and the listing, slider and portal elements.

| Block | Content |
|---|---|
| `component_webla_blog_card` | Whole card |
| `component_webla_blog_card_image` | Preview image |
| `component_webla_blog_card_category` | Category label (on the image, or in the body if the post has no preview image) |
| `component_webla_blog_card_body` | Text area |
| `component_webla_blog_card_title` | Title |
| `component_webla_blog_card_teaser` | Teaser |
| `component_webla_blog_card_meta` | Date and author, with `…_meta_date` and `…_meta_author` |

Parameters: `post`, `showDate` (default `true`), `showAuthor` (default `true`), `showTeaser` (default `true`), `compact` (default `false`), `headingTag` (default `h3`).

### Inline content builder: `page/blog/_content-builder.html.twig`

| Block | Content |
|---|---|
| `component_webla_blog_builder` | Whole builder output |
| `component_webla_blog_builder_row` | One row |
| `component_webla_blog_builder_column` | One column |
| `component_webla_blog_builder_widget` | The widget inside a column |

Every widget type has its own template in `component/webla-blog/builder/<type>.html.twig` (`text`, `image`, `gallery`, `faq`, `table`). Each one has a block `component_webla_blog_builder_<type>`. A plugin can render an additional widget type by providing a template under that path. The template receives `cell` (with `cell.config`) and `blockMedia`.

### Shared components: `component/webla-blog/`

| Template | Blocks |
|---|---|
| `gallery.html.twig` | `component_webla_blog_gallery`, `…_gallery_item`, `…_gallery_item_image` |
| `faq-items.html.twig` | `component_webla_blog_faq_items`, `…_faq_item`, `…_faq_item_question`, `…_faq_item_answer` |
| `table.html.twig` | `component_webla_blog_table`, `…_table_head`, `…_table_body`, `…_table_row` |
| `product-grid.html.twig` | `component_webla_blog_product_grid`, `…_product_grid_item` |
| `product-slider.html.twig` | `component_webla_blog_product_slider`, `…_product_slider_items`, `…_product_slider_item`, `…_product_slider_controls` |
| `more-link.html.twig` | `component_webla_blog_more_link` |
| `empty.html.twig` | `component_webla_blog_empty` |

### Shopping experience elements: `element/`

| Template | Blocks |
|---|---|
| `cms-element-webla-blog-listing.html.twig` | `element_webla_blog_listing`, `…_headline`, `…_grid`, `…_item`, `…_more`, `…_empty` |
| `cms-element-webla-blog-slider.html.twig` | `element_webla_blog_slider`, `…_headline`, `…_content`, `…_item`, `…_controls`, `…_more`, `…_empty` |
| `cms-element-webla-blog-portal.html.twig` | `element_webla_blog_portal`, `…_headline`, `…_top`, `…_featured` (with `…_featured_image`, `…_featured_category`, `…_featured_title`, `…_featured_teaser`, `…_featured_meta`), `…_secondary`, `…_secondary_item`, `…_sections`, `…_section`, `…_section_head`, `…_section_item`, `…_empty` |
| `cms-element-webla-blog-faq.html.twig` | `element_webla_blog_faq`, `…_headline`, `…_items` |
| `cms-element-webla-table.html.twig` | `element_webla_table`, `…_headline`, `…_content` |

`…` stands for the prefix of the template's blocks: `page_webla_blog_index`, `page_webla_blog_detail`, `component_webla_blog` or the element block (e.g. `element_webla_blog_listing_headline`).
