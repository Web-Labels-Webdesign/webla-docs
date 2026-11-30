# Configuration Settings

This document describes all settings of Property Links.

**Navigation**: Extensions → My extensions → Property Links → Configure

All settings can be defined per sales channel. Select the desired channel in the **Sales Channel** field at the top; without a selection, the values apply to all sales channels.

---

## Plugin Settings

### Activate plugin for this sales channel

| Property     | Value  |
| ------------ | ------ |
| **Type**     | Switch |
| **Default**  | Off    |
| **Required** | Yes    |

**Description**: Turns on the display of links in the storefront for the selected sales channel. If the switch is off, neither links nor tiles appear, not even in the CMS block.

---

### Display of property links as

| Property     | Value     |
| ------------ | --------- |
| **Type**     | Selection |
| **Default**  | Links     |
| **Required** | No        |

**Description**: Defines how the links appear automatically on the product detail page.

**Options**:
- `Links`: The property names or options in the property table become links. For each property, the link with the highest priority is used.
- `Link-Tiles`: A slider with tiles (image, title, description, link text) appears above or below the cross-selling.

**Use case**: Choose "Links" if the product page should stay simple, and "Link-Tiles" if you want to promote guides or posts visibly. You can additionally place a CMS block regardless of this setting.

---

### Position property links display on product page

| Property     | Value                   |
| ------------ | ----------------------- |
| **Type**     | Selection               |
| **Default**  | Above the Cross Selling |
| **Required** | No                      |

**Description**: Position of the tile slider. Only applies to **Link-Tiles**.

**Options**:
- `Above the Cross Selling`: slider above the cross-selling area.
- `Under the Cross Selling`: slider below the cross-selling area.
- `No automatic output (CMS block only)`: no automatic slider; the tiles only appear where you have placed the CMS block.

**Use case**: Use "No automatic output" if you control the tiles exclusively via Shopping Experiences and do not want a second slider at the cross-selling.

---

### Hide headline of the tiles at the cross selling

| Property     | Value  |
| ------------ | ------ |
| **Type**     | Switch |
| **Default**  | Off    |
| **Required** | No     |

**Description**: Hides the headline of the slider above or below the cross-selling. The CMS block has its own setting.

---

### Headline of the tiles at the cross selling

| Property     | Value                                                                    |
| ------------ | ------------------------------------------------------------------------ |
| **Type**     | Text (translatable per language)                                         |
| **Default**  | "You might also be interested in" / "Das könnte Sie auch interessieren" |
| **Required** | No                                                                       |

**Description**: Text of the headline above the slider at the cross-selling. Use the **globe icon** on the field to edit the text per language. It is stored as the snippet `webla.propertyLinks.crossSellingHeadline` and can also be edited under **Settings → Snippets**.

---

### Only show links with these tags

| Property     | Value              |
| ------------ | ------------------ |
| **Type**     | Multiple selection |
| **Default**  | empty (all)        |
| **Required** | No                 |

**Description**: Limits the automatic output (links in the table or tiles at the cross-selling) to links with at least one of the selected tags. Only tags that are attached to links are available. The CMS block has its own tag selection.

**Use case**: Tag care instructions with "Care" and guides with "Guide". If you select "Care" here, only the care instructions appear at the cross-selling, while a CMS block shows the guides.

---

## Tile slider at the cross-selling

These settings apply to the tiles above or below the cross-selling. The CMS block has its own settings (see [CMS Block](../usage/cms-block.md)).

| Setting                                      | Type      | Default | Description |
| -------------------------------------------- | --------- | ------- | ----------- |
| **Minimum tile width (px)**                  | Number    | 280     | The slider uses it to calculate how many tiles fit side by side (100–800). 280 results in about 4 tiles on desktop, 2 on tablet, 1 on smartphone. |
| **Maximum image height (px, 0 = unlimited)** | Number    | 300     | Limits the height of the tile image (16:10 format, cropped if necessary). Tiles grow with their content and are equally high within one slider. |
| **Maximum number of tiles (0 = all)**        | Number    | 12      | Maximum number of tiles. Sorted by priority, with equal priority by name. |
| **Navigation arrows**                        | Selection | Outside | Position of the arrows: *Outside*, *Inside* or *None*. |
| **Rotate automatically**                     | Switch    | Off     | The slider scrolls automatically and starts again at the beginning after the last tile. |
| **Autoplay interval (ms)**                   | Number    | 5000    | Time between two changes, only with *Rotate automatically*. At least 1000. |
| **Animation speed (ms)**                     | Number    | 300     | Duration of the transition animation. |
| **Spacing between tiles (px)**               | Number    | 16      | Horizontal spacing between two tiles. |

---

## Tile design

Applies to all tiles (cross-selling and CMS block). Empty colour fields or 0 for font sizes mean: use the value from the theme.

| Setting                                  | Type         | Default | Description |
| ---------------------------------------- | ------------ | ------- | ----------- |
| **Tile corner radius (px)**              | Number       | 12      | Corner rounding. 0 = square. |
| **Title colour**                         | Colour picker | empty  | Colour of the tile title. Empty = headline colour of the theme. |
| **Title font size (px, 0 = theme H3)**   | Number       | 0       | Font size of the tile title. 0 = theme H3 including responsive scaling. |
| **Text colour**                          | Colour picker | empty  | Colour of the description. Empty = text colour of the theme. |
| **Text font size (px, 0 = theme)**       | Number       | 0       | Font size of the description. 0 = theme font size. |

> The hover colour of the tiles can be adjusted in the theme via the CSS variable `--webla-tile-accent`.

---

## Recommended Configurations

### Simple: links in the property table

| Setting                                | Recommended value |
| -------------------------------------- | ----------------- |
| Activate plugin for this sales channel | On                |
| Display of property links as           | Links             |

### Guides prominently as tiles

| Setting                                | Recommended value       |
| -------------------------------------- | ----------------------- |
| Activate plugin for this sales channel | On                      |
| Display of property links as           | Link-Tiles              |
| Position                               | Above the Cross Selling |
| Maximum number of tiles                | 4                       |

### Tiles via Shopping Experiences only

| Setting                                | Recommended value                    |
| -------------------------------------- | ------------------------------------ |
| Activate plugin for this sales channel | On                                   |
| Display of property links as           | Links or Link-Tiles                  |
| Position                               | No automatic output (CMS block only) |
