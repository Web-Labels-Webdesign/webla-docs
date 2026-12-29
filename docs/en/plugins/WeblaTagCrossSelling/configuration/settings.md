# Configuration Settings

This page describes the plugin configuration and the fields on the tag.

**Navigation**: Extensions → My extensions → **⋯** menu of the plugin → Configure

---

## General

You can set all options for all sales channels or for a single one. Select the sales channel at the top of the page.

### Position of Tag-Cross-Selling

| Property     | Value             |
| ------------ | ----------------- |
| **Type**     | Select            |
| **Default**  | As separate tab   |
| **Required** | No                |

**Description**: Defines where the tag cross-sellings appear on the product page.

**Options**:

- `Above cross-selling`: Separate sliders before the Shopware cross-selling.
- `Below cross-selling`: Separate sliders after the Shopware cross-selling.
- `As separate tab`: Additional tabs next to the Shopware cross-sellings.

**Use case**: Choose `Above cross-selling` if your tag recommendations should be visible without clicking a tab.

### Sort Shopware and tag cross-selling tabs together by position

| Property     | Value      |
| ------------ | ---------- |
| **Type**     | Checkbox   |
| **Default**  | Disabled   |
| **Required** | No         |

**Description**: Sorts the tabs of the Shopware cross-sellings and the tag cross-sellings together by **Position**. When disabled, the Shopware tabs always come before the tag tabs.

**Good to know**:

- The option only applies to the position `As separate tab`.
- If positions are equal, the Shopware cross-selling comes first.
- Tag cross-sellings created with version 2.1.0 or earlier may be stored with the position `0` although the field shows `1`. These come first. Enter a different position to change that.

### Randomize product order in the tag-cross-sellings

| Property     | Value      |
| ------------ | ---------- |
| **Type**     | Checkbox   |
| **Default**  | Disabled   |
| **Required** | No         |

**Description**: Reshuffles the products in all tag cross-sellings on every page view. This also works with the HTTP cache enabled, because the products are fetched again after the page has loaded.

**Good to know**:

- The sorting set on the tag and the manual order are not used.
- The product limit of a dynamic product group still applies, so customers see a different selection on each view.
- For product groups with more than 500 products, each view draws from a random section of 500 products.

---

## Settings on the tag

**Navigation**: Settings → Tags → edit tag → Cross-Selling

| Field              | Visible for type        | Default                 | Description |
| ------------------ | ----------------------- | ----------------------- | ----------- |
| **Title**          | all                     | empty                   | Required. Heading of the tab or slider in the shop. |
| **Active**         | all                     | on                      | Shows or hides this cross-selling. |
| **Type**           | all                     | Dynamic product group   | Determines where the products come from. |
| **Position**       | all                     | 1                       | Order when a product has several tags, optionally also relative to the Shopware cross-sellings. The lowest number comes first. |
| **Product stream** | Dynamic product group   | empty                   | The product group whose products are shown. |
| **Sorting**        | Dynamic product group   | Name                    | Price ascending or descending, name, release date ascending or descending. |
| **Product limit**  | Dynamic product group   | 12                      | Maximum number of products. `0` means no limit. |
| **Product**        | Manual selection        | empty                   | Search for products and add them to the list. |

!!! note "Different labels"
    Depending on your Shopware version, the types are called **Dynamic product group** and **Manual selection** or **Product stream** and **Product list**. Other field names may differ slightly too. They work the same way.
