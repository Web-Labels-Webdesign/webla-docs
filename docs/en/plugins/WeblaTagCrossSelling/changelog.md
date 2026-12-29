**Changelog — Tag Cross-Selling**

All notable changes to Tag Cross-Selling for end users.

---

# 2.2.0

_Released on 2026-12-29_

**New Features**

- **Joint sorting**: Shopware and tag cross-selling tabs can optionally be sorted together by position.
- **Shopware 6.6 and 6.7**: One plugin version now supports both Shopware versions.

**Bug Fixes**

- **Several Shopware cross-sellings**: Products are no longer output several times in the HTML of the product page.
- **Default position**: New tag cross-sellings are saved with the displayed position `1` instead of `0`.
- **Empty cross-sellings**: Saving a tag no longer creates an empty cross-selling. Cross-sellings without products are hidden in the shop.

---

# 2.1.0

_Released in August 2026_

**Improvements**

- **Random order**: Products are now reshuffled on every page view, even with the HTTP cache enabled.
- **Wider selection**: With random order and a product limit, the displayed products now change too, not only their order.
- **Sales channels**: The random order can be set per sales channel.

**Bug Fixes**

- **Missing product group**: Product pages also work when no product group is selected on the tag.

---

# 2.0.0

_Released on 2026-04-14_

**New Features**

- **Shopware 6.7**: The plugin now supports Shopware 6.7.

---

# 1.1.0

_Released on 2026-01-29_

**New Features**

- **Random order**: Products in tag cross-sellings can be shown in random order.

---

# 1.0.0

_Released in August 2025_

**New Features**

- **Cross-selling on the tag**: Maintain cross-selling per tag using product groups or manually selected products.
- **Position**: Display as a separate tab, above or below the Shopware cross-selling.
