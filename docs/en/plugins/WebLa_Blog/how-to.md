# How-to

Practical guides for everyday work with WebLa Blog.

## Create a category

1. In the administration open **WebLa Blog → Categories**.
2. **Add category**, set the name and slug (the slug forms the SEO URL `/blog/{category}`).
3. Optionally assign sales channels. Leave empty = visible in all channels.
4. Maintain translations via the language switch; empty fields inherit the main-language value (shown as a placeholder).

## Create a post

1. **WebLa Blog → Posts → Add post**.
2. Set title, slug, category, preview/header image and optionally an image gallery.
3. Build the content with the **inline content builder** (see below).
4. Optionally add **matching products**: manual selection, product stream or category as the source. Whether they appear as a grid or a slider is set in the configuration (see [Adjusting the appearance](#adjusting-the-appearance)).
5. Assign sales channels (empty = all) and save.

## Duplicating a post or category

An existing post or category can be the starting point for a new one:

- **In the list**: choose **Duplicate** in the row's context menu (**…**).
- **In the detail view**: choose **Save and duplicate** in the dropdown next to **Save**. Your changes are saved first, then the copy is created.

The copy opens right away and is **inactive** at first. The title or name gets a copy suffix in the current language. The slug is empty and is generated from the final title or name on the next save.

- **Posts** are copied completely: all fields and translations, content builder content, images, gallery, categories, products and sales channels.
- **Categories** are copied with their fields, translations, image and sales channels. The category's posts are **not** carried over.

Duplicating requires permission to create blog entries; **Save and duplicate** also requires permission to edit them.

## Using the inline content builder

> The content builder is unlocked through a Shopware In-App Purchase. Without the purchase the widgets are gated in both the administration and the storefront; the rest of the blog stays usable.

1. Add a **row** with 1–4 columns to the post.
2. Per column pick a widget: **text, image, gallery, FAQ (accordion)** or **table**.
3. Rows can be reordered and combined freely.

## Reusing templates

1. Save the structure of a finished post as a **template**.
2. In a new post, load the template – rows and widgets are copied over and can be adjusted.

## CMS blocks in shopping experiences

In **Content → Shopping Experiences** the blog blocks are available: blog overview, blog slider, news portal, FAQ and table. Insert a block and link it to posts/categories via the element settings.

## Adjusting the appearance

Under **Extensions → WebLa Blog → Configuration** you can set the accent colour, font family and font sizes. Every field is optional – empty means the theme default is used.

The **Post page** card applies to all posts:

- **Post page layout**: *classic* (intro text centred, max. 820 px) or *uniform width* (all content aligned). For "uniform width", **Maximum width in px** limits the width; empty = the theme's container width. The width takes effect only after the theme has been compiled.
- **Category position**: in the header image above the title, or below date and author.
- **Product display**: *grid* or *slider*. With **Product slider autoplay** the slider moves on every 5 seconds and pauses while the mouse is over it. **Minimum width per product box in px** applies to grid and slider (empty = 230 px).
- **"Back to overview" alignment**: left or right.

The defaults keep the previous look, so nothing changes after an update until you change it yourself.

## SEO

Posts and categories automatically receive language-aware SEO URLs. When a slug changes, redirects are created, and the URLs feed into the XML sitemap. Structured data (JSON-LD) and canonical URLs are emitted automatically.
