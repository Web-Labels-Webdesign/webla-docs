# CMS Block

> Part of Property Links – [See main guide](./usage.md)

## Overview

With the CMS block **Slider - Property links** you place the tiles anywhere in a Shopping Experience layout for product or category pages, for example directly below the product description or above the product listing. The block has its own settings for headline, tags and slider.

Which links appear depends on the layout type:

| Layout type | Links shown |
| --- | --- |
| **Product page** | Links of the properties of the respective product. |
| **Listing page** (category) | Links of the properties of all products shown in the category – including subcategories or all products of the dynamic product group. Active filters in the listing do not change the selection. |

The block is not available in layouts of type **Shop page** and **Landing page**.

## Prerequisites

- **Activate plugin for this sales channel** is switched on in the plugin configuration.
- The layout is of type **Product page** or **Listing page** and assigned to the product or category.

The block is rendered regardless of **Display as** and **Position**, so also with *Display as: Links*. You can use it several times per layout.

## Detailed Usage

### Adding the block

1. Open **Content → Shopping Experiences** and a layout of type **Product page** or **Listing page**.
2. Open the blocks in the sidebar and select the category **Commerce**.
3. Drag the block **Slider - Property links** to the desired position.
4. Save the layout and assign it to the product or category.

### Replacing an element in an existing block

1. Click the element of an existing block in the layout.
2. Choose the **Replace element** icon.
3. Select **Slider - Property links**.

### Configuring the element

Click the element and then the gear icon (**Element settings**).

| Setting | Default | Description |
| --- | --- | --- |
| **Display headline** | On | Shows or hides the headline above the slider. |
| **Headline** | empty | Custom text; empty = default headline from the snippets. |
| **Only show links with these tags** | empty (all) | Shows only links with at least one of the selected tags. |
| **Minimum tile width (px)** | 280 | The slider uses it to calculate the number of tiles side by side (100–800). |
| **Maximum image height (px, 0 = unlimited)** | 300 | Limits the height of the tile image. |
| **Maximum number of tiles (0 = all)** | 12 | Maximum number of tiles, sorted by priority and name. |
| **Navigation arrows** | Outside | *Outside*, *Inside* or *None*. |
| **Rotate automatically** | Off | The slider scrolls on automatically. |
| **Autoplay interval (ms)** | 5000 | Only visible if *Rotate automatically* is active. |
| **Animation speed (ms)** | 300 | Duration of the transition animation. |
| **Spacing between tiles (px)** | 16 | Horizontal spacing between the tiles. |

Colours, font sizes and corner radius of the tiles are set centrally in the plugin configuration under **Tile design**.

## Examples

### Example 1: Guides below the description, care instructions at the cross-selling

**Goal**: Guides prominently below the description, care instructions further down.

**Steps**:
1. Tag the links with "Guide" or "Care".
2. Plugin configuration: **Display as** = *Link-Tiles*, **Position** = *Under the Cross Selling*, **Only show links with these tags** = "Care".
3. Place the CMS block below the product description and select the tag "Guide" there.

**Result**: Two sliders with different content, without duplicate tiles.

### Example 2: CMS block only

**Goal**: Tiles exclusively at a position of your choice.

**Steps**:
1. Plugin configuration: **Position** = *No automatic output (CMS block only)*.
2. Place the CMS block at the desired position.

**Result**: No slider appears at the cross-selling; the tiles are only shown in the CMS block.

### Example 3: Guides on the category page

**Goal**: In the category "T-shirts", the material guides appear above the listing.

**Steps**:
1. Tag the material guides with "Material".
2. Open the listing page layout of the category and drag the block above the product listing.
3. Select the tag "Material" in the element and e.g. **Maximum number of tiles** = 4.

**Result**: Above the listing, the guides for the materials found in the products of the category appear, sorted by priority.

## FAQ

**Q: Which links does the block show on a category page?**
A: The links of all properties and property groups found in the products shown in the category. In large categories these can be many – narrow the selection down using tags and **Maximum number of tiles**.

**Q: Do the tiles change when a customer filters the listing?**
A: No. The block always shows the links for all products of the category, regardless of active filters.

**Q: Does the block also work on shop pages or landing pages?**
A: No. There are no products there from whose properties links could be determined, so the block is not offered in these layout types.

**Q: Why does the block show sample images in the layout editor?**
A: The editor shows a preview. The real links appear in the storefront on the product and category pages.
