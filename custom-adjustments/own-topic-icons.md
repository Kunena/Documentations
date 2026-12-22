---
order: 4
source: https://www.kunena.org/docs/en/custom%20adjustments/own-topic-icons
---

# Own Topic Icons

Kunena lets you use a different set of topic icons in each category. This guide shows how to create and use your own
topic icons (Kunena 7.1 and 8.0). The topic icons are shown when the option **Selectable Topic Icons** of the
configuration is on (the default).

## Add a folder for your icons

Go to the folder `media/kunena/topic_icons` of your site and copy the folder `default`.

![](images/copy.png)

---

Rename the copy to `own_topic_icons` (or any other name). Do not change the folder `default`: an upgrade of Kunena
overwrites it.

![](images/rename.png)

---

## Put your icons in the folder

The file `topicicons.xml` of your folder lists the icons. Each `<icon>` has an attribute for each **Icon Type** of the
Kunena template (***Components -> Kunena Forum -> Templates -> your template -> Features***):

- **SVG** (the default): copy your SVG files to `media/kunena/topic_icons/own_topic_icons/user/svg` and enter their names
  (without `.svg`) in the attribute `svg`.
- **Fontawesome**: enter the name of a Font Awesome icon, without `fa-`, in the attribute `fa` (for example `car`). The
  icons are listed on [fontawesome.com](https://fontawesome.com/icons). If your Joomla template does not load Font
  Awesome, set **Load External CDN Fontawesome = Yes** in the tab *Features* of the Kunena template.
- **Images - Legacy**: replace the images in `media/kunena/topic_icons/own_topic_icons/user` with your own images, or
  enter the path of your image in the attribute `src`.

Example:

```xml
<icon id="1" name="exclamation" published="1" svg="exclamation" fa="car"
      title="COM_KUNENA_ICON_EXCLAMATION" src="user/exclamation.png"/>
```

The attribute `title` is a language key (or a text) shown as the name of the icon. Set `published="0"` to hide an icon.
Keep the `id` of the existing icons: the topics store the id of their icon.

![adjust-xml](images/adjust-xml.png)

![](images/own_icon_name.png)

![](images/change_name.png)

![](images/change_fontawesome.png)

## Use your icons in a category

Go to ***Components -> Kunena Forum -> Categories***, open a category and go to the tab **Category Settings**. Your folder
is now listed in **Topic Icons**. Select it and save.

![The option Topic Icons of a category](images/topic-icons.webp)

The topics of this category now show your icons.

## Make your icons the default

In ***Components -> Kunena Forum -> Templates -> your template***, tab *Advanced*, enter the name of your folder in
**Default Icon Set**.

![The option Default Icon Set of a template](images/template-settings.webp)

> [!NOTE]
> This setting is only the default of the new categories. For the existing categories, select your folder in each
> category.
