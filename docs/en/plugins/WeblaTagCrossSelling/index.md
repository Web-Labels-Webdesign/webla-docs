# Tag Cross-Selling

> Maintain cross-selling once per tag and show it on every product page with that tag.

## Overview

In Shopware, you create cross-selling on each product individually. This plugin lets you attach it to a tag instead. Every product with that tag shows the recommendations on its detail page, including products that receive the tag later.

The products come either from a dynamic product group or from a list you put together yourself. Existing cross-sellings on products stay unchanged and are still displayed.

## Key Features

- **Maintained on the tag**: Every tag gets its own **Cross-Selling** tab in the Administration.
- **Dynamic product group**: Load products automatically, with sorting and a product limit.
- **Manual selection**: Choose and order products and individual variants yourself.
- **Random order**: Reshuffle products on every page view if you like.
- **Three positions**: As a separate tab, above or below the Shopware cross-selling.
- **Several tags per product**: You decide the order of the cross-sellings.

## Requirements

- Shopware Version: 6.6.0 or later (6.6.x and 6.7.x)
- The layout of your product page must contain the **Cross-selling** element. The Shopware default layout already includes it.

## Compatibility

This plugin supports multiple Shopware versions from a single codebase:

| Shopware Version | Status      |
| ---------------- | ----------- |
| 6.6.x            | ✅ Supported |
| 6.7.x            | ✅ Supported |

## Quick Start

1. Install and activate the plugin in **Extensions → My extensions**.
2. Open **Settings → Tags** and edit a saved tag.
3. In the **Cross-Selling** tab, enter a title and choose the products.
4. Save the tag and assign it to your products.

For a detailed version, see [Set up cross-selling for a product series](how_to.md#how-to-set-up-cross-selling-for-a-product-series).
