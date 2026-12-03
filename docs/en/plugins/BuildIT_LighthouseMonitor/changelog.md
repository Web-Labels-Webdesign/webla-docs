**Changelog — Lighthouse Monitor**

All notable changes to Lighthouse Monitor for end users.

---

# 4.1.0

_Released on 2026-12-03_

**New Features**

- **Shopware 6.6 and 6.7**: One release now supports both Shopware 6.6 and 6.7

**Improvements**

- **Configuration**: Clearer labels ("Device strategy", "Aktiv für diesen Verkaufskanal") and a fixed typo in the German interval options
- **Administration**: The API key test messages are now in English in the English Administration

**Bug Fixes**

- **Disabled sales channels**: Sales channels with "Active for this sales channel" switched off no longer store an all-zero result on every task run
- **Logs**: The API key no longer appears in plain text in the Shopware log when a request to Google fails
- **Test API Key**: The test now requires permission to edit settings

**Breaking Changes**

- **PWA removed**: Google removed the PWA category from Lighthouse, and the PageSpeed Insights API no longer returns a score for it. The PWA option and the PWA tile are gone. A PWA selection saved in your configuration is ignored; no action is needed.

---

# 4.0.0

_Released on 2025-07-20_

**New features**

- **Shopware 6.7**: Support for Shopware 6.7

---

# 3.0.0

_Released on 2024-12-28_

**New features**

- **Shopware 6.6**: Support for Shopware 6.6

---

# 2.0.3

_Released on 2024-12-28_

**Improvements**

- **Test API Key**: The test request now checks against web-labels.de

---

# 2.0.2

_Released on 2024-12-28_

**Improvements**

- **Release**: First release under Web Labels

---

# 2.0.1

_Released on 2023-09-04_

**Bug fixes**

- **Dashboard**: Fixed how scores are shown on the dashboard

---

# 2.0.0

_Released on 2023-06-13_

**New features**

- **Shopware 6.5**: Support for Shopware 6.5

---

# 1.0.5

_Released on 2022-10-13_

**Improvements**

- **Dashboard**: Reworked dashboard view

---

# 1.0.4

_Released on 2022-10-12_

**Improvements**

- **Sales channels**: Improved selection of the checked sales channels

---

# 1.0.3

_Released on 2022-10-10_

**Improvements**

- **Sales channels**: Improved selection of the checked sales channels

---

# 1.0.2

_Released on 2022-10-10_

**New features**

- **Test API Key**: Button to check the API key in the configuration

---

# 1.0.1

_Released on 2022-10-07_

**Improvements**

- **Sales channels**: Improved selection of the checked sales channels

---

# 1.0.0

_Released on 2022-10-06_

**New features**

- **First release**: Lighthouse scores per sales channel on the dashboard
