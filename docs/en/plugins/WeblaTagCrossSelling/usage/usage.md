# Usage Guide

This page explains how to create tag cross-sellings and how they appear in the shop.

---

## Create cross-selling on a tag

**Location**: Settings → Tags

1. Click **⋯ → Edit tag** next to the tag.
2. Switch to the **Cross-Selling** tab.
3. Enter a **Title**, for example "Matching accessories".
4. Choose the **Type** and the products.
5. Click **Save**.

For a new tag, the **Cross-Selling** tab is locked. Save the tag first, then open it again. Each tag can have one cross-selling.

### Dynamic product group

The plugin shows the products of the selected product group. When its contents change, the cross-selling changes too. You create product groups in Shopware under **Catalogues → Dynamic product groups**.

### Manual selection

Search for products or individual variants in the product field and select them. Clicking a selected product again removes it. Change the order in the table using the arrows in the **Position** column.

---

## Assign the tag to products

There are two ways:

- **On the product**: Enter the tag under **Catalogues → Products → [Product]** in the **Categories and tags** section.
- **On the tag**: Select several products at once in the **Assignments** tab.

---

## Display in the shop

Tag cross-sellings appear in the cross-selling area of the product page. The plugin takes the look of the product boxes from the **Cross-selling** element in your product page layout.

- If a product has several tags, all active cross-sellings appear one after another, sorted by **Position**.
- Shopware tabs come before the tag tabs unless [joint sorting](../configuration/settings.md#sort-shopware-and-tag-cross-selling-tabs-together-by-position) is enabled.
- A cross-selling without any products to show is skipped.
- Only products that are active and visible in the sales channel are shown.
- The product being viewed is not hidden automatically. It appears if it belongs to the product group or list.

---

## Troubleshooting

### The cross-selling does not appear

Check in this order:

1. Does the product have the tag?
2. Is the cross-selling on the tag **Active**?
3. Is a product group selected, or are products assigned?
4. Are these products active and visible in the sales channel?
5. Does the product page layout contain the **Cross-selling** element?

Then clear the cache under **Settings → Caches & indexes**.

### The Cross-Selling tab cannot be clicked

The tag has not been saved yet. Save it and open it again.

### The tab or slider has no heading

The **Title** is missing on the tag. Enter it in the **Cross-Selling** tab and save.

### The configured sorting is ignored

The [random order](../configuration/settings.md#randomize-product-order-in-the-tag-cross-sellings) is enabled in the plugin configuration. Disable it to use the sorting again.

### The random order does not change

The products are loaded by JavaScript. Themes with their own design for the tag cross-selling may lack this. Test the product page with the Shopware default theme and contact the theme vendor if necessary.
