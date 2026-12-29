# How-To Guides

Step-by-step workflows for common tasks with Tag Cross-Selling.

---

## How the plugin works

```
Customer opens product page → Plugin checks the product's tags → Cross-sellings of these tags appear
```

---

## Common workflows

### How to: Set up cross-selling for a product series

**Goal**: All devices in a series show the same accessories.

**Prerequisites**: A dynamic product group with the accessories exists.

1. Open `Settings → Tags`, create the tag "Cordless drill 18V" and save it.
2. Click **⋯ → Edit tag** next to the tag.
3. In the **Assignments** tab, select the devices in the series.
4. Switch to the **Cross-Selling** tab and enter the title "Matching batteries".
5. Choose **Dynamic product group** as the type, then the product group with the accessories.
6. Set sorting and product limit and click **Save**.

**Result**: Every product page in the series shows the batteries. New devices only need the tag.

---

### How to: Recommend individual products in a fixed order

**Goal**: You decide which products appear in which place.

1. Open the tag under `Settings → Tags` and switch to the **Cross-Selling** tab.
2. Choose **Manual selection** as the type.
3. Search for the products and add them.
4. Order them in the table using the arrows in the **Position** column.
5. Click **Save**.

**Result**: The slider shows the products in your order, as long as the random order is disabled.

---

### How to: Sort several tag cross-sellings

**Goal**: A product with the tags "Accessories" and "Care" should show the accessories first.

1. Enter `1` as the **Position** in the cross-selling of the tag "Accessories" and save.
2. Enter `2` as the **Position** for the tag "Care" and save.

**Result**: The accessories come before the care products.

---

### How to: Place a tag tab before the Shopware cross-selling

**Goal**: The tab of the tag cross-selling comes before the cross-selling set directly on the product.

1. Open `Extensions → My extensions` and click **⋯ → Configure** on the plugin.
2. Choose `As separate tab` as the position.
3. Enable **Sort Shopware and tag cross-selling tabs together by position** and click **Save**.
4. Enter `1` as the **Position** in the cross-selling of the tag and save.
5. Enter `2` as the **Position** in the cross-selling on the product and save.

**Result**: The tag tab comes first and is selected when the product page opens.

---

### How to: Shuffle recommendations on every view

**Goal**: Customers keep seeing different products from a large product group.

1. Open `Extensions → My extensions` and click **⋯ → Configure** next to the plugin.
2. Enable **Randomize product order in the tag-cross-sellings**.
3. Click **Save**.

**Result**: The products change on every page view. The setting applies to all tag cross-sellings in the sales channel.

---

### How to: Hide a cross-selling temporarily

1. Open the tag under `Settings → Tags` and switch to the **Cross-Selling** tab.
2. Turn off **Active** and click **Save**.

**Result**: The cross-selling disappears from the shop. All settings are kept.

---

## What to avoid

- ❌ **Deleting a tag to hide its cross-selling**: This deletes the cross-selling as well. Turn off **Active** instead.
- ❌ **Including the tagged products in their own product group**: The product being viewed then recommends itself.
- ❌ **Deleting the data on uninstall if you plan to use the plugin again**: All tag cross-sellings are lost.
