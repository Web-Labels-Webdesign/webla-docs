# Repeater Custom Fields

> New custom field type "Repeater": maintain multiple standard fields as a repeatable group and display them in Shopping Experiences as a grid, list, slider or marquee.

## Overview

Shopware custom fields store exactly one value per field. As soon as content occurs
several times – FAQ entries, downloads, partner logos or milestones – standard custom
fields reach their limits.

The plugin therefore adds the **Repeater** field type. Inside it you create any standard
fields (text, image, link, date, colour …) as **sub-fields**. Editors can then add, sort
and translate as many entries of this group as they need – on products, categories or any
other entity that supports custom fields.

For the storefront output, the plugin ships the Shopping Experiences element
**Repeater Box**. It detects the sub-fields automatically and suggests a matching layout –
card, teaser, accordion, table, timeline or field list.

## Key features

- **New custom field type "Repeater"**: combine text, text editor, number, select, media,
  colour, date, switch, checkbox and entity fields as sub-fields.
- **Manage entries**: add, remove, reorder, collapse and expand entries.
- **Minimum and maximum number** of entries per field.
- **Multilingual**: in translatable custom field sets every language has its own entries,
  with fallback to the default language.
- **Shopping Experiences element "Repeater Box"** in its own block category
  **Custom fields**.
- **Automatic layout**: the element detects images, headings, links, dates etc. from the
  field type and technical name.
- **Arrangement as grid, list, slider or marquee** – the marquee is ideal e.g. for partner
  and brand logos.
- **Full control per sub-field**: role, visibility, label and order can be adjusted in the
  editor.

## Requirements

- Shopware version: 6.7 (`shopware/core: ~6.7.0`)
- PHP version: 8.2 or higher

## Compatibility

| Shopware version | Status       | Notes           |
| ---------------- | ------------ | --------------- |
| 6.7.x            | ✅ Supported | Fully supported |

## Quick start

1. Install and activate the plugin under **Extensions → My extensions**.
2. Open **Settings → Custom fields** and create or edit a custom field set.
3. Add a new custom field of type **Repeater** and add the **sub-fields** you need.
4. Assign the set to an entity (e.g. products) and maintain entries there.
5. In a Shopping Experience, insert the **Repeater Box** block from the **Custom fields**
   category and select the repeater field.

Step-by-step instructions can be found in the [How-to guide](how-to.md).

## Use cases

- **FAQ** on product or category pages (question + formatted answer → accordion)
- **Partner or brand logos** as an endless marquee
- **Downloads** with name, description and PDF
- **Team members** with photo, name, position and text
- **Milestones** or company history as a timeline
- **Technical data** as a table

## Support

If you have questions or problems, please contact Web Labels Webdesign GmbH via the
Shopware Store.
