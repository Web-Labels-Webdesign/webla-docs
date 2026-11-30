# 1.2.0

_Released 2026-11-27_

* The CMS block "Slider - Property links" can now also be placed in layouts for category pages (listing page). There it shows the links for the properties of all products in the category, including subcategories or all products of the dynamic product group. Each link appears only once.
* The maximum number of tiles is now limited to 12 by default, for new CMS blocks and for the slider at the cross-selling. Values that are already saved are kept.
* Fixed: the CMS block and the CMS element were also offered in layouts for shop pages and landing pages, where they show no tiles. They are now only available in layouts for product pages and listing pages.

# 1.1.0

_Released 2026-11-26_

* New translatable "Title" field per link. The title is shown in the tile above the description.
* New CMS block and CMS element "Slider - Property links" (category Commerce, the element also via "Replace element" in other blocks): the tiles can be placed freely in Shopping Experience layouts for product pages, with an optional custom or hidden headline and its own tag selection. The block is rendered wherever it is placed. To avoid an additional slider at the cross-selling, select the position "No automatic output (CMS block only)" in the plugin settings.
* Links can be grouped via tags: in the plugin settings (automatic output) and in the CMS element you can define that only links with certain tags are shown (empty = all). For example, guides can be shown in the CMS block and care instructions at the cross-selling.
* New plugin settings for the headline of the tiles above/under the cross-selling: text editable per language directly in the plugin configuration (globe icon, stored as snippet webla.propertyLinks.crossSellingHeadline) and an option to hide it.
* Link target configurable per link: automatic (internal links in the same tab, external links in a new tab), always same tab or always new tab. Additionally the rel attributes nofollow, sponsored and ugc can be set. Applies to tiles and links in the property table. Previously all links opened in a new tab.
* New translatable "Link text" field per link (e.g. "Learn more"). If set, a text link with an arrow is shown in the tile below the description.
* Tiles no longer have a fixed height: they grow with their content, all tiles of a slider get the height of the tallest tile. The former setting "Maximum tile height" now only limits the image as "Maximum image height", so texts are no longer cut off.
* Tile size, number and slider behaviour are configurable, for the tiles at the cross-selling in the plugin configuration and separately for each CMS block: minimum tile width, maximum image height, maximum number of tiles, navigation arrows (outside, inside, none), automatic rotation with interval, animation speed and spacing between tiles. Tiles are sorted by priority and name.
* Several links can now be assigned to a property group or option (multiple selection). New field "Priority" per link (higher = more important): the property table uses the link with the highest priority, tiles are sorted by priority (same priority: by name). The priority is also shown in the list view and can be edited inline. The assignments are saved with "Save" of the property or "Apply" in the option dialog, "Cancel" discards them.
* The name of a link is now only required in the default language. In other languages it is shown as placeholder and used as fallback as long as no own name is entered. Previously saving in another language without a name failed.
* Links can be duplicated: via "Save and duplicate" at the save button of the detail page (like for products) and via "Duplicate" in the context menu of the list. All content, image, sales channels and tags are copied, but not the assignments to properties.
* Reworked tile design in card style: subtle border, rounded corners, 16:10 image, shadow and image zoom on hover. By default the title uses the headline colour and H3 size of the theme, the text uses the theme text colour and font size.
* New plugin settings for the tiles: colour and font size of title and text as well as the corner radius. The hover colour can be customised via the CSS variable `--webla-tile-accent`.
* Tiles without a URL are no longer rendered as an empty link but as a non-clickable tile.
* The tile description is now sanitised on output (unsafe HTML such as scripts is removed).
* Fixed default values of the plugin configuration: "Display as" now defaults to "Links", the tile position to "Above the cross-selling".
* Property table: multiple options are output like in the standard again, without a space before the comma ("Cotton, Polyester").
* Improved compatibility with Shopware 6.7 (administration: language reset when creating, routing of the list view, translation placeholders, preview images of the CMS block).
