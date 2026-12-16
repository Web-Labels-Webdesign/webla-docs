# Field mapping and variants

> Part of the Plytix Connector. [Back to the usage guide](./usage.md)

## Overview

In Plytix you give every attribute in a channel an output label, such as `Product Title` or `Price (€)`. Those labels are the keys in the feed. The plugin cannot know what your fields are called, so you tell it in two places:

- The **Field mapping** card on the channel page holds the fields every product needs: SKU, parent SKU, variant SKUs, name and price.
- The [mapping page](#the-mapping-page) holds everything else: description, images, categories and the other product fields, variant options, properties, custom fields and translations. **Map feed labels** in the section **Further fields** of the card opens it.

**Location**: Catalogues → Plytix Connector → open a channel → **Field mapping** card

The defaults in the card are the labels Plytix uses for the fields every channel export has. A hint below each field shows its default. **Reset mapping to defaults** restores the defaults of these five fields; the mapping page stays as it is. Nothing changes until you click **Save**.

## Rules

**Choose the labels from the list.** Each field offers the labels of the last sync run, so a label you removed can be picked again. Before the first run, or for a label no run has found yet, type it. Upper and lower case, spaces and special characters must match Plytix. If you rename an output label in Plytix, update the mapping.

**Several labels: the first one with a value wins.** In the **Field mapping** card you can choose several labels per field. For each product, the plugin takes the first one that has a value. The default for the name is `Product Title, Label`: if a product has no Product Title, its Label is used. On the mapping page each field takes one label, except **Categories** (see [Categories](#categories)). Lists that already exist, such as the default `Main Image, Thumbnail` for **Cover image**, are kept and shown as one row with both labels. A new list cannot be created there: if you choose the field in another row, the list is gone.

**Not mapped: Shopware data stays untouched.** If a field is empty in the card, or no row on the mapping page uses it, the plugin never writes it. Whatever you enter in Shopware stays. This applies to **Name**, **Price**, **Description**, **Short description**, **EAN / GTIN**, **Active (status)**, **Maximum order quantity**, **Manufacturer**, **Categories**, **Cross-selling**, the properties, and to each text field of each translation separately. For images, neither **Cover image** nor **Images** may be mapped. If either one is mapped, the plugin manages the images.

There are limits:

- **SKU (product number)** must not be empty.
- Shopware needs a name and a price for a new product. If **Name** or **Price** is empty, the plugin keeps updating existing products, but new products fail with `PRODUCT_WRITE_FAILED`.
- The plugin always manages **Variant options**.

**Mapped, but no value: the value is cleared.** If a field is mapped and a product in the feed has no value for it, the plugin clears the field in Shopware, because Plytix is the source. The exceptions: a missing status means active, a main product without a name is skipped with its variants (`MAPPING_NAME_MISSING`), and so is a main product without a price (`MAPPING_PRICE_MISSING`), unless **Import missing prices as 0** is on. For a variant, an empty value means it inherits its main product's value.

## The fields on the channel page

| Field in the administration | Default | Target in Shopware | Notes |
| --- | --- | --- | --- |
| SKU (product number) | `SKU` | Product number | The identifier. Existing Shopware products with the same product number are taken over instead of duplicated. |
| Parent SKU | `Variant of` | Main product of a variant | Decides the variant structure. |
| Variant SKUs | `Variants` | Only used as a check | Contradictions with "Variant of" are reported as warnings. |
| Name | `Product Title`, `Label` | Name | Required for main products. |
| Price | `Price (€)` | Price | See below. |

### Prices

The price must be a plain number with a dot as decimal separator, such as `29.99` or `30`. Values like `29,99`, `1,299.00` or `29.99 €` are rejected (`MAPPING_PRICE_INVALID`).

A main product without a price is skipped with its variants (`MAPPING_PRICE_MISSING`). With [Import missing prices as 0](../configuration/settings.md#import-missing-prices-as-0) switched on, it is imported with the price 0 instead.

Every time a product is written, its price is replaced as a whole. Prices in other currencies that you added by hand in Shopware are lost. The currency of the feed prices, and whether they are gross or net, is set on the channel.

## Fields with a default on the mapping page

These product fields are mapped on the [mapping page](#product-fields). A new channel starts with the labels below. If a label is not in your feed, its row shows **Not in the last sync run**. A row with several labels, such as `Main Image, Thumbnail`, shows it only when none of its labels is in your feed.

| Product field | Default | Target in Shopware | Notes |
| --- | --- | --- | --- |
| Description | `Long Description` | Description | Line breaks are kept as line breaks. |
| Short description | `Short Description` | Custom field "Short description" in the set "Plytix" | See below. |
| EAN / GTIN | `GTIN` | EAN | |
| Manufacturer | `Brand` | Manufacturer | Found by name, or created. |
| Categories | `Categories` | Categories | See below. |
| Cover image | `Main Image`, `Thumbnail` | Cover image | Always part of the gallery too. |
| Images | `Assets` | Image gallery | Downloaded in the background. |
| Active (status) | `Status` | Active | See [Active (status)](#active-status). |
| Maximum order quantity | `Maximum Order Quantity` | Maximum order quantity | Must be a whole number above 0. |
| Cross-selling | `Cross-sell` | Cross-selling | Values in the form `SKU#quantity`; the quantity is ignored. Labelled groups in one text are also read, with separators you set, see [Cross-selling](#cross-selling). |

### Short description

Shopware has no field of its own for a short description. The plugin therefore creates a translatable custom field: set "Plytix", field "Short description". You find it with the product's custom fields. The storefront does not show it on its own; your theme has to output it.

### Categories

A category value is a path with `>` between the levels, such as `Website Taxonomy>Clothing>T-Shirts`. One value can hold several paths separated by `;`, such as `Plants & Grasses > Balls & more; Decor > Vases`. This works with any label you map to **Categories**, also a custom text attribute.

Unlike the other fields, **Categories** can take several labels, each in its own row of the mapping page, such as a main category attribute and a list attribute with extra categories. A product gets the paths of all of them. This also applies to a list of labels stored before version 1.2.0, which used only the first label with a value.

Which paths are imported depends on the [Category root in the feed](../configuration/settings.md#category-root-in-the-feed). If none of a product's paths starts with that root, the product gets no category, and the run reports `CATEGORY_OUTSIDE_ROOT`.

### Images

The plugin downloads images in the background through the `low_priority` queue. Each image URL is downloaded once and reused for every product that contains it. The images go into a "Plytix" folder below the product media folder in the media manager and use its thumbnail sizes. A file may be 50 MB at most.

Until the downloads are done, a product may show in the shop without a gallery or with part of it. In our tests 184 images took about one and a half minutes.

#### Image file names

By default an image keeps the file name from its URL, with a short code appended. On the mapping page, the row with the product field **Images** also has an **Image file name template**, for example `{sku}_{name}_{number}`, and a **Separator** (hyphen, underscore or none). Images then get names such as `tsh-11470-w_t-shirt-blue_1`, which helps image search.

| Variable | Value |
| --- | --- |
| `{parent_sku}` | SKU of the main product; empty for main products and products without variants. With three levels, this is the top level. |
| `{main_sku}` | SKU of the main product, like `{parent_sku}`; main products and products without variants use their own SKU, so it is never empty. |
| `{sku}` | SKU of the product whose gallery holds the image. |
| `{name}` | Name of the product in the base language; a variant without its own name uses its main product's. |
| `{number}` | Number of the image within the product: 1 is the cover, the other images follow in gallery order. |
| `{property:Color}` | Values of a variant option or property, here of the group "Color". Write the group as it is named on the mapping page (the Shopware property group), case does not matter. Up to three per template. The values are the ones from Plytix; several values of one property are joined, such as `cotton-polyester`. A variant without own properties uses its main product's; main products have no variant option, so that part is left out for them. |

- Names are lowercase; umlauts are transliterated (`ö` becomes `oe`). Characters that are not allowed in file names become the separator, which also joins the words of the name.
- A variable without a value is left out together with its separator, so a name never starts with a separator or contains two in a row.
- You may add fixed text, such as `shop-{sku}-{number}`. The template needs at least one variable.
- Each image is downloaded once and belongs to the first product that names it. Other products that share the image do not rename it, so its name does not change back and forth. Once its product no longer uses it, for example because the image left that gallery, the product was deleted or its SKU disappeared from the feed, the next changed product that has the image takes it over.
- If another file in the media manager already has the name, a short code is appended.
- An image is renamed whenever its name would change: after you set or change the template, the next run rewrites all products of the channel and renames their images; later, when a product's name or SKU changes in Plytix, or its images are reordered, which changes the number. A run in which the name stays the same does not rename anything.
- A new SKU in Plytix creates a new product in Shopware. It takes over the shared images once the old product is gone from the feed.
- Renaming changes the image URLs. Links to the old URLs outside the shop, for example in a Google Shopping feed, break until that feed is updated. Shopware refreshes cached product pages by itself, but not category pages: once the images are renamed, clear the cache under **Settings > System > Caches & indexes**, or listings show broken images until their cache expires.
- Clearing the template stops naming new images; renamed images keep their names.

### Cross-selling

The plugin writes cross-selling only once all products of a run exist. Each product gets one cross-selling of the type product list, named after the setting in the [Import settings](../configuration/settings.md#cross-selling-name). If the product already has a cross-selling of that name that you created in Shopware, the plugin uses it instead, as the setting [Existing cross-selling of the same name](../configuration/settings.md#existing-cross-selling-of-the-same-name) says. Other cross-sellings you create yourself are not touched.

The field may also hold labelled groups in one text, such as `Kunden kaufen auch:1151,1361,1021||Als Ergänzung empfehlen:1141`. Each group becomes its own cross-selling, named after its label, in the order of the feed. SKUs without a label, such as the Plytix list or a plain comma list, form the group named after the setting.

The row with the product field **Cross-selling** has three separators. The plugin does not guess them; it splits every text with the separators set here:

- **Separator between groups**, default `||`: splits the text into groups.
- **Separator after the label**, default `:`: splits each group at its first occurrence into label and SKUs.
- **Separator between SKUs**, default `,`: splits the SKUs of a group.

If the feed uses another separator, for example `Kunden kaufen auch:1151,1361|Zubehör:1141`, set it here, or the whole text is read as one group and the SKUs around the unknown separator are reported as `CROSS_SELLING_TARGET_UNKNOWN`. Spaces around a separator are ignored, so a space alone cannot be a separator; an empty field uses the default. The separators must differ, and none may contain another. A SKU that contains one of the separators is split. A Plytix list of `SKU#quantity` values keeps working unless a separator is `#` or occurs in its SKUs. A changed separator takes effect with the next run, even if the feed did not change. A label longer than 255 characters is skipped with its group and reported as `MAPPING_FIELD_INVALID`. If a group disappears from the feed, its cross-selling is deleted in the next run.

Targets must be imported by the same channel. Others are skipped with `CROSS_SELLING_TARGET_UNKNOWN`. If an entry points to the middle level of a three-level hierarchy, the cross-selling points to its main product instead, because middle levels do not exist in Shopware.

## The mapping page

Everything apart from the five fields in the **Field mapping** card is mapped on a page of its own, because a feed often has 40 labels or more. The page is titled **Field mapping** with the channel name, and it lists the labels that the last sync run found in your feed.

**Location**: open a channel → **Field mapping** card → **Further fields** → **Map feed labels**

### The flow

1. **First sync**: Save the channel and start a sync. It imports the products without variant options and properties and collects the labels of the feed. As long as no run has collected them, the page shows **No feed labels yet** with a **Sync now** button. Once the run has finished, the labels appear without reloading the page.
2. **Map the labels**: Decide for each label what it becomes in Shopware, see below.
3. **Save and sync**: The plugin saves the mapping and starts a sync right away. Because the mapping changed, this run rewrites all products of the channel with the new mapping. If a sync is already running, the new one starts as soon as it ends. A message tells you which of the two happened, and the **Runs** card at the bottom shows the progress. **Save** alone stores the mapping without a sync; the next scheduled, webhook or manual sync applies it.

### The list

The card **Feed labels** has one row per feed label:

- **Feed label**: the label, its value type (**Single** or **List**) and up to five sample values. A mapped label the last sync run did not find shows **Not in the last sync run**. A row with several labels shows it only when none of them was found.
- **Records**: how many products have a value, and how many of them are variants
- **Use as**: **Not assigned**, **Variant option**, **Property**, **Product field**, **Custom field**, **Translation** or **Ignore**
- **Target in Shopware**: the property group, product field, custom field, or language and text field the values go into

Labels you have already mapped come first, then every label that nothing uses yet, in alphabetical order. The labels of the five fields in the **Field mapping** card are not listed.

The search field and the filter (**All**, **Not assigned**, **Assigned**, **Ignored**, each with a count) help with long lists. To ignore many labels at once, tick their rows and click **Ignore selected**. Changed rows are marked **Changed**, and nothing is applied until you click **Save** or **Save and sync**.

**Suggestions**: Below the selection the page suggests a use. A label with short values that repeat across products is suggested as a variant option if its values differ between the variants of one main product, otherwise as a property. Identifiers, numbers, links and long texts get no suggestion. As long as the channel has no variant option yet, the suggested variant options are pre-selected. Check them before you save.

**Property group**: Pick an **Existing group** to put the values into exactly that group, whatever it is called. Otherwise enter a name: the plugin uses the group with that name, or creates it. Empty means the same as the feed label. Each group can be used only once for variant options and once for properties. Values are found by name within their group, or created. If you rename a group or value that the plugin created, your name stays.

If an existing group you picked is deleted later, every run reports `PROPERTY_GROUP_MISSING` and imports nothing for that label. Pick another group on the mapping page.

**Ignore**: An ignored label no longer appears as unassigned, also after later runs. Ignoring changes nothing in the shop, so the products are not rewritten. To see it again, set it back to **Not assigned**.

### Variant options

**Variant options** are the attributes your variants differ by, such as colour and size. The plugin builds the variant selection on the product page from them. A variant without a value for any variant option cannot be selected in the storefront and is reported with `MAPPING_VARIANT_OPTIONS_MISSING`. The plugin always manages variant options, even when none are mapped.

> **Products that already exist in your shop**: If the channel takes over products that already have variant options in Shopware, the first sync removes those options, because none are mapped yet. The sync after saving the mapping assigns them again. Run the first sync before the products are visible to customers, or at a quiet time.

> **Mapping everything as a property**: A label is either a variant option or a property. If no label is a variant option, existing variant options and the variant selection are removed with the next sync, and new variants are created without options, so customers cannot choose them. The mapping page warns about it, and every run reports `MAPPING_VARIANT_OPTIONS_UNMAPPED`. Values of variant options can be used as storefront filters as well, so they need no property on top.

### Properties

**Properties** are filterable product attributes such as material or gender. Several values of one attribute become several property values. If you remove a property, the next run removes that group's assignments from the products. If no property is mapped, the plugin does not touch properties.

Plytix labels such as `Option 1 Name - Size` do not work as variant options. In the demo feed they even hold swapped values. Always map the attributes that carry the actual values.

### Product fields

**Product field** puts a label's value into a regular Shopware product field. Pick the field in **Target in Shopware**. Each field takes one label, except **Categories**, which combines the paths of every row that uses it. For the [fields with a default](#fields-with-a-default-on-the-mapping-page), choosing the field in another row moves it there, and the previous row becomes **Not assigned**. The other fields are no longer offered once a row uses them.

| Product field | Feed value | Notes |
| --- | --- | --- |
| Description, Short description, EAN / GTIN, Manufacturer, Categories, Cover image, Images, Maximum order quantity, Cross-selling | Text or list | See [Fields with a default on the mapping page](#fields-with-a-default-on-the-mapping-page) |
| Active (status) | Text | Tick the values that make a product active, see [Active (status)](#active-status) |
| Width, Height, Length | Number | Choose the unit of the feed values: mm, cm, m or **Detect automatically**. Shopware stores millimetres. |
| Weight | Number | Choose kg, g or **Detect automatically**. Shopware stores kilograms. |
| Manufacturer product number | Text | |
| Min. order quantity, Purchase steps | Whole number from 1 | |
| Selling unit, Basic unit | Number | |
| Packaging unit, Packaging unit plural, Meta title, Meta description | Text up to 255 characters | Translated field, see below |
| SEO keywords | Text | Translated field; a list is joined with commas |
| Search keywords | Text or list | Translated field; each list entry becomes one keyword. A single text is split at the row's **Separator between keywords**, default `,`. Each keyword may have up to 255 characters. |
| Release date | Date such as `2026-10-30` | Also accepts a date with time, such as `2026-10-30T10:00:00+02:00` |
| Free shipping, Highlight product, Clearance sale | Yes/no | `true`/`false`, `yes`/`no`, `1`/`0`, upper or lower case |
| Tags | Text or list | Each list entry becomes one tag. Tags are found by name, or created. Tags you add by hand to a product are removed on the next write, as long as Tags is mapped. |
| Tax rate | Text or number | Assign a Shopware tax rate to each feed value, see [Tax rate](#tax-rate) |

Numbers may use a dot or a comma as decimal separator, such as `12.5` or `12,5`, but no thousands separator. A unit in the value is only allowed with **Detect automatically**. A value the plugin cannot read, or a text that is too long, is reported with `MAPPING_FIELD_INVALID` and not imported; the rest of the product is.

**Detect automatically** reads the unit from each value: `100 cm`, `1,5 m`, `100mm`, `450 g` or `2 kg`, in upper or lower case, with or without a space. A value without a unit counts as Shopware's unit: millimetres for lengths, kilograms for weight. A value with a unit of the wrong kind, such as `2 kg` for a width, or with an unknown unit is reported with `MAPPING_FIELD_INVALID` and left empty.

The usual rules apply: a field that is not mapped stays untouched, a mapped field without a value is cleared, and a variant with the same value as its main product inherits it. **Min. order quantity**, **Purchase steps** and the yes/no fields cannot be empty on a main product; without a value, they get Shopware's default (1, or no).

The translated fields only take the feed value for the base language of the channel and, if it is another language, the system default language. Translations of these fields in other languages are not imported yet; whatever Shopware has there stays.

### Custom fields

**Custom field** puts a label's value into a custom field. The list offers the active custom fields of every set assigned to products (Settings → System → Custom fields), and **Create new custom field**. Each custom field takes one label.

| Custom field type | Feed value | Notes |
| --- | --- | --- |
| Text, color | Text, number or list | A list is joined with commas. Shopware removes HTML tags from text fields. |
| Text editor | Text or HTML | Line breaks become `<br>` |
| Number | Number | Dot or comma as decimal separator, negative numbers are allowed. A whole number field takes whole numbers only. |
| Checkbox, switch | Yes/no | `true`/`false`, `yes`/`no`, `1`/`0` |
| Date | Date such as `2026-10-30` | Also with time |
| Selection | Text | Must match an option by its value or one of its labels, upper or lower case. Options are never created. |
| Multiple selection | Text or list | As above; options that match are imported even when others do not |

Media, entity and price fields cannot be mapped. The plugin's own short description field is filled by the product field **Short description**.

The usual rules apply: a custom field that is not mapped stays untouched, a mapped one without a value is cleared, and a variant with the same value as its main product inherits it. Like the translated product fields, custom fields only take the feed value for the base language and the system default language. If you remove the mapping, the values stay.

A value that does not fit is reported with `MAPPING_CUSTOM_FIELD_INVALID`. If a mapped custom field is deleted or deactivated, every run reports `CUSTOM_FIELD_MISSING` and imports nothing for that label.

> **User roles**: Users without administrator rights need the plugin's permissions to be saved again in their role before they see the custom fields.

#### Creating a custom field

If the shop has no suitable custom field yet, the import can create one:

1. Set the label to **Custom field** and choose **Create new custom field**.
2. Enter the label of the custom field. It starts as the feed label.
3. Pick the type: **Text**, **Whole number**, **Decimal number**, **Yes/no** or **Date and time**.

The technical name is derived from the label and shown below the fields. `Material (main fabric)` becomes `webla_plytix_material_main_fabric`: letters are lower-cased, ä, ö, ü and ß become ae, oe, ue and ss, and other characters become underscores. A label that gives the name of the plugin's own short description field, such as `Short description`, is rejected on save.

The next sync creates the field in the custom field set "Plytix", the plugin's set assigned to products, and fills it. If a custom field with that technical name already exists anywhere in the shop, the plugin uses it as it is and never changes it. Once the sync has created the field, the row shows it like any existing custom field.

> **Uninstalling**: If you uninstall the plugin without keeping its data, Shopware deletes the set "Plytix" and with it the fields the import created. The values stay on the products, but no longer show in the administration.

### Tax rate

Map **Tax rate** when one catalogue holds products with different tax rates, such as merchandise and food. The plugin lists up to five values the last sync found for the label. Choose a Shopware tax rate for each of them; with **Add feed value** you can enter further values. Upper and lower case do not matter. The names in Plytix and Shopware need not match.

- A product whose value is empty gets the tax rate of the channel. A value without a tax rate does too, and is reported with `MAPPING_TAX_UNMAPPED`.
- A variant without a value inherits the tax rate of its main product. A variant with another tax rate than its main product gets its own.
- Gross and net prices are calculated with the product's tax rate.

### Active (status)

Map **Active (status)** to the label that decides whether a product is active in Shopware, such as `Status` or `Active`. The plugin lists up to five values the last sync found for the label. Tick **Active** for the values that make a product active; all other values make it inactive. With **Add feed value** you can enter further values. Upper and lower case do not matter. Saving needs at least one ticked value, otherwise every product would become inactive.

- By default the label `Status` is mapped, with `Completed` as the active value. If your feed uses another label, choose **Active (status)** for that label; the field moves there.
- A product without a value is active. A variant without a value takes the status of its main product.
- With no label mapped to **Active (status)**, the plugin leaves the active state of the products alone.

**Example**: Your label `Active` has the values `active` and `inactive`. Choose **Active (status)** for `Active` and tick `active`.

### Translations

Plytix has no languages in the feed. Each language is an attribute of its own, such as `Spanish Product Title`. On the mapping page you assign those attributes to a language:

1. Set the label to **Translation**.
2. Choose the language from the languages of your shop, shown as name and locale code, such as `English (en-GB)`.
3. Choose the text field: **Name**, **Description** or **Short description**.

> **User roles**: Users without administrator rights need the plugin's permissions to be saved again in their role before the language list shows the shop's languages.

Each text field of a language takes one label. The plugin does not write text fields you leave unmapped in that language, so whatever Shopware has there stays. If a text field is mapped but a product has no value for it, the translation is cleared and Shopware shows the default language text.

Only these three fields are translated. Translations are stored by locale code, so every language of your shop with that locale gets them. The base language of the channel always gets the untranslated texts. If no Shopware language uses a mapped locale, the plugin skips it with `TRANSLATION_LANGUAGE_MISSING`. The default mapping has no translations. Channels created before version 1.0.0 keep their `es-ES` translations; set those labels to **Not assigned** if you do not sell in Spanish, so the warning does not show up in every run.

## How variants are built

Shopware has two levels: a main product and its variants. Plytix allows three, for example `TSH-11470` → `TSH-11470-W` (colour) → `TSH-11470-W-XL` (size). The plugin turns that into two levels:

- The top level becomes the main product.
- The bottom level becomes the variants.
- The middle level is not created as a product. Its values pass down to the variants below it: if a variant's field is empty, the plugin takes the middle level's value.

A product without variants becomes a normal standalone product.

### Inheritance

If a variant has the same value as its main product, the plugin writes that value as empty on the variant. Shopware then inherits it from the main product, as it does for variants. This applies to texts, price, EAN, status, maximum order quantity, product fields, manufacturer, categories, properties, images and cross-selling. A variant with an empty field inherits as well. If you later change the main product's value in Plytix, it changes for all inheriting variants too.

That is also why a variant's name is only set when it differs from its main product's name.

### Several values in one variant option

In Shopware a variant can have only one value per group. Plytix allows, say, two colours on one variant. The plugin joins the values into one: `Multicolor` and `White` become `Multicolor / White`.

### Variants whose main product is not in the feed

If the main product is missing from the feed, the plugin attaches the variant to its previous main product if this channel imported it before, otherwise to the already imported product with the SKU from "Variant of". If neither exists, the variant is skipped with `HIERARCHY_PARENT_NOT_IN_FEED`. So switch on the export of superior levels in Plytix, see [Set up the Plytix channel](../how_to.md#how-to-set-up-the-plytix-channel).

## FAQ

**Q: I renamed an attribute in Plytix, and now data is missing.**
A: The feed now uses the new label. Choose it in the **Field mapping** card or on the mapping page and save. The next run rewrites all products.

**Q: Can I maintain the description in Shopware instead of Plytix?**
A: Yes. On the mapping page, set the label mapped to **Description** to **Not assigned** and save. From then on the plugin writes no description, and your texts in Shopware stay. Translated descriptions are still written as long as a label is mapped as a **Translation** with **Description**. The same works for every other field; in the **Field mapping** card, empty the field.

**Q: How do I import the colours into the colour group my shop already has?**
A: On the mapping page, set the colour label to **Variant option** and pick your group under **Existing group**. The plugin then uses that group, whatever it is called, and adds missing values to it.

**Q: A label I do not need keeps showing up on the mapping page.**
A: Set it to **Ignore** and save. Ignored labels stay hidden under the filter **Ignored** and do not trigger a rewrite of the products.
