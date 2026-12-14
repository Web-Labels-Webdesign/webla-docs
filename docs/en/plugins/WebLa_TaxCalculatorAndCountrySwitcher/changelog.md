**Changelog — Tax calculator and shipping country switch**

All notable changes for end users.

---

# 5.6.4

_Released 2026-12-14_

**Bug Fixes**

- Shopware 6.7: after changing the delivery country in the header or the mobile menu, visitors now return to the page they were on. Previously the page could reload at the address /_esi/global/header and show only part of the page, or open a different page than the current one.

# 5.6.3

_Released 2026-12-11_

**Bug Fixes**

- With "Adjust shipping costs based on net costs" enabled, recalculated shipping costs are now rounded to the currency's rounding setting before the VAT is calculated. Previously, orders could store unrounded shipping costs (for example 8.77245 instead of 8.77), so invoices could show a net total and VAT that were off by one cent. Orders placed before the update are not changed.

# 5.6.2

_Released 2026-11-25_

**Bug Fixes**

- Shopware 6.6: pages opened with the country parameter (for example ?country=AT) no longer fail with an error. The same error affected storefront pages when "Set delivery country from storefront language" was enabled.
- Shopware 6.6 before 6.6.10: the country selector and the price/VAT hint are now displayed in the header.
- Shopware 6.6 before 6.6.10: the theme now compiles when styling settings of the plugin are left empty. Empty settings now use the default values.
- Shopware 6.6.0: fix a PHP error in the shipping cost calculation when a shipping method cannot be found.

# 5.6.1

_Released 2026-11-25_

**Improvements**

- GeoIP problems that make the country popup open for every visitor are now written to the Shopware log (search for "WebLa GeoIP"): a wrong database edition (for example City instead of Country), an empty, wrong or unreadable database path, and a private visitor IP caused by a proxy that is not configured as trusted. Previously these cases were not logged, or not logged in production mode.

# 5.6.0

_Released 2026-11-17_

**New Features**

- New setting "Show popup only after the cookie banner was answered": the country popup waits until the visitor has accepted or declined cookies. Works with the Shopware cookie banner and compatible banners such as Acris Cookie Consent.
- New setting "Show popup only on these domains": limits the country popup to selected domains of the sales channel.
- Storefront texts are now also available in French, Dutch, Spanish, Czech and Italian.

**Bug Fixes**

- GeoIP settings that are configured only for a sales channel are now applied. Previously, GeoIP was only active when it was also enabled in the global configuration ("All sales channels"), so every visitor saw the popup in the "Only on country mismatch" mode.

# 5.5.2

_Released 2026-11-11_

**Bug Fixes**

- With "Change currency" enabled, switching to a country without a matching currency in the sales channel now resets the currency to the domain's default currency instead of keeping the previously selected one.
- Fix countries such as Norway or the USA not being selectable when their currency exists in the shop but is not assigned to the sales channel. Only currencies assigned to the sales channel are used now.
- Slovakia, Croatia, Cyprus, Estonia, Latvia, Lithuania, Malta and Bulgaria are now mapped to the euro instead of their former national currencies.

# 5.5.1

_Released 2026-10-29_

**Improvements**

- On Shopware 6.7.3 and newer, the country selection cookie is registered in the cookie consent through the cookie API introduced in that version. Older versions keep using the previous mechanism.
- The country cookie is now always sent with the Secure flag, so browsers only transmit it over HTTPS.
- Replace Shopware APIs that are deprecated in Shopware 6.7 with their supported successors. No change in behavior.

# 5.5.0

_Released 2026-10-27_

**New Features**

- New setting "When to show the popup" in the country popup card. With "Only on country mismatch (GeoIP vs. domain)", visitors whose GeoIP country matches the country of the domain's language (for example Dutch visitors on the .nl domain) are no longer asked; their country is set automatically. Everyone else sees the popup with their GeoIP country preselected. Bots and crawlers never get the popup in this mode. Requires GeoIP pre-selection.

**Bug Fixes**

- Fix the GeoIP preselection of the country popup being shared between visitors when the HTTP cache is active. Every visitor now gets their own country preselected.
- Shopware 6.7: fix visitors from different countries sharing cached pages, and therefore prices, behind a reverse proxy such as Varnish. On Shopware 6.6, a reverse proxy must include the sw-switch-country cookie in its cache key.

# 5.4.1

_Released 2026-10-02_

**Bug Fixes**

- Fix storefront and administration failing to load after updating to Shopware 6.7.15.0. The plugin now works with all Shopware 6.7 versions, independent of internal changes in the Shopware core.

# 5.4.0

_Released 2026-09-25_

**New Features**

- Logged-in customers now see their delivery country without the dropdown arrow. Their delivery country comes from the shipping address in their account, so it cannot be changed in the header. Clicking the country shows a short notice with a link to the address page. Guests keep the regular selector. The texts can be edited under Settings > Snippets (keys: webla.countryLocked.text, webla.countryLocked.link).

# 5.3.3

_Released 2026-09-25_

**Bug Fixes**

- Fix the setting "Show price/VAT hint below the selector" having no effect. The hint below the delivery country selector was always shown, even with the setting turned off.

# 5.3.2

_Released 2026-09-23_

**Bug Fixes**

- Fix discounts being applied twice in the cart. The plugin stored a product's already discounted price as its base price, so discounts from other plugins (such as customer-specific discounts) were applied again whenever the cart was recalculated without reloading the product, for example after adding a product option on the checkout page. Only affected delivery countries not on the skip list, with gross prices.

# 5.3.1

_Released 2026-08-26_

**Bug Fixes**

- Fix a server error on the country switch when the page the customer came from could not be resolved as a redirect target. Such requests now lead back to the home page instead of an error page. This also closes an endpoint that could be made to return server errors repeatedly from outside the shop.
- Fix a server error when switching to a country that no longer exists in the shop, or whose currency is missing from the plugin's currency table. Only applies with "Switch currency" enabled.
- Fix the storefront HTTP cache being skipped for every visitor. The plugin included the visitor's session in the cache key, so no page was ever served from the cache. Shops running a reverse proxy or Varnish should see a clear improvement in hit rate.

**Improvements**

- The country switch no longer empties the cache for all products, categories and the navigation on every request. Delivery countries have had their own cache entries since 5.1.9, so this work had no effect and only cost time. The larger the catalogue, the more noticeable the difference.

# 5.3.0

_Released 2026-07-28_

**Breaking Changes**

- The option "Preselect delivery country from storefront language" is now called "Set delivery country from storefront language" and does what the new name says: it sets the actual delivery country instead of only preselecting it in the popup. Prices and taxes match the language domain from the first page view onwards. If you enabled this option in 5.2.0 expecting a preselection only, prices on your language domains will change accordingly. The option stays disabled by default, and an explicit country choice by the customer as well as a logged-in customer's shipping address still take precedence.

**Bug Fixes**

- Fix the country selector in the header showing a different country than the rest of the page when a delivery country was passed through the URL. Each country now also gets its own cached header instead of sharing one.
- Fix a server error on every storefront page when the country URL parameter was passed as a list instead of a single value.

# 5.2.0

_Released 2026-07-21_

**New Features**

- Add an option to preselect the delivery country in the first-visit popup based on the storefront language (for example the Dutch domain preselects the Netherlands). The country is derived from the language's locale region and must be shipping-available in the sales channel. Takes precedence over GeoIP. Disabled by default; enable it under the Country popup settings. Preselection only — customers still confirm their choice.

# 5.1.10

_Released 2026-07-21_

**Bug Fixes**

- Keep customers on the current page after selecting a delivery country in the welcome popup. Previously, confirming a country always redirected to the homepage, so deep links from newsletters or social media (for example a product page) lost their target. The popup now returns visitors to the page they arrived on, matching the header country switcher.

# 5.1.9

_Released 2026-06-30_

**Bug Fixes**

- Fix delivery-country prices leaking between visitors on Shopware 6.6. Product, listing and category pages are now cached separately per selected delivery country, so a price calculated for one country is no longer shown to other shoppers after a page refresh. Shopware 6.7 was not affected.

# 5.1.8

_Released 2026-06-09_

**New Features**

- Add settings to show or hide the price/VAT hint below the delivery country selector and to choose its alignment (left, center, right). The hint text itself remains editable under Settings > Snippets.

**Improvements**

- Display the country hint as subtle, right-aligned text near the delivery country selector instead of a full-width highlighted bar.

---

# 5.1.7

_Released 2026-06-04_

**Bug Fixes**

- Apply the net-based shipping cost adjustment per delivery country when the option is enabled for a specific sales channel. Previously the setting was only read from the global default, so a per-sales-channel configuration was ignored and shipping costs were shown as the plain configured gross regardless of the selected country.
- Keep the net-based shipping cost adjustment when the AcrisPartialDeliveryCS plugin is active. That plugin recalculated each delivery after our calculator ran and overwrote the country-adjusted shipping cost; the adjusted deliveries are now marked so it preserves them.

---

# 5.1.6

_Released 2026-06-03_

**Bug Fixes**

- Restore the country selection in the storefront header and the offcanvas (mobile) menu on Shopware 6.7. Shopware 6.7 loads the header and footer in separate, independently cached fragments and removed the old `page.header` template data, which left the country hint and the mobile country dropdown without their values. Both now read from the header pagelet directly, so the country switcher and the country hint message display correctly again on Shopware 6.7.

---

# 5.1.5

_Released 2026-05-28_

**Bug Fixes**

- Prevent storefront crash after plugin update when other plugins or Shopware itself contain dormant service classes referencing missing interfaces (e.g. APIs removed in Shopware 6.7, or optional dependencies not installed in the shop's vendor directory such as `nikic/php-parser` used by `symfony/translation`). The internal compatibility compiler pass now silently skips service definitions whose class cannot be loaded, instead of aborting container compilation with a fatal `ClassNotFoundError` that took the entire storefront down after the plugin update completed.

---

# 5.1.4

_Released 2026-05-27_

**Bug Fixes**

- Skip `PartialEntity` instances in the product price calculator. Bundle plugins load products via `Criteria::addFields`, yielding partial entities without typed getters. The decorator previously threw `UndefinedMethodError` on `getTaxId()`, cascading to HTTP 500 on every code path resolving bundle items and saturating PHP-FPM workers until the shop became unreachable. The decorated Shopware calculator now handles those products without recalculation.
- Coexist with third-party plugins that type-hint the final `CachedSalesChannelContextFactory` on Shopware 6.7. The DI compiler pass now detects the conflicting type-hint and skips the decoration instead of aborting container compilation.

---

# 5.1.3

_Released 2026-05-15_

**Bug Fixes**

- Fix infinite redirect loop ("too many redirects") after logging in during checkout when the customer's default shipping country differs from the country selected via the country dropdown or popup. The cookie is now synced inline instead of via a redirect to the same URI, removing the failure mode that surfaced under HTTP cache.
- Synchronise the delivery-country cookie automatically when a customer logs in, so the header country widget reflects the customer's default shipping country immediately and the popup no longer reopens on the checkout page after login.
- Set the `secure` flag on the delivery-country cookie based on the request scheme, so HTTPS storefronts emit secure cookies while local HTTP development still works.
- Replace the popup title heading with an accessible non-heading element so Shopware Store template-compliance checks pass while screen readers still announce a level-2 heading.

**New Features**

- Register the delivery-country cookie with Shopware's cookie configuration manager so storefronts running the consent banner can declare and govern the `sw-switch-country` cookie correctly.

---

# 5.1.0

_Released 2026-04-15_

**New Features**

- **Country selection popup on first visit (PAngV compliance)**: First-time visitors now see a blocking popup asking for their delivery country before any prices are rendered. This ensures the displayed gross price matches the price the customer pays at checkout — a legal requirement under the German *Preisangabenverordnung*.
- **Optional GeoIP pre-selection**: If you supply a MaxMind GeoLite2-Country database, the popup pre-selects the visitor's country automatically. Falls back silently to the sales channel default when GeoIP is disabled, the database is missing, or the detected country is not shippable.
- **Checkout address mismatch reconciliation**: If a customer's shipping address country differs from the country they selected in the popup, prices and the country cookie are automatically reconciled at `/checkout/confirm` with a visible info notice.
- **Static fallback hint**: When the popup is disabled, a small notice near the country widget reminds visitors that prices reflect the currently selected country.
- **Automatic composer install for dependencies**: The plugin's `executeComposerCommands()` is now enabled, so Shopware installs the new GeoIP library automatically during plugin install or update — no manual `composer require` needed.

**Improvements**

- **Decoupled popup from country widget toggle**: The popup can now be used independently of the header country switcher. You can enable one without the other.
- **Stale cookie guard**: If the persisted country cookie points to a country that is no longer shippable (because the sales channel configuration changed), the cookie is cleared automatically and the popup re-appears.
- **Shopware 6.6 and 6.7 parity**: The popup data is attached via `StorefrontRenderEvent`, which works consistently on both majors — 6.7 loads the header via an ESI sub-request where the previous pagelet path was not available.

**Configuration**

New settings in the plugin configuration under **Country popup**:

- **Show country selection popup on first visit** — toggle
- **Country cookie lifetime (days)** — default 30
- **Enable GeoIP pre-selection** — toggle
- **Absolute path to GeoLite2-Country.mmdb** — merchant-supplied path

---

# 5.0.0

_Released 2026-04-14_

**New Features**

- **One codebase for Shopware 6.6 and 6.7**: Starting with this version, the plugin supports both Shopware majors from a single installation. You no longer need to switch between plugin versions when upgrading Shopware.
- **Automated updates via GitHub Actions**: New versions are validated, built, and uploaded to the Shopware Store automatically — faster bug-fix cycles.
- **Conventional changelog**: Future versions generate their changelog automatically from commit messages.

**Improvements**

- **More robust country detection**: The target country lookup in the cart, shipping, and product price path now uses a more compatible Shopware call that works reliably on both majors.
- **More stable factory integration**: The internal integration with Shopware's sales channel context layer was migrated to the official adapter architecture — you benefit from more stable upgrades for future Shopware versions.

**Breaking Changes**

- **Shopware 6.5 is no longer supported**: If you are still on Shopware 6.5, please stay on plugin version 2.x. Version 5.0.0 requires at least Shopware 6.6.
- **Minimum PHP version**: 8.2 or higher — make sure your server meets the requirement.

---

# 4.1.4

_Released 2025-12-12_

**Improvements**

- Added flexbox styling for the country display in the topbar.
- Introduced topbar display mode as a configuration option (Extend theme's topbar, Replace topbar, Widget only).
- Updated Docker setup for local development.

---

# 4.1.3

_Released 2025-10-16_

**Improvements**

- Streamlined release workflow for consistency.
- Updated Docker image reference.

---

# 2.0.2

_Released 2023-11-15_

**Bug Fixes**

- Fixed issue in tax calculation.

---

# 2.0.1

_Released 2023-08-21_

**Bug Fixes**

- Fixed issue in tax calculation.

---

# 2.0.0

_Released 2023-06-07_

**New Features**

- Added support for Shopware 6.5.

---

# 1.0.17

_Released 2023-05-02_

**New Features**

- Added recalculation of shipping costs.

---

# 1.0.13

_Released 2023-03-20_

**New Features**

- Added mobile support.

---

# 1.0.12

_Released 2023-02-23_

**New Features**

- Added SVG flags for country selection.

---

# 1.0.11

_Released 2023-02-09_

**Improvements**

- Added switches to control flags and country representation.

---

# 1.0.9

_Released 2022-09-13_

**Improvements**

- Added support for ZeobvBundleProducts (bundled products).

---

# 1.0.7

_Released 2022-07-21_

**New Features**

- Initial official release.
