# How-to guide

This guide shows step-by-step workflows for the most common tasks with the Repeater
field.

---

## How the plugin works

```
Create repeater with sub-fields → maintain entries → display in Shopping Experience
```

1. You define a custom field of type **Repeater** and decide which sub-fields an entry
   consists of.
2. Editors maintain any number of entries on the respective entity (e.g. a product).
3. The Shopping Experiences element **Repeater Box** renders the entries in the
   storefront.

---

## Common workflows

### Workflow: Create a repeater field

**Goal**: Create a custom field that holds several entries with the same structure.

**Steps**:

1. **Open the custom field set**
   - Navigate to: `Settings → Custom fields`
   - Open an existing set or create a new one and assign it to an entity (e.g. products).
2. **Create the custom field**
   - Click **New custom field** and select the type **Repeater**.
3. **Add sub-fields**
   - Under **Sub-fields**, click **Add sub-field**.
   - Set **Technical name** (e.g. `title`), **Field type**, **Label** and optionally
     **Placeholder** and **Required field**.
   - Repeat for every further field.
4. **Set limits** *(optional)*
   - Enter **Minimum items** and **Maximum items** (empty maximum = unlimited).
5. Save the custom field.

**Result**: The repeater field appears on the assigned entity in the custom fields tab.

> **Tip**: Use meaningful technical names such as `title`, `image`, `url` or `date`. The
> Repeater Box uses them to detect how a field should be displayed (see
> [Automatic field detection](#automatic-field-detection)).

---

### Workflow: Maintain entries

**Goal**: Add content to a repeater field.

**Steps**:

1. Open the entity, e.g. `Catalogues → Products → [product]`.
2. Scroll to the repeater field in the custom fields tab.
3. Click **Add entry** and fill in the sub-fields.
4. Reorder, collapse/expand or remove entries via their actions as needed.
5. Save.

**Result**: The entries are saved and can be displayed in the storefront.

---

### Workflow: Translate entries

**Goal**: Maintain a repeater field in several languages.

**Prerequisite**: The custom field set is marked as **translatable**.

**Steps**:

1. Create and save the entries in the **default language** first.
2. Switch the language at the top of the administration.
3. Translate the texts of the entries and save.

**Result**: Every language shows its own content. Languages without a translation show
the entries of the default language.

> **Note**: As long as a repeater field has no entries in the default language, it is
> locked in all other languages. A hint then explains that the entries have to be created
> in the default language first. This prevents data that only exists in a translation and
> would have no fallback in the storefront.

When you add, remove or reorder entries in the default language, the structure is only
synchronised for languages that already have their own content. Languages that have not
been translated yet stay untouched and keep using the fallback.

---

### Workflow: Display entries in a Shopping Experience

**Goal**: Show the entries of a repeater field on a product, category or landing page.

**Steps**:

1. **Open the layout**
   - Navigate to: `Content → Shopping Experiences` and open the layout.
2. **Insert the block**
   - In the block selection, choose the category **Custom fields** and drag the
     **Repeater Box** block into the section.
3. **"Content" tab**
   - Select the **Repeater field**. The preview uses the demo product / demo category
     selected at the top of the editor, otherwise sample data.
4. **"Display" tab**
   - Choose an **Entry layout**. **Automatic** uses the recommended layout.
   - Set the **Display mode** (grid, list, slider, marquee) and the number of visible
     entries per device.
5. **"Fields" tab** *(optional)*
   - Adjust **Display as**, **Show**, **Show label** and the order per sub-field.
     **Detect automatically** resets all field settings.
6. Save the layout and assign it to the page if necessary.

**Result**: The storefront shows the entries of the respective page in the chosen layout.

---

### Workflow: Logo marquee for partners or brands

**Goal**: Let logos run endlessly from side to side, each with a link.

**Steps**:

1. Create a repeater field with the sub-fields `logo` (media), `name` (text) and `url`
   (text) and maintain entries.
2. Insert a **Repeater Box** in the Shopping Experience and select the field.
3. In the **Display** tab, set the **Display mode** to **Marquee**.
4. Enable **Logo display**, optionally **Logos in greyscale, coloured on hover**.
5. Configure **Speed**, **Direction** and **Pause on hover**.
6. In the **Fields** tab, set the **Link display** of the link field to **Whole entry
   clickable** and hide the `name` field.

**Result**: A frameless logo band with uniform image height. The hidden name is still
used as the accessible name of the link. Visitors with "reduce motion" enabled see a
static, horizontally scrollable row.

---

### Workflow: FAQ as accordion

**Goal**: Display questions and answers as collapsible entries.

**Steps**:

1. Create a repeater field with the sub-fields `question` (text) and `answer` (text
   editor). Optionally add a switch `open` to show individual entries expanded.
2. Insert a **Repeater Box** in the Shopping Experience.
3. In the **Display** tab, choose the **Accordion** layout (recommended automatically for
   this field combination).

**Result**: An FAQ accordion that works without JavaScript.

---

## Layouts

| Layout | Suggested when | Arrangement |
| --- | --- | --- |
| Card | image + title or text | grid, list, slider, marquee |
| Teaser | (manual) image as background, text on top | grid, list, slider, marquee |
| Table | 4+ short values, no image or long text | – |
| Timeline | date + title | – |
| Accordion | title + formatted text (FAQ) | – |
| Field list | everything else, all fields with their label | grid, list, slider, marquee |

### Slider options

- **Visible entries** for desktop, tablet and mobile
- **Arrow navigation** and **dot navigation** can be switched separately
- **Rotate automatically** with a configurable **Change interval (ms)**; pauses while the
  mouse is over the slider

---

## Automatic field detection

The Repeater Box derives the role of each sub-field from its field type and technical
name. In the **Fields** tab, every role can be changed via **Display as**.

| Sub-field | Detected role | Storefront output |
| --- | --- | --- |
| first media field | Main image | image on top of the entry, aspect ratio configurable |
| text named `title`, `headline`, `name`, `question`, … | Heading | heading of the entry |
| text named `subtitle`, `subline`, `kicker`, … | Subheading | |
| text named `link`, `url`, `href` | Link / button | button, text link or whole entry clickable |
| text editor | Formatted text | formatted text |
| colour picker | Accent colour | border, badge, marker of the entry |
| select | Badge | translated option label |
| date | Date | localised date, format configurable |
| number | Number | |
| switch/checkbox named `active`, `visible`, … | Only show entries with "yes" | entries with "no" are hidden |
| switch/checkbox named `open`, `expanded`, … | Open in accordion | entry is expanded in the accordion |
| other switch/checkbox | Yes/no icon | ✓ / ✗ |
| entity | Reference | product / category as link with its name |

External links open in a new tab by default (**Open in new tab → Automatic**).

---

## Troubleshooting

### The repeater field is locked in a language

The field has no entries in the default language yet. Switch to the default language,
create the entries and save. Afterwards the field can be edited in every language.

### The Repeater Box shows nothing

- Check whether the page (product, category …) has entries in this repeater field.
- Check whether a sub-field was detected as **Only show entries with "yes"** and the
  entries are disabled there.
- Clear the cache after changes if necessary.

### Hint "These sub-fields no longer exist"

A sub-field was removed or renamed in the custom field after the box was set up. The
setting is ignored. **Detect automatically** in the **Fields** tab rebuilds the field
settings.

### A link is not rendered

For security reasons, only links starting with `http://`, `https://`, `mailto:`, `tel:`,
`/` or `#` are rendered.
