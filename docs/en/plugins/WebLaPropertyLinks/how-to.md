# How-To Guides

Step-by-step workflows for common tasks with Property Links.

---

## How the plugin works

```
Create link → assign to a property/option → appears on all products with this property
```

**Example flow**:
1. You create the link "Cotton guide" and assign it to the option "Cotton".
2. A customer opens a product with the material "Cotton".
3. In the property table, "Cotton" is linked, or a tile with the guide appears.

---

## Common Workflows

### How to: Link an option to a guide

**Goal**: "Cotton" in the property table leads to the cotton guide.

**Time required**: about 5 minutes

**Prerequisites**:
- The guide exists as a page, blog post or category in the shop.
- **Activate plugin for this sales channel** is switched on, **Display as** = *Links*.

**Steps**:

1. **Create the link**
   - Navigate to: `Catalogues → Property links → Add new link`
   - **Name** "Cotton guide", **Link (URL)** e.g. `/guides/cotton/`, switch on **Active**
   - Select your shop under **Sales channels** and click **Save**

2. **Assign**
   - Navigate to: `Catalogues → Properties → Material`
   - Edit the option "Cotton", select "Cotton guide" in the **Links** field and click **Apply**

3. **Check**
   - Open a product with material "Cotton" in the storefront

**Result**: In the property table, "Cotton" is highlighted as a link.

**Troubleshooting**: If no link appears, check the sales channel, the language of the assignment and the cache (see [Troubleshooting](usage/usage.md#troubleshooting)).

---

### How to: Show guides as tiles above the cross-selling

**Goal**: Matching guides as tiles with images on the product page.

**Time required**: about 10 minutes

**Prerequisites**:
- Links with **Image**, **Title** and **Description** are created and assigned.

**Steps**:

1. **Change the display type**
   - Navigate to: `Extensions → My extensions → Property Links → Configure`
   - **Display as** = *Link-Tiles*, **Position** = *Above the Cross Selling*

2. **Set the headline**
   - In the field **Headline of the tiles at the cross selling**, use the globe icon to enter the text per language

3. **Adjust the slider** (optional)
   - Under **Tile slider at the cross-selling**, set e.g. **Maximum number of tiles** = 4

4. **Save**

**Result**: A slider with the tiles appears above the cross-selling, sorted by priority.

---

### How to: Place tiles below the description using Shopping Experiences

**Goal**: The tiles appear directly below the product description instead of at the cross-selling.

**Time required**: about 10 minutes

**Steps**:

1. **Turn off the automatic output**
   - `Extensions → My extensions → Property Links → Configure`
   - **Position** = *No automatic output (CMS block only)*

2. **Place the block**
   - `Content → Shopping Experiences`, open a product page layout
   - Drag the block **Slider - Property links** (category **Commerce**) below the description
   - Define headline, tags and slider options in the **Element settings**

3. **Assign and save the layout**

**Result**: The tiles appear only at the selected position. Details: [CMS Block](usage/cms-block.md).

---

### How to: Different targets per language

**Goal**: The German storefront links to the German guide, the English storefront to the English one.

**Steps**:

1. Create two links (one with the German and one with the English URL).
2. Under `Catalogues → Properties`, set the language at the top right to *Deutsch* and assign the German link.
3. Switch the language to *English* and assign the English link.

**Result**: Each storefront language shows its own link.

---

## Quick Reference

| Task | Key steps | Required settings |
| --- | --- | --- |
| Link in the table | Create link, assign option | Activate, Display as: Links |
| Tiles at the cross-selling | Links with image/text, assign | Display as: Link-Tiles, Position |
| Tiles via CMS block | Place block in product page layout | Activate; optionally Position: CMS block only |
| Separate content | Assign tags | Tag selection in configuration and block |
| Control order | Set priority | – |

---

## Best Practices

1. **Do not forget the sales channel**: Without an assigned sales channel, a link appears nowhere.
2. **Use landscape images**: The tile shows images in 16:10 format; subjects in the centre of the image stay visible when cropped.
3. **Set priority deliberately**: With several links on one property, it decides the link in the table and the order of the tiles.

## What to Avoid

- Assignments in the wrong admin language – they only apply to that language.
- Tiles at the cross-selling and in the CMS block with the same content – use tags or *No automatic output* to avoid duplicate tiles.
