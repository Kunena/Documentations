---
order: 3
source: https://www.kunena.org/docs/en/custom%20adjustments/category-icons
---

# Category Icons

## Different icons for different categories

These examples are for Kunena 7.1 and 8.0 with the Kunena templates Aurelia and Agora. What you enter in the field
**Category Icon** depends on the setting **Icon Type** of the Kunena template (***Components -> Kunena Forum ->
Templates -> your template -> Features***): *SVG* (the default), *Fontawesome* or *Images - Legacy*.

The field **Category Icon** is on the tab **Category Name and Description** of a category (***Components -> Kunena Forum
-> Categories*** and click a category). Only letters, digits, spaces, `-` and `_` are kept. When the field is empty, the
category gets the **Default category icon** of the template (tab *Advanced*), or a folder icon.

### SVG icons (Icon Type = SVG)

1. Open a category.
2. Enter the name of an icon, such as *house* or *alarm*. You can use the name of any SVG file in the folder
   `media/kunena/core/svg`, without `.svg`.

![enter_name_of_svg](images/enter_name_of_svg.png)

![own_svg](images/own_svg.png)

You can also add your own SVG files to this folder. Never replace an existing file: an upgrade of Kunena would overwrite it.

### Font Awesome icons (Icon Type = Fontawesome)

1. Open a category.
2. Enter the class of the icon, such as *fa-house* or *fa-dragon*.

You can use the icons that your Joomla template provides (Cassiopeia includes Font Awesome). If it does not, set **Load
External CDN Fontawesome = Yes** in the tab *Features* of the Kunena template: it loads Font Awesome 6. The icons are
listed on [fontawesome.com](https://fontawesome.com/icons).

![fontawesome_symbols](images/fontawesome_symbols.png)

### Your own images

> [!K80]
> The tab **Category Name and Description** has the field **Icon image**. Upload a PNG, JPG, GIF or WebP
> image (at most 1 MB) and save. The image replaces the icon on the forum index, for the category and as the small icon of
> a subcategory. See
> [Upload an icon image for a category](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/category-icon-image.md).

**Kunena 7.1** (and 8.0 if you prefer CSS):

1. Resize your images before you upload them: about 32x32 pixels is best.
2. Upload your images to `media/kunena/category_images`.
3. In the backend, go to ***Components -> Kunena Forum -> Templates***, select your template, click **Edit SCSS**, choose
   `custom.scss` and enter the following code:

   ```css
   .icon-gs {
     display: inline-block;
     background-image: url("/media/kunena/category_images/own_icon.png");
     background-repeat: no-repeat;
     width: 32px;
     height: 32px;
   }
   ```

4. Enter the name of the class in the field **Category Icon** of the category (here **icon-gs**).

If Joomla is installed in a subfolder, add the name of this folder to the path of the image:

```css
.icon-gs {
  display: inline-block;
  background-image: url("/subfoldername/media/kunena/category_images/own_icon.png");
  background-repeat: no-repeat;
  width: 32px;
  height: 32px;
}
```

When a category has new posts for the user, its icon also gets the class `knewchar` (in Kunena 7.1 only with the Icon
Type *Fontawesome* or *Images - Legacy*). To show another image then, add:

```css
.icon-gs.knewchar {
  background-image: url("/media/kunena/category_images/own_icon_new.png");
}
```

![own_images](images/own_images.png)

> [!WARNING]
> Keep a copy of the code you put in `custom.scss`, and check it after each upgrade of Kunena.
