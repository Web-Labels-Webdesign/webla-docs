# Property Links – Intelligently Connect Product Properties

> Link product properties on the product detail page to blog posts, categories, guides or brand pages – as a link in the property table or as a tile slider.

## Overview

Properties such as "Cotton", "GOTS certified" or "IP67" appear in the property table on the product detail page, but they lead nowhere. With Property Links you connect property groups and individual options to matching content: guides, blog posts, categories, certificates or brand pages.

You create a link once and assign it to a property. It then appears automatically on every product with that property – either as a link directly in the property table or as a tile with image, title and description. You can show the tiles above or below the cross-selling, or place them freely in your product and category page layouts using a CMS block.

You maintain content and assignments per language and control visibility per sales channel.

## Key Features

- **Maintain once, linked everywhere**: Links are attached to property groups or options and apply to all matching products.
- **Two display types**: subtle links in the property table or a tile slider with image, title, description and link text.
- **CMS block and element**: place tiles freely in Shopping Experience layouts for product and category pages, multiple times and with their own settings. On category pages, the links for the properties of all products in the category appear.
- **Groups via tags**: control which links appear where, e.g. guides in the CMS block and care instructions at the cross-selling.
- **Multiple links with priority**: the priority decides which link is shown in the table and in which order the tiles appear.
- **Clean links**: link target (automatic, same tab, new tab) and rel attributes (`nofollow`, `sponsored`, `ugc`) per link.
- **Multilingual and per sales channel**: texts and assignments per language, display only in the selected sales channels.

## Requirements

- Shopware 6.6 or 6.7 (`>= 6.6.0 < 6.8.0`)
- Storefront (the plugin extends the product detail page)

## Compatibility

This plugin supports multiple Shopware versions from a single codebase:

| Shopware version | Status    | Notes |
| ---------------- | --------- | ----- |
| 6.6.x            | Supported | –     |
| 6.7.x            | Supported | –     |

## Quick Start

1. Install and activate the plugin under **Extensions → My extensions**.
2. Activate the plugin for your sales channel under **Extensions → My extensions → Property Links → Configure** (switch **Activate plugin for this sales channel**).
3. Create a link under **Catalogues → Property links** and select the **Sales channels** in which it should appear.
4. Assign the link to a property group or an option under **Catalogues → Properties**.

## Documentation Contents

- [Configuration Settings](configuration/settings.md) – All available settings explained
- [Usage Guide](usage/usage.md) – Create, assign and display links
- [CMS Block](usage/cms-block.md) – Place tiles using Shopping Experiences
- [How-To Guides](how-to.md) – Step-by-step workflows
- [Changelog](changelog.md) – Version history and updates
