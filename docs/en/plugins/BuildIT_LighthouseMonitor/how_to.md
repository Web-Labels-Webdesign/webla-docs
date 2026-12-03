# How-to guides

Step-by-step guides for common tasks with Lighthouse Monitor.

---

## Setting up monitoring for the first time

**Goal**: Your shop is checked daily and the scores appear on the dashboard.

1. Create a free API key for the PageSpeed Insights API: [Google PageSpeed Insights – API key](https://developers.google.com/speed/docs/insights/v5/get-started#APIKey)
2. Open **Extensions → My extensions → Lighthouse Monitor → Configure**
3. Leave **All Sales Channels** selected at the top
4. Select all four categories under **Tests to perform**
5. Set **Test interval** to **Daily** and **Device strategy** to **Mobile** or **Desktop**
6. Enter the API key under **Advanced Configuration** and click **Test API Key**
7. Click **Save**

**Result**: Every active sales channel is checked on the next run of the scheduled task (every 25 minutes) at the latest. After that, the **Lighthouse results** section appears on the dashboard.

---

## Excluding a sales channel from checks

**Goal**: A test or staging channel should not be checked.

1. Open **Extensions → My extensions → Lighthouse Monitor → Configure**
2. Select the sales channel at the top
3. Switch off **Active for this sales channel**
4. Click **Save**

**Result**: The plugin no longer sends requests to Google for this sales channel and stores no new results.

---

## Checking one sales channel on mobile and the others on desktop

**Goal**: Different strategies per sales channel, for example mobile for the B2C shop and desktop for a B2B portal.

1. Open **Extensions → My extensions → Lighthouse Monitor → Configure**
2. With **All Sales Channels** selected, set **Device strategy** to **Desktop** and save
3. Select the B2C sales channel at the top
4. Set **Device strategy** to **Mobile** there and save

**Result**: The B2C channel is checked on mobile, all others on desktop.

---

## Troubleshooting: all scores are 0

**Goal**: Find out why no real scores come in.

1. Check under **Tests to perform** whether the categories are selected. Categories that are not selected always show 0.
2. Test the API key with **Test API Key**. Without a valid key, the shared quota at Google is often used up.
3. Check whether Google can reach the first domain of the sales channel. Google can't test local addresses (`localhost`), internal hosts or password-protected shops.
4. Look for errors containing `runPagespeed` in the Shopware log. Google's message usually names the cause.

**Result**: After the fix, the next check shows real scores. It runs as soon as the test interval has passed since the last check.
