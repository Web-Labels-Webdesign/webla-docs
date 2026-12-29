# Configuration Settings

This document describes all available settings for **Images in Product Reviews**.

**Navigation**: Extensions → My Extensions → Images in product reviews → Configure

Every setting can be overridden per sales channel — use the sales channel selector at the top of the configuration dialog.

---

## Review File Upload Configuration

### Optional override media folder

| Property     | Value                                 |
| ------------ | ------------------------------------- |
| **Type**     | Select (media folder)                 |
| **Default**  | Empty (plugin's "Image Reviews" folder used) |
| **Required** | No                                    |

**Description**: On install the plugin creates its own "Image Reviews" media folder. All customer uploads are stored there by default. Set this option only if you want review uploads routed into a different existing folder instead.

**Example Use Case**: You already manage media in a dedicated folder structure and want review uploads to land there — for example, in a "Customer Content" folder.

---

### Background image of the "Upload image" tile in the review gallery

| Property     | Value         |
| ------------ | ------------- |
| **Type**     | Media select  |
| **Default**  | Empty         |
| **Required** | No            |

**Description**: Select an image from the media library as the background of the "Upload image" tile. The tile appears in the gallery next to the customer images, as soon as the product has at least one approved review with an image.

**Example Use Case**: A call-to-action banner that motivates customers to share product photos with their review.

---

### Background image if no review images are available

| Property     | Value         |
| ------------ | ------------- |
| **Type**     | Media select  |
| **Default**  | Empty         |
| **Required** | No            |

**Description**: Select an image shown on the product page in the "Description" tab below the product description, as long as the product has no approved review with an image.

**Example Use Case**: A subtle placeholder graphic or a "No customer photos yet" message.

---

### Show images from all variants in gallery

| Property     | Value  |
| ------------ | ------ |
| **Type**     | Switch |
| **Default**  | Off    |
| **Required** | No     |

**Description**: When enabled, the product page gallery aggregates review images from **all** variants of the product, not just the currently selected variant.

**Options**:
- `Off`: Only images from reviews of the currently selected variant are shown.
- `On`: Images from reviews of every variant are displayed together.

**Example Use Case**: Products with many color or size variants — you want every visitor to see the full visual feedback regardless of the selected variant.

---

## Sales Channel Specific Settings

| Setting                                   | Scope             |
| ----------------------------------------- | ----------------- |
| Optional override media folder            | Per sales channel |
| Background image of "Upload image" tile   | Per sales channel |
| Background image without review images    | Per sales channel |
| Show images from all variants             | Per sales channel |

---

## Recommended Configurations

### For shops with many product variants

| Setting                        | Recommended Value |
| ------------------------------ | ----------------- |
| Show images from all variants  | On                |

### For shops with centralized media organization

| Setting                        | Recommended Value                 |
| ------------------------------ | --------------------------------- |
| Optional override media folder | Custom folder (e.g., "Customer Content") |
