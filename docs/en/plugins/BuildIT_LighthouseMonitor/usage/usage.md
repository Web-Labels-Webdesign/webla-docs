# Usage guide

This guide covers all features of Lighthouse Monitor.

---

## Admin features

### Lighthouse results on the dashboard

#### What it does

The Administration dashboard shows a **Lighthouse results** section below the welcome area. It shows the latest check result of one sales channel:

- one tile each for **Performance**, **SEO**, **Best Practices** and **Accessibility**, with a score from 0 to 100
- an arrow below each score: green pointing up if the score rose since the previous check, red pointing down if it fell, grey pointing right if it stayed the same
- the date and time of the last check below the tiles

**Location**: Dashboard → Lighthouse results

The section only appears once at least one result has been stored.

#### Switching the sales channel

1. Open the dashboard
2. In the **Lighthouse results** section, click the select field above the tiles
3. Choose the sales channel whose results you want to see

When you open the dashboard, the first sales channel with results is selected.

#### Notes on the scores

- Categories you did not select under **Tests to perform** show 0.
- If a request to Google fails (for example because the quota is used up), the plugin stores 0 for that category and writes an entry to the Shopware log. An API key in the error message is masked.
- Lighthouse scores vary by a few points from one run to the next. A single arrow pointing down is no reason to worry. Look out for scores that fall over several checks.

---

### Testing the API key

#### What it does

The **Test API Key** button in the plugin configuration sends a test request to Google and tells you whether the key you entered is valid.

#### How to use it

1. Open **Extensions → My extensions → Lighthouse Monitor → Configure**
2. Enter the key under **Advanced Configuration**
3. Click **Test API Key**
4. **API key is valid** or **API key is invalid** appears in the top right corner
5. Click **Save**

The test request can take up to a minute.

---

## Automated processes

### Regular checks

The plugin registers the scheduled task `buildit.monitor_task`, which runs every 25 minutes. On every run, it checks for each active sales channel whether the configured **Test interval** has passed since the last check. Only then does it ask Google again.

The plugin tests the first domain of the sales channel, which is usually the home page. Headless sales channels and channels without a domain are skipped. Google has to be able to reach the domain from the internet.

For the checks to run, your shop has to process scheduled tasks and the message queue.

### Cleaning up old results

Before every check, the plugin deletes older results, so that each sales channel keeps only as many as set under **How many past records should be kept?**.

### Uninstalling

If you uninstall the plugin without choosing **Keep data**, the plugin deletes all stored results.
