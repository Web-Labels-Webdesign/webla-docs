# Lighthouse Monitor

> Automatically tracks the Google Lighthouse scores (performance, SEO, accessibility, best practices) of every sales channel and shows scores and trends right on the admin dashboard.

## Overview

Lighthouse Monitor checks your sales channels with the Google PageSpeed Insights API at regular intervals. The results appear on the Administration dashboard: a score from 0 to 100 per category, with an arrow next to it that tells you whether the score went up or down since the previous check.

You don't have to open any external tools. If a theme update or a new plugin slows your shop down, you see it the next time you look at the dashboard.

## Key features

- **Four Lighthouse categories**: Performance, SEO, best practices and accessibility
- **Trend per score**: An arrow shows the change since the last check
- **Per sales channel**: Every active sales channel with a domain is checked separately and can be selected on the dashboard
- **Automatic checks**: Runs as a scheduled task at the interval you choose, from every 6 hours to every two weeks
- **Mobile or desktop**: You decide which version Google rates
- **Your own API key**: Optional Google API key with a test button in the configuration

## Requirements

- Shopware version: 6.6 or 6.7
- PHP version: as required by your Shopware version (8.2 or higher)
- Scheduled tasks and the message queue must be running
- At least one active sales channel with a domain (headless channels are not checked)
- Recommended: a free API key for the Google PageSpeed Insights API

## Compatibility

This plugin supports several Shopware versions from one codebase:

| Shopware version | Status       | Notes |
| ---------------- | ------------ | ----- |
| 6.6.x            | ✅ Supported | –     |
| 6.7.x            | ✅ Supported | –     |

## Quick start

1. Install the plugin from the Shopware Store or via ZIP upload
2. Activate the plugin under **Extensions → My extensions**
3. Open **Extensions → My extensions → Lighthouse Monitor → Configure**
4. Select the categories under **Tests to perform**. If nothing is selected, no check runs.
5. Enter your API key under **Advanced Configuration** and check it with **Test API Key**

After the first check, the **Lighthouse results** section appears on the dashboard.

## Documentation contents

- [Configuration settings](configuration/settings.md) - All available settings explained
- [Usage guide](usage/usage.md) - How to use all plugin features
- [How-to guides](how_to.md) - Step-by-step workflows
- [Changelog](changelog.md) - Version history and updates

## Support

If you have questions or problems, visit our documentation at [docs.web-labels.de](https://docs.web-labels.de).
