# Usage Guide

This guide describes all features of Property Links.

---

## Table of Contents

- [Creating links](#creating-links)
- [Assigning links](#assigning-links)
- [Multiple links and priority](#multiple-links-and-priority)
- [Tags: grouping links](#tags-grouping-links)
- [Multiple languages](#multiple-languages)
- [Admin Panel Features](#admin-panel-features)
- [Storefront Features](#storefront-features)
- [Troubleshooting](#troubleshooting)

---

## Creating links

### What it does

A link describes the target and the content shown for a property: a URL, an image and texts for the tile. A link can be assigned to any number of properties.

### How to use it

1. Open **Catalogues → Property links**.
2. Click **Add new link**.
3. Fill in the fields:

| Field | Meaning |
| --- | --- |
| **Name** | Internal name, not shown in the storefront. Required only in the default language; other languages use it as long as you do not enter a name of their own. |
| **Link (URL)** | Target of the link, e.g. `/guides/materials/` or `https://…`. |
| **Open link in** | *Automatic* (own pages in the same tab, external pages in a new tab), *Same tab* or *New tab*. |
| **rel attributes** | Optional `nofollow`, `sponsored`, `ugc`. For a new tab, `noopener` is added automatically. |
| **Active** | Only active links appear in the storefront. |
| **Priority** | Whole number, default 0, higher = more important. See [Multiple links and priority](#multiple-links-and-priority). |
| **Image** | Image of the tile. |
| **Title** | Optional headline of the tile. |
| **Description** | Text of the tile (text editor). |
| **Link text** | Optional, e.g. "Learn more". Shown in the tile as a text link with an arrow below the description. |
| **Sales channels** | The link only appears in the selected sales channels. Without a selection it is not shown anywhere. |
| **Tags** | Optional, for filtering and grouping the output. |

4. Click **Save**.

### Tips & Best Practices

- Use descriptive names such as "Cotton guide" so you can easily find the link when assigning it.
- Use the arrow on the **Save** button and choose **Save and duplicate** to create similar links quickly. The copy takes over the content of all languages, the image, link settings, priority, sales channels and tags, but no assignments to properties.

---

## Assigning links

### What it does

The assignment determines on which products a link appears: on all products that have the assigned property or option.

### How to use it

1. Open **Catalogues → Properties** and select a property group, e.g. "Material".
2. **For the whole group**: In the card **Property links for group**, select one or more links in the **Links** field and click **Save**.
3. **For an option**: Open an option (e.g. "Cotton") for editing in the options area, select the desired links in the **Links** field and click **Apply**.

> The group assignment is saved with **Save** on the property, the option assignment with **Apply** in the dialog. For a newly created property, both are only stored with **Save**. **Cancel** discards the change.

### Tips & Best Practices

- Group assignments suit general guides ("All about materials"), option assignments suit specific content ("Caring for cotton").
- The assignment applies to the currently selected language. Check the language selection at the top right before assigning.
- The card **Currently assigned to** on the detail page of a link shows the properties and options it is assigned to.

---

## Multiple links and priority

You can assign several links to a property or option:

- **Tiles**: All assigned links appear, sorted by **Priority** (highest first) and, with equal priority, by name.
- **Links in the property table**: For each property or option, only the link with the highest priority is used.

The priority also determines which tiles are shown when **Maximum number of tiles** is limited.

---

## Tags: grouping links

Use tags to define which links appear where:

1. Assign tags to the links, e.g. "Guide" and "Care".
2. In the plugin configuration, select the tags for the automatic output under **Only show links with these tags**.
3. Choose a separate tag selection in each CMS block.

Empty always means: all links of the product.

---

## Multiple languages

- You maintain **Name, Title, Description and Link text** per language using the language selection at the top right of the detail page. If a translation is missing, the text of the default language is used.
- **Assignments** apply per language. This way a German storefront can point to a different guide than the English one.
- **URL, link target, rel attributes, priority, image, sales channels and tags** apply to all languages.

---

## Admin Panel Features

### Link overview

**Location**: Catalogues → Property links

**Purpose**: All links at a glance, with columns for active status, priority, tags and sales channels.

**How to use**:
1. Filter by active status, tags and sales channels using the sidebar.
2. Change **Active** and **Priority** directly in the list (double-click the row).
3. Use the context menu (**…**) of a row to edit, duplicate or delete a link.

### Plugin configuration

**Location**: Extensions → My extensions → Property Links → Configure

**Purpose**: Define display type, position, headline, tags, slider and tile design. All settings: [Configuration Settings](../configuration/settings.md).

### CMS block in Shopping Experiences

**Location**: Content → Shopping Experiences → layout of type *Product page* or *Listing page*

**Purpose**: Place tiles anywhere on the product or category page. Details: [CMS Block](cms-block.md).

---

## Storefront Features

### Links in the property table

**Where it appears**: Product detail page, property table (with **Display as: Links**).

**What customers see**: Property names or options with an assigned link are highlighted as a link and lead to the target page.

### Tile slider

**Where it appears**: above or below the cross-selling (with **Display as: Link-Tiles**) and wherever a CMS block is placed.

**What customers see**: Tiles with image, title, description and optional link text. The whole tile is clickable if a URL is set. All tiles of a slider have the same height.

**Customisation options**: Tile size, number and slider behaviour in the plugin configuration (cross-selling) or in the CMS block; colours, font sizes and corner radius under **Tile design**.

---

## Troubleshooting

### The link does not appear in the storefront

**Symptom**: Neither link nor tile is visible on the product page.

**Cause**: Usually one of the requirements is not met.

**Solution**: Check in this order:
1. **Activate plugin for this sales channel** is switched on.
2. The link is **Active** and assigned to the correct **Sales channel**.
3. The link is assigned to the property or option **in the language of the storefront**.
4. The product has this property.
5. A **tag selection** in the configuration or the CMS block does not exclude the link.
6. Clear the cache under **Settings → System → Caches & indexes**.

### Two sliders appear

**Symptom**: Tiles appear at the cross-selling and additionally in the CMS block.

**Cause**: The CMS block is rendered regardless of the position at the cross-selling.

**Solution**: Set **Position** to **No automatic output (CMS block only)** or separate both outputs using tags.

### The wrong link is used in the table

**Symptom**: With several links, the link leads to the wrong target.

**Cause**: The table only uses the link with the highest priority.

**Solution**: Increase the **Priority** of the desired link.

---

## Related Documentation

- [CMS Block](cms-block.md)
- [Configuration Settings](../configuration/settings.md)
- [How-To Guides](../how-to.md)
