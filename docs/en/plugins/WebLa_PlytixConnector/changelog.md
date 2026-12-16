**Changelog — Plytix Connector**

All notable changes to the Plytix Connector for end users.

---

# 1.7.0

_Released 2026-12-15_

**New Features**

- **Existing cross-sellings of the same name**: The import settings have the new selection **Existing cross-selling of the same name**. If a product already has a cross-selling you created in Shopware with the name of a cross-selling group from the feed, the plugin no longer creates a second one next to it. **Replace products** (default) gives the existing cross-selling exactly the products from Plytix; **Add missing products** appends the missing ones and keeps the products you assigned by hand; **Leave unchanged** does not touch it. Name, position, active state and display settings such as sorting and limit stay as you set them. Cross-sellings with a dynamic product group are always left unchanged.
- **Event for finished runs**: Other plugins can react to the end of a sync run. The plugin dispatches `WebLa\PlytixConnector\Run\SyncRunFinishedEvent` once per run, whether it completed, failed, was skipped or was aborted, with the run, channel, status, trigger and counters.

**Bug Fixes**

- **Duplicate cross-sellings**: Cross-sellings the plugin created next to one of the same name that you had set up yourself are deleted with the next run that is not skipped. If the feed did not change, start a run with `--force` on the command line to clean them up at once.

**Improvements**

- **Existing shops**: With the default **Replace products**, products you assigned by hand to a cross-selling with the name of a feed group are replaced with the products from Plytix in the next run. Choose **Add missing products** or **Leave unchanged** before that run if you want to keep them. Choosing one of these rewrites all products of the channel once.

# 1.6.0

_Released 2026-12-14_

**New Features**

- **Main product SKU in image file names**: The image file name template has the new variable `{main_sku}`. It is the SKU of the main product, like `{parent_sku}`, but main products and products without variants use their own SKU, so it is never empty. A template such as `{main_sku}_{number}` thus names the images of every product, while `{parent_sku}` alone leaves images of products without variants unrenamed.

# 1.5.0

_Released 2026-12-14_

**New Features**

- **Cross-selling separators**: On the mapping page, the row with the product field **Cross-selling** has three separators: between groups (default `||`), after the label (default `:`) and between SKUs (default `,`). Set them if your feed uses other separators, for example `Customers also bought:1151;1361|Accessories:1141`. The separators must differ, and none may contain another. A changed separator takes effect with the next run, even if the feed did not change.
- **Search keyword separator**: The row with the product field **Search keywords** has a **Separator between keywords**, default `,`. A single text from the feed is split into one search keyword per part; a list from Plytix stays as it is.

**Bug Fixes**

- **Long search keyword texts**: A search keyword text with several comma-separated keywords and more than 255 characters in total was rejected with `MAPPING_FIELD_INVALID` and not imported. It is now split into single keywords; only a single keyword over 255 characters is still reported.

**Improvements**

- **One-time rewrite after the update**: The first run after the update rewrites all products of every channel once, even if the feed did not change. A search keyword text with commas now becomes several keywords instead of one.

# 1.4.0

_Released 2026-12-10_

**New Features**

- **Image file names from a template**: On the mapping page, the row with the product field **Images** has an **Image file name template**, such as `{sku}_{name}_{number}`, and a **Separator** (hyphen, underscore or none). Images then get names such as `tsh-11470-w_t-shirt-blue_1` instead of the names from their URLs. Variables are `{parent_sku}`, `{sku}`, `{name}` and `{number}` (1 is the cover). A variable without a value is left out together with its separator. Without a template, nothing changes.
- **Property values in image file names**: The template can use up to three variant options or properties, such as `{property:Color}`, named as the group on the mapping page. Several values of one property are joined, such as `cotton-polyester`.
- **Renaming follows the product**: Images are renamed when their name changes, for example after a new template, a changed product name, SKU or property value, or a new image order. A run in which the name stays the same renames nothing. An image that several products share keeps the name of the product that named it first. If two different images would get the same name, the second gets a short code appended. A failed rename is reported with the new warning `MEDIA_RENAME_FAILED`.
- **Labelled cross-selling groups**: A cross-selling value can hold several groups with their own names in one text, such as `Customers also bought:1151,1361||Recommended additions:1141`. Each group becomes its own cross-selling, named after its label, in the order of the feed. SKUs without a label keep using the cross-selling name from the import settings. A group that disappears from the feed is deleted with the next run.

**Improvements**

- **Note on renamed images**: Renaming changes the image URLs. Setting or changing the template rewrites all products of the channel once. Shopware refreshes cached product pages by itself; clear the cache afterwards so category pages show the new images.

# 1.3.0

_Released 2026-12-07_

**Breaking Changes**

- **Console command renamed**: The command is now `webla:plytix:channel:sync`. The old name `plytix:channel:sync` no longer exists. Change cron jobs and scripts that call it.
- **API paths renamed**: The plugin's data is now available under `/api/webla-plytix-channel`, `/api/webla-plytix-sync-run`, `/api/webla-plytix-sync-issue`, `/api/webla-plytix-product-link` and `/api/webla-plytix-media-link`. The old paths without `webla-` answer with 404. This only matters if an integration of your own reads or writes this data through the Admin API. The route that starts a sync and the webhook URL stay the same.
- **Privileges renamed**: The privileges for this data are now called `webla_plytix_channel:read` and so on, instead of `plytix_channel:read`. The update converts existing roles, so users and integrations keep their rights. Change scripts that create roles with the old names.
- **Database tables renamed**: The plugin's tables are now called `webla_plytix_*` instead of `plytix_*`. The update renames them and keeps all data.

**Bug Fixes**

- **Uninstalling with data removal**: Files of unfinished runs stayed in the shop's private file storage. They are now removed with the plugin's other data.

**Improvements**

- **Extensible Administration pages**: The sections of the plugin's pages in the Administration now have their own Twig blocks, so other extensions can override single parts.

# 1.2.0

_Released 2026-12-02_

**New Features**

- **Detect units automatically**: Width, height, length and weight have the unit option **Detect automatically**. It reads the unit from each value, such as `100 cm`, `1,5 m` or `450 g`. A value without a unit counts as millimetres or kilograms.
- **Create custom fields**: On the mapping page, **Create new custom field** takes a label and a type. The next sync creates the field in the custom field set "Plytix" and fills it.
- **Several category labels**: **Categories** can take several labels on the mapping page, such as a main category attribute and a list of extra categories. A product gets the paths of all of them.
- **Several categories in one value**: A category value can hold several paths separated by `;`, such as `Plants > Grasses; Decor > Vases`.
- **Import missing prices as 0**: With this new import setting, a main product without a price is imported with the price 0 instead of being skipped. An active product with the price 0 can be bought for free in the shop.

**Bug Fixes**

- **Categories outside the category root**: A main product whose category paths all lie outside the **Category root in the feed** got no category and no message. It now gets the warning `CATEGORY_OUTSIDE_ROOT`.
- **Selection bar on the mapping page**: The bar with **Ignore selected** no longer covers the first row, shifts to the left or is cut off.
- **Long custom field names**: Long names in a selection are shortened with "…" instead of wrapping and being cut off.
- **Unsaved changes dialog**: The dialog is wider, so its three buttons fit.
- **Over-long names**: A manufacturer, category or property value longer than 255 characters made up to 100 products fail together on every run, with the error `RUN_BATCH_FAILED`. The value is now left out with the warning `MAPPING_FIELD_INVALID`, and the product is imported.
- **Changes in Shopware with an unchanged feed**: A run was skipped as long as the feed was unchanged, even after a change in Shopware that the import depends on, such as an activated custom field, a new language or a changed tax rate. Such a change now leads to a full run. The first run after the update is therefore not skipped either; it rewrites no unchanged product.
- **Feeds in the wrong format**: A CSV file or an HTML page instead of NDJSON gave one message per line. For a large file the run took many minutes and blocked the channel. The run now fails within seconds and keeps the first 100 messages of each kind.
- **Products that come back**: A product that was deactivated because it was missing from the feed stayed inactive when it came back, if **Active (status)** is not mapped. It is now activated again.
- **SKU with other upper or lower case**: When the case of a SKU changed in Plytix, such as from `abc-1` to `ABC-1`, writing the product failed with `PRODUCT_WRITE_FAILED`. The product is now updated.
- **Deleting a channel during a run**: Queued messages of the deleted run stopped the message worker and were retried again and again. They are now discarded.
- **SKU is required**: A channel could be saved without a feed label for the SKU, after which every run failed with `CHANNEL_CONFIGURATION_INVALID`. Saving now asks for one.
- **Filter on the mapping page**: With a filter such as **Not assigned**, a row disappeared as soon as you chose an assignment for it. It now stays visible until you change the filter or the search.
- **Custom fields created by a sync**: After a sync created a new custom field, changing the label in its row on the mapping page created a second field at the next sync, unless you reloaded the page first. The page now reloads the custom fields after every sync.

**Improvements**

- **One place for the field mapping**: The **Field mapping** card on the channel page only holds SKU, parent SKU, variant SKUs, name and price. Description, short description, EAN / GTIN, manufacturer, categories, cover image, images, maximum order quantity and cross-selling are product fields on the mapping page. Existing mappings are kept. On the mapping page each field takes one label, so a new list where the first label with a value wins can no longer be created there; existing lists stay.
- **Translations on the mapping page**: Set a feed label to **Translation** and choose the language from the languages of your shop and the text field. This replaces the **Locale** input on the channel page.

# 1.1.0

_Released 2026-11-30_

**New Features**

- **Active status on the mapping page**: The product field **Active (status)** maps any feed label to the active state of your products. Tick the feed values that make a product active; all other values make it inactive. The setting **Status values for active products** on the channel page has moved here.

**Bug Fixes**

- **Status values ignore case**: A status value such as `Active` now also matches `active` in the feed, like the tax rate values. Before, a different upper or lower case made the product inactive.

**Improvements**

- **Wider mapping page**: The mapping page uses more of the screen, so the fields for product fields, tax rates and custom fields are no longer cramped.

# 1.0.0

_Released 2026-11-25_

**New Features**

- **Plytix channels**: Connect several NDJSON channels from Plytix, each with its own feed URL, sales channels, tax rate, currency and field mapping.
- **Products and variants**: Imports standalone products, main products and variants. Three-level Plytix hierarchies are mapped onto Shopware's two levels, and variants inherit values they share with their main product.
- **Field mapping**: Freely map Plytix output labels to Shopware fields, variant options, properties and translations. The fields offer the labels of the last sync to choose from.
- **Related data**: Creates and assigns categories, manufacturers, properties, images and cross-selling. Images are downloaded in the background, each URL only once.
- **Sync**: Start a sync with a click, on a schedule, through a Plytix webhook or with the console command `plytix:channel:sync`. Unchanged feeds and products are skipped.
- **Webhook during a run**: A webhook call that arrives while a run is active is remembered, and another run starts automatically once the current one ends.
- **Removals**: Optionally deactivates products that are no longer in the feed, guarded by an adjustable safety threshold.
- **Log**: Every run shows its status, progress and counters. Issues can be filtered by severity, code and SKU. Runs are deleted automatically after 180 days.
- **Mapping page**: Variant options and properties are mapped on a page of their own. It lists every label of your feed with sample values, record counts and a suggestion, with search, filter and bulk ignore. **Save and sync** starts a sync that applies the mapping to all products; if a sync is running, the new one follows right after it. **Save** alone applies it with the next sync.
- **Existing property groups**: Variant options and properties can go into an existing property group of your shop, whatever it is called.
- **Ignored labels**: Labels you do not need can be ignored, so they no longer show up as unassigned.
- **Product fields**: Feed labels can go into further Shopware product fields: dimensions and weight (with the unit of the feed), manufacturer product number, purchase settings and units, release date, free shipping, highlight, clearance sale, meta title and description, SEO keywords, search keywords and tags.
- **Custom fields**: Feed labels can go into existing custom fields of products.
- **Several sales channels**: A channel can list several sales channels, each with the root category its categories are created below. Removing one takes the products out of it.
- **Tax rate per product**: The tax rate can be mapped to a feed label on the mapping page, with a Shopware tax rate for each feed value.
- **Messages in your language**: Issues and run errors are shown in the language of the administration. The issue code stays in English.
- **Unsaved changes**: The channel and mapping page ask before you leave them, or start a sync, with unsaved changes.
- **Missing variant options**: The mapping page and every run warn when the feed has variants but no variant option is mapped.
- **Compatibility**: One version for Shopware 6.5.7 to 6.7.
