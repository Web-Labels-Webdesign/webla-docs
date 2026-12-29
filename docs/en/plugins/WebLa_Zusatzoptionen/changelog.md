**Changelog — Additional Options Plugin**

All notable changes to the Additional Options Plugin for end users.

---

# 5.13.0

_Released 2026-12-29_

**New Features**

- New setting "Calculate price ranges by cart value from the discounted goods value only" in the new section "Price Settings". When enabled, only the value of the products after discounts counts for the price ranges of options, without shipping costs and without additional options. Enable it if your shipping costs depend on the cart value: otherwise the option price and the shipping costs can influence each other and change every time the cart is updated. The setting is disabled by default, so prices do not change with this update.

---

# 5.12.1

_Released 2026-12-28_

**Bug Fixes**

- Saving option sets, options and option prices no longer causes a server error on Shopware 6.6.0 to 6.6.5.
- The plugin can now be installed on Shopware 6.6.0.0.

---

# 5.12.0

_Released 2026-12-28_

**Bug Fixes**

- With the setting "Split all line items into items with quantity 1", adding an option in the cart no longer reduces the quantity of the product to 1. Before, the remaining items were lost from the cart. This also affected required options that are added automatically.
- Only options that are assigned to a product can be added to it. Before, a manipulated request could attach any other product as an option.
- Invalid or outdated option requests no longer cause a server error. If an option change in the cart fails, for example because the item was removed in another tab, the cart reloads instead of staying blocked by the loading indicator.

**Improvements**

- With the setting "Split all line items into items with quantity 1", adding larger quantities to the cart is much faster.
- Option sets in the storefront now use the native HTML accordion (details and summary). Their names are no longer marked up as headings.
- Themes that override the option templates or style the open state of the option accordion should be checked after the update.

---

# 5.11.2

_Released 2026-12-28_

**Bug Fixes**

- Requesting the option availability of a product that is inactive or not visible in the sales channel no longer causes a server error. Before, every such request was logged as a critical error.

---

# 5.11.1

_Released 2026-11-11_

**Bug Fixes**

- Klarna now receives additional options as order lines of their own, with article number, price and tax rate. Before, Klarna only received the main product without its options, so the order lines did not add up to the order total and Klarna rejected them as invalid.

---

# 5.11.0

_Released 2026-11-04_

**New Features**

- A new console command restores the missing tax data of existing orders. It only reports by default and writes with `--apply`. The command is described in the settings documentation.

**Bug Fixes**

- Orders with additional options on Shopware 6.7 now keep the tax rate of the main product. It was missing in the administration and on invoices, and e-invoices (ZUGFeRD/XRechnung) showed the main product at 0 % with wrong totals.
- The main product's price in the order now follows later changes in the cart. Before, a changed quantity or shipping country could leave an outdated price on the order item.

---

# 5.10.0

_Released 2026-10-30_

**New Features**

- The storefront, the administration and the plugin configuration are now available in Dutch, French, Italian, Spanish, Polish, Czech, Danish and Swedish.

**Bug Fixes**

- Sub-options now always use their own price. Before, a sub-option of an option with cart-value price tiers was charged the parent option's tier price. If your sub-option prices were only correct because of that inheritance, check them after the update.
- Options that are incompatible with an already selected option can no longer be selected on the cart page, and the product page no longer re-enables them when it refreshes option availability. Unchecking a conflicting option in the cart now also updates the cart.
- The manufacturer name shown next to an option is now displayed in the storefront language.
- A seeder without excluded products no longer lists every product as excluded in the administration.
- The seeder list and the option modal in the administration now show translated button labels and selection counts.

---

# 5.9.4

_Released 2026-10-29_

**Bug Fixes**

- Changes to option sets, options and option prices now show on the product page right away. Before, a cached product page could keep showing a deactivated option until the cache expired or the product itself was saved.
- Deactivating a seeder while its scheduled synchronization is still running no longer creates new, active option sets for products the synchronization had not reached yet.

---

# 5.9.3

_Released 2026-10-14_

**Bug Fixes**

- The plugin now installs and updates on MySQL 8.4. Its database links to products now include the product version, as MySQL 8.4 requires by default. Existing data is migrated automatically during the plugin update, and deleting a product still removes its option data as before.
- Running the option seeder task manually (for example with `scheduled-task:run-single webla_zusatzoptionen.seeder_task`) now synchronizes the seeders. Before, only the scheduled runs did.
- Checking option availability no longer fails for options whose display state could not be determined.

---

# 5.9.2

_Released 2026-10-06_

**Bug Fixes**

- Background tasks that add products to a cart without a storefront request (e.g. scheduled abandoned-cart reminders from other plugins) no longer fail with "Call to a member function get() on null".

---

# 5.9.1

_Released 2026-10-05_

**Bug Fixes**

- Options priced by cart value (e.g. "free from 2,500 EUR") no longer count their own price towards the cart value. Previously such an option could push the cart across its own threshold, so its price switched between the two ranges on every cart update and options added on the product page could appear without their price.
- Options selected on the product page are no longer lost when the same product is already in the cart without options. The configured product is now added as its own cart item.

---

# 5.9.0

_Released 2026-09-22_

**New Features**

- Options with quantity selection can be marked as **Flat rate**: the price is charged once per unit of the main product, no matter which quantity the customer selects. The storefront shows a "Flat rate" hint below the option price. The setting is available in the option dialog and per option in the seeder.
- Options now have a **Minimum quantity** (default 1) and **Maximum quantity** (default 100). The storefront quantity field respects the limits, and quantities outside the limits are corrected when the option is added to the cart or changed there. Both values can also be set per option in the seeder.

---

# 5.8.0

_Released 2026-08-25_

**New Features**

- New setting "Hide option sets of deactivated seeders": when enabled, the storefront no longer shows option sets whose seeder is deactivated. The option sets stay in place, so reactivating the seeder restores them unchanged. Off by default.
- New setting "Delete option sets when a seeder is deleted": when disabled, the option sets generated by a seeder remain on the products after the seeder is removed. On by default, matching the previous behaviour.

**Bug Fixes**

- The seeder now carries the "Preselected" flag into the options it creates.
- Option set state written by the seeder is now saved through the data layer, so caches and indexes are refreshed correctly.

---

# 5.7.4

_Released 2026-08-21_

**Bug Fixes**

- Fixed a percentage promotion consuming the whole item total when a product with an option was added with a quantity above one. Each unit of the line was counted as many times as the quantity, so the discount overshot and was then capped at the cart total, showing as 100 percent off. On a 40 percent promotion for three pieces of a 663.00 product with a 99.00 option the discount showed 2,286.00 instead of 795.60. A quantity of one was never affected.
- Fixed the setting "Apply discounts to options even if they don't apply" working the wrong way round. Switched on, options were left out of the discount, and switched off they were included. The setting now does what it says.

---

# 5.7.3

_Released 2026-08-19_

**Bug Fixes**

- Fixed the VAT of a percentage discount when the discounted product carries an option. Options are deliberately excluded from the discount amount, but the discount still took its share of the option's VAT, so the order was short on VAT and over on net. On a 40 percent promotion for a 7,604.00 product with a 20.00 option the discount showed 486.91 VAT instead of 485.63. Sales channels using vertical tax calculation are affected as well: their order total looked correct while the positions behind it, and therefore the invoice, did not.

---

# 5.7.2

_Released 2026-08-19_

**Bug Fixes**

- Fixed the VAT of an order not matching the sum of its own positions in sales channels that use horizontal tax calculation. An option price was added to the product line and taxed as one combined amount, while the order stores every option as its own position, so the two rounded differently and the order total ended up a cent off.
- Fixed an error page instead of a cart when the product behind an option cannot be resolved, for example after its shipping method was removed from the option set or the product was deactivated, sold out or hidden. The option is skipped now.
- Fixed payment providers rejecting orders while "Recalculate line items" is set to "Skip". Option prices were counted twice in the flat order line item list, so Mollie, Klarna and Adyen saw a higher amount than the order total.

---

# 5.7.1

_Released 2026-07-13_

**Bug Fixes**

- Fixed the plugin package shipping an outdated administration bundle on Shopware 6.7. The "selection required" setting and the product form performance fix from 5.7.0 were missing in the administration until the assets were rebuilt manually. No manual rebuild is needed anymore.

---

# 5.7.0

_Released 2026-07-10_

**New Features**

- **Required Option Selection**: An option set can now be marked as "selection required", forcing customers to choose at least one option in that set before the product can be added to the cart. Products with a required option set show a "Select options" link in listings that leads to the product page, the chosen option cannot be removed in the cart (switching to a different option in the same set stays possible), and checkout is blocked until a valid selection is made. Available for both manually assigned option sets and the seeder, and disabled by default so existing option sets are unaffected.

**Bug Fixes**

- Prevented duplicate option display in the cart on Shopware 6.7.10.0 and newer, where the platform now renders line-item children automatically.

---

# 5.6.0

_Released 2026-07-01_

**New Features**

- **Automatic Cleanup of Outdated Options**: When a product no longer matches a seeder's dynamic product group, its automatically assigned option sets are now removed during synchronization, keeping product options in sync with your stream rules.
- **Optional Removal for Excluded Products**: A new setting controls whether option sets are removed from products that leave a seeder's product group. Disabled by default, so existing assignments stay unchanged unless you enable it.

**Bug Fixes**

- Seeder synchronization now correctly completes for empty product groups instead of stalling.
- Option-set removal now only affects sets created by the seeder, preventing accidental removal of manually assigned options.

---

# 5.5.0

_Released 2026-06-10_

**New Features**

- **Inline Quantity Selector**: A new display setting shows the quantity selector on the same line as the option — between the checkbox and the option name — instead of on a separate line below it. Disabled by default, so existing layouts stay unchanged.

**Improvements**

- **Cleaner Option Rows Without Images**: Option rows without a product image no longer reserve empty space where the image would be, tightening up the layout.

---

# 5.4.6

_Released 2026-06-02_

**Bug Fixes**

- **Duplicate Cleanup Now Runs Reliably**: The automatic cleanup of duplicate option prices introduced in 5.4.5 ran as a one-off background job triggered by the plugin update. On shops without a running task worker it was never processed and never retried, so the duplicates were never removed. The cleanup now runs as a recurring daily scheduled task that resumes on its own until the shop is fully cleaned, so affected shops are healed without manual intervention.

---

# 5.4.5

_Released 2026-06-01_

**Bug Fixes**

- **Seeder Created Duplicate Option Prices**: Fixed the dynamic option seeder re-inserting the same option prices on every sync run, which could grow a single option to millions of price rows over time and slow down product pages and the cart. Prices are now written idempotently, and the seeder no longer re-syncs unchanged products on every scheduled run.
- **Country-Specific Alternative Products**: Fixed alternative products configured per delivery country never being applied. Changing the delivery country now correctly swaps to the configured alternative product again.
- **Automatic Cleanup of Existing Duplicates**: Existing duplicate option prices left by older versions are now removed automatically in the background after updating, without blocking the update or the storefront.

**Improvements**

- **Faster Product Detail Pages and Cart**: Option availability is now cached per customer context and product data is loaded in fewer queries, noticeably reducing product detail page load time, add-to-cart latency, and database load on shops with many options.

---

# 5.4.4

_Released 2026-05-27_

**Bug Fixes**

- **Promotion Targets Wrong Cart Line Item**: Fixed an issue where the "10% off the most expensive item" cart promotion picked the wrong cart line item when one of the line items carried an additional option (e.g. an insurance). The promotion now ranks line items by the customer-visible total (base product + selected option) just like the cart display, so the truly most expensive item is selected — while the option price itself remains excluded from the discount basis as before.
- **Stackable Flag No Longer Mutated During Discount Calculation**: Fixed a side effect in the promotion calculator that turned other cart line items non-stackable while processing a discount. This could cause a second promotion in the same cart to skip valid line items.

---

# 5.4.3

_Released 2026-05-27_

**Bug Fixes**

- **Cart Price Accumulation When Toggling Options**: Fixed an issue where re-toggling an option in the cart caused the parent product's price to grow with each cycle (e.g. 849,00 -> 948,90 -> 1048,80). Removing the last option from a cart line item now correctly resets the parent product's price to its base value, so re-adding the option no longer stacks the option price on top of an already inflated total.

**Improvements**

- **Accessible Accordion Headings**: Replaced literal `<h2>` markup around option-set titles in the storefront with a heading-role container, removing an unintended document-outline heading while preserving Bootstrap accordion styling and screen-reader semantics.
- **AJAX Endpoint Indexing**: Added `X-Robots-Tag: noindex, nofollow` to all responses from the option handler and option-availability endpoints so they cannot accidentally appear in search-engine indexes.
- **Plugin Display Name**: Cleaned up the plugin's display name to "Produkt Zusatzoptionen" / "Product Additional Options" (removed the redundant "Plugin" suffix) to align with the Shopware Store naming guidelines.

---

# 5.4.2

_Released 2026-05-19_

**Bug Fixes**

- **Storefront Crash After Update to 5.4.1**: Fixed a critical error that broke storefront rendering ("Unfortunately something went wrong") on Shopware 6.6. The plugin passed a dynamic, configurable icon name to Shopware's icon tag, which Shopware 6.6 only accepts as a fixed literal value. The configurable description-tooltip icon is now rendered in a way that works on both Shopware 6.6 and 6.7.

---

# 5.4.1

_Released 2026-05-06_

**Bug Fixes**

- **Product Save Freeze in Administration**: Fixed long delays and frozen save actions on the product detail page when products had many seeded options. The plugin no longer eagerly loads the full option tree (translations, variant property options, referenced product details) into the product entity on every page load — option data is now fetched only when the "Additional Options" tab is opened. Reduces in-memory product payload by roughly 95 % on option-heavy products.

---

# 5.4.0

_Released 2026-03-31_

**New Features**

- **Preselected Options**: New "Preselected" setting for options — allows merchants to display options as checked by default without making them required. Customers can uncheck the option at any time. Configurable in both the option details modal and the option seeder.

---

# 5.3.3

_Released 2026-03-25_

**Bug Fixes**

- **Seeder Re-Seeds Deleted Option Sets**: Fixed seeded option sets never being re-created after manual deletion from a product. The delete action no longer auto-excludes the product from the seeder — a simple delete allows re-seeding on the next sync cycle.
- **Seeder Timing Bug**: Fixed scheduled seeder task skipping seeders every other cycle due to sync progress updates bumping the `updated_at` timestamp.

**Improvements**

- **Delete Modal for Seeded Options**: When deleting a seeded option set, the confirmation dialog now explains the seeder behavior and offers two choices: "Delete" (will be re-seeded) or "Remove permanently" (excludes product from seeder).
- **Excluded Products Management**: The seeder detail page now shows excluded products as dismissable tags, allowing merchants to re-enable products for seeding directly from the seeder configuration.

---

# 5.3.2

_Released 2026-03-24_

**New Features**

- **Configurable Description Tooltip Icon**: The tooltip icon for option description texts is now configurable in the plugin settings under "Display Settings". Merchants can choose between a question mark (?) and an info icon (i). Both options use proper Shopware SVG icons instead of plain text.

**Improvements**

- **SCSS Cleanup**: Deduplicated storefront styles by properly importing the `_option-management.scss` partial and removing redundant CSS rules.

---

# 5.3.1

_Released 2026-03-20_

**Bug Fixes**

- **Discount Applied to Option Prices**: Fixed promotions applying discounts to the full product price including options, even when the promotion's product rules excluded them. The parent line item is now always reset to its base unit price before discount calculation, so option prices are only discounted when explicitly targeted.
- **Explainer Text Custom Field Resolution**: Fixed description texts from custom fields not appearing in the storefront when the field was entered without the `customFields.` prefix — the plugin now automatically falls back to looking up the custom field if the direct path doesn't resolve.
- **Uninstall Stability**: Fixed `parent::uninstall()` not being called on full uninstall, and guarded `ALTER TABLE DROP COLUMN` against missing column errors on fresh install/uninstall.

---

# 5.3.0

_Released 2026-03-16_

**New Features**

- **Description / Explainer Texts for Options**: Options and option sets now support description texts that are shown as a tooltip icon (?) next to the option name in the storefront. Options can have a custom description, and option sets can specify a product field path (e.g. `description`) to automatically resolve descriptions from the linked product.

**Bug Fixes**

- **Cart Discounts with Options**: Fixed discounts not applying correctly to products with additional options — CartProcessor priority was adjusted so option prices are combined before discount calculation, and non-stackable option line items are temporarily made stackable during packager evaluation to prevent exclusion by Shopware's `CartScopeDiscountPackager`.

---

# 5.2.7

_Released 2026-03-13_

**Bug Fixes**

- **Promotions Disappear After Removing Options**: Fixed discounts/promotions not being restored when all options are removed from a cart line item — Shopware's `CartScopeDiscountPackager` excludes non-stackable items, and the plugin left the item as non-stackable with stale option payload after removal.
- **Crash When Adding Options (getUnitPrice on null)**: Fixed `Call to a member function getUnitPrice() on null` when adding options to a cart item whose price hasn't been set yet — added null checks after replacing the removed `productDetailRoute` price lookup.
- **ChildCartProcessor Early Exit**: Fixed `return` instead of `continue` that caused remaining cart products to be skipped when one product had `optionSetId` payload but no children.

---

# 5.2.6

_Released 2026-03-12_

**Bug Fixes**

- **Product Edit/Create Error in Administration**: Fixed `TypeError: t.product.isNew is not a function` crashing the product detail page on Shopware 6.6 — caused by our `sw-product-detail-base` override unnecessarily redefining `product` and `isLoading` computed properties, which returned a non-Entity object during Vue's reactive update cycle after the Vuex `setProduct` mutation fired.

---

# 5.2.5

_Released 2026-03-12_

**Bug Fixes**

- **Discount Calculation with Options**: Fixed percentage discounts being calculated incorrectly when products have additional options — a broken filter caused option prices to be double-counted in the discount base. Also fixed the `applyDiscounts` config setting being ignored, so discounts can now correctly apply to base product only or base product + options.

---

# 5.2.4

_Released 2026-03-11_

**Bug Fixes**

- **Option Appears Disabled and Non-Deselectable**: Fixed options with `requiredFromPrice` appearing as checked but disabled on the product detail page — the availability AJAX endpoint returned `active=false` (no cart context), which the JS incorrectly interpreted as "disable checkbox". Now only rule-based deactivation disables options.
- **requiredFromPrice=0 Always Activating**: Fixed `requiredFromPrice = 0.00` trivially matching all cart totals (0 <= any price), causing the option to always be auto-checked. Zero is now treated as "not configured".
- **Admin Option Price Modal**: Fixed null reference error when opening the option price modal without a default currency available.

---

# 5.2.3

_Released 2026-03-10_

**Bug Fixes**

- **Storefront JS on Cloud**: Fixed plugin options not loading on Shopware Cloud — removed the IIFE bundle and manual script injection in favour of the standard pre-built `dist/` approach that is correctly picked up by `theme:compile`.

---

# 5.2.2

_Released 2026-03-05_

**Bug Fixes**

- **Deselected Options Reappearing**: Fixed options that were deselected on the product detail page being automatically re-added on cart page refresh — caused by a variable shadowing bug that prevented deselection tracking.
- **Cart Total Not Updating**: Fixed cart total price not reflecting option changes when toggling services on the checkout page — a downstream effect of the deselection tracking bug.
- **Option Availability Check**: Fixed `isRequired` check in the option availability controller calling the wrong object (extension instead of option entity).
- **Option Widget Container**: Added fallback chain for finding the additional-items-container on product pages with non-standard layouts.

---

# 5.2.1

_Released 2026-03-05_

**Bug Fixes**

- **Admin Menu Items**: Fixed plugin menu items ("Option Seeder" and "Additional Options Configuration") not appearing in the administration — caused by a missing variable declaration in the production JS bundle.

---

# 5.2.0

_Released 2026-03-05_

**New Features**

- **"Below Widget" Position Option**: New third position option for the product detail page — places the option selection below the entire buy widget (after wishlist, product number, and other extensions), avoiding conflicts with extensions that inject into the buy form area.

---

# 5.1.2

_Released 2026-03-05_

**Bug Fixes**

- **Seeder Sync**: Changes to seeder settings (e.g. "Open by default") now correctly propagate to all existing product option sets on the next sync cycle — previously, edits to a seeder were never applied to already-seeded products.

---

# 5.1.1

_Released 2026-03-02_

**Bug Fixes**

- **Migration Compatibility**: Seeder migrations are now fully MySQL-compatible — the `ADD COLUMN` statements are idempotent and no longer fail on clean installs or re-runs.

---

# 5.1.0

_Released 2026-02-19_

**New Features**

- **Exclude Products from Seeder**: Specific products can now be excluded from a seeder's automatic option set assignment — useful for exceptions and special products that should not receive the assigned options.
- **Bulk Seeder Management Actions**: New "Sync Now" and "Reset Seeder" bulk actions in the seeder list allow managing multiple seeders at once without opening each one individually.

**Improvements**

- **Reset Confirmation Dialog**: Resetting a seeder now shows a confirmation dialog to prevent accidental data loss.
- **Improved Error Handling**: Better error feedback and validation in the seeder admin interface.

**Bug Fixes**

- **Options Position "Below"**: Options configured to display "below the Add to Cart button" now correctly appear directly below the cart button — before the wishlist and article number — matching the setting description.
- **Default Position Rendering**: Options now render correctly when the position setting has never been configured (defaults to "below").

---

# 5.0.0

_Released 2026-02-10_

**New Features**

- **Multiple Selection for Option Seeder**: You can now select multiple product streams in one seeder to assign option sets more efficiently to multiple product groups.
- **Synchronization Status for Seeder**: New status indicator shows whether seeder synchronization is running, completed, or failed.
- **Auto-Open Container**: New "Container Open" option for option sets — ideal for required fields so customers see them immediately.

**Improvements**

- **Optimized Seeder Performance**: Synchronization of large product catalogs (>1,000 products) now runs significantly faster through improved message queue processing.
- **Enhanced Cart Integration**: Options can now be edited more smoothly in the cart — without page reload.
- **Extended Price Tiering**: More precise calculation of quantity tier prices with floating-point tolerance.

**Bug Fixes**

- **Circular Dependency Fixed**: Plugin no longer loads cart multiple times when options are queried during cart processing — prevents infinite loops.
- **Deterministic IDs for Product Stream Options**: Product stream options now use stable IDs so selection is preserved when reloading the page.
- **Null Price Handling**: Options with invalid prices are no longer added to the cart — prevents errors in checkout.
- **Promotion Compatibility**: Discounts and promotions are now correctly applied to options — both at cart and set level.

**Breaking Changes**

- **Shopware Compatibility**: Now supports Shopware 6.6.0 - 6.7.0. Older versions (< 6.6.0) are no longer supported.
- **PHP Version**: Minimum PHP 8.1 required.

---

# 3.1.15

_Released 2026-02-10_

**Bug Fixes**

- **8 Critical Fixes**: Data integrity, performance improvements, and circular dependency resolution.
- **Checkout Options**: Improved processing of options in checkout process.

---

# 3.1.14

_Released 2026-01-29_

**New Features**

- **Option Handling in Checkout**: Extended support for option selection during checkout process.
- **LineItemSubscriber Improvements**: Optimized processing of options when adding to cart.

---

# 3.1.5

_Released 2025-11_

**New Features**

- **Quantity Selection for Options**: Customers can now choose the quantity for each option individually (+/- buttons).
- **Quantity Selection at Set Level**: Enable quantity selection for all options in a set at once.
- **Text Field Input**: New possibility for free text input with options (e.g., engravings, personalizations).
- **Rule Builder Integration**: Options can now be dynamically enabled or disabled via Shopware rules.

**Improvements**

- **Extended Price Tiering**: New OptionPrice table enables detailed quantity tier prices.
- **Country-Specific Configuration**: Improved UI for country and postal code-based option availability.
- **Option Seeder Optimizations**: Faster and more reliable automatic assignment of option sets.

**Bug Fixes**

- **Requirement Fields**: Correct processing of dependent options over 3 levels.
- **Shipping-Method Filter**: Shipping restrictions are now correctly applied at option level.

---

# 3.0.0

_Released 2025-06_

**New Features**

- **Option Seeder**: Automatic assignment of option sets via product streams.
- **Scheduled Task**: Automatic hourly synchronization of seeders.
- **Message Queue Integration**: Asynchronous processing of large product assignments.
- **Sorting**: Options and sets can now be manually sorted.

**Improvements**

- **Performance**: Optimized database queries for large product catalogs.
- **UI/UX**: Redesigned admin interface for easier option management.
- **API Support**: Complete API endpoints for seeder management.

---

# 2.5.0

_Released 2024-12_

**New Features**

- **Incompatible Products**: Define options that are mutually exclusive.
- **Required Fields**: Mark options as required.
- **Dependencies**: Create multi-level option dependencies (up to 3 levels).

**Improvements**

- **Checkout Validation**: Improved validation of required options in checkout.
- **Cart Display**: Clearer display of options in cart.

---

# 2.0.0

_Released 2024-06_

**New Features**

- **Country-Specific Prices**: Different prices for options depending on delivery country.
- **Shipping Restrictions**: Options can be restricted to specific shipping methods.
- **Dynamic Tax Rates**: Full support for OSS (One Stop Shop).
- **Promotion Integration**: Options are correctly included in Shopware promotions.

**Improvements**

- **Price Calculation**: More precise calculation of option prices including taxes.
- **Cart Integration**: Options can now be edited in the cart.

---

# 1.5.0

_Released 2024-02_

**New Features**

- **Multiple Selection**: Option sets now support multiple selection (checkboxes).
- **Single Selection**: Radio buttons for exclusive option selection.
- **Images and Manufacturers**: Optional product images and manufacturer names can be displayed with options.

**Improvements**

- **Storefront Design**: Accordion-based display for clearer option selection.
- **Mobile Optimization**: Improved display on smartphones and tablets.

---

# 1.0.0

_Released 2023-12_

**New Features**

- **First Version**: Basic functionality for product-based additional options.
- **Option Sets**: Container for related options.
- **Product Selection**: Use existing products as options.
- **Pricing**: Automatic price adoption from products.
- **Admin UI**: Integration in Shopware admin via product view.
