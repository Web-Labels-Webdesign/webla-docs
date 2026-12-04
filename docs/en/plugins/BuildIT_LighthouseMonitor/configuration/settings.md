# Configuration settings

This document describes all available settings for Lighthouse Monitor.

**Navigation**: Extensions → My extensions → Lighthouse Monitor → Configure

---

## Lighthouse Monitor Configuration

### Active for this sales channel

| Property     | Value   |
| ------------ | ------- |
| **Type**     | Toggle  |
| **Default**  | On      |
| **Required** | No      |

**Description**: Whether the sales channel is checked. For sales channels where this is off, the plugin sends no requests to Google and stores no results.

**Example**: Switch checks off for test or staging channels that Google can't reach.

---

### Test interval

| Property     | Value   |
| ------------ | ------- |
| **Type**     | Select  |
| **Default**  | Daily   |
| **Required** | No      |

**Description**: The minimum time between two checks of a sales channel.

**Options**:
- `Every 6 hours`
- `Every 12 hours`
- `Daily`
- `Every other day`
- `Every week`
- `Every other week`

**Example**: After a relaunch or bigger theme changes, a short interval shows you changes quickly. For everyday use, **Daily** is enough.

---

### Tests to perform

| Property     | Value         |
| ------------ | ------------- |
| **Type**     | Multi-select  |
| **Default**  | Nothing selected |
| **Required** | Yes           |

**Description**: The Lighthouse categories to check. Each category is a separate request to Google. As long as nothing is selected, no check runs.

**Options**:
- `Accessibility`: How well your page works with screen readers and without a mouse
- `Best Practices`: Security and modern web standards
- `Performance`: Loading time and responsiveness
- `SEO`: The basics for being found by search engines

**Example**: If you only want to watch loading times, select only **Performance**. That saves API quota.

---

### Device strategy

| Property     | Value    |
| ------------ | -------- |
| **Type**     | Select   |
| **Default**  | Desktop  |
| **Required** | No       |

**Description**: Whether Google rates the page as the mobile or the desktop version.

**Options**:
- `Mobile`: Simulates a smartphone on a slower connection. Scores are usually lower.
- `Desktop`: Simulates a desktop computer

**Example**: If most of your visitors shop on their phones, choose **Mobile**.

---

## Advanced Configuration

### How many past records should be kept?

| Property     | Value   |
| ------------ | ------- |
| **Type**     | Number  |
| **Default**  | 5       |
| **Required** | No      |

**Description**: How many check results are kept per sales channel. The plugin deletes older results before every new check.

**Example**: The trend arrows only compare the last two results. You only need a higher number if you evaluate the results elsewhere.

---

### API Key

| Property     | Value  |
| ------------ | ------ |
| **Type**     | Text   |
| **Default**  | empty  |
| **Required** | No, but recommended |

**Description**: Your API key for the Google PageSpeed Insights API. Without a key, requests run against a quota that all users without a key share, and it is often used up. The check then stores a score of 0. The key is free, but Google limits the number of requests per day even with a key.

**Test API Key** sends a test request to Google and tells you whether the key is valid. The test requires permission to edit settings. Without it, the test reports **API key is invalid** even if the key is correct.

How to get a key: [Google PageSpeed Insights – API key](https://developers.google.com/speed/docs/insights/v5/get-started#APIKey)

---

## Sales channel specific settings

All settings can be set for all sales channels together or for each sales channel separately. Select the sales channel at the top of the configuration.

| Setting                          | Scope                          |
| -------------------------------- | ------------------------------ |
| Active for this sales channel    | Global or per sales channel    |
| Test interval                    | Global or per sales channel    |
| Tests to perform                 | Global or per sales channel    |
| Device strategy                  | Global or per sales channel    |
| Past records kept                | Global or per sales channel    |
| API Key                          | Global or per sales channel    |

---

## Recommended configurations

### For everyday use

| Setting           | Recommended value      |
| ----------------- | ---------------------- |
| Test interval     | Daily                  |
| Tests to perform  | All four categories    |
| Device strategy   | Mobile                 |
| API Key           | Your own key           |

### After a relaunch or theme update

| Setting           | Recommended value      |
| ----------------- | ---------------------- |
| Test interval     | Every 6 hours          |
| Tests to perform  | Performance            |
| API Key           | Your own key           |
