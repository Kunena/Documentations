---
order: 2
source: https://www.kunena.org/docs/en/manual/backend/categories/coloured-categories
---

# Coloured Categories

You can give categories their own colours on the category index with a CSS class suffix.

##### How it's done

Edit the category: ***Categories -> (edit a category) -> (tab) Category Name and Description -> Category CSS Class Suffix***.
The suffix is added to the CSS classes of the section block and of the category rows (for example `category-red`).

The Aurelia template has these pre-defined colours:

- -blue
- -yellow
- -grey
- -red
- -pink
- -green

![](images/css_class_suffix.png)

> [!NOTE]
> The Agora template (the default of a new Kunena 8.0 install) has no pre-defined colours: define your own as below.

##### Define your own colour

Add the CSS of the colour to the custom styles of the template, see [Edit SCSS](../templates/edit-scss.md) or
[Edit CSS](../templates/edit-css.md).

**This example adds a purple colour**

```css
.category-purple:nth-child(2n+1) {
    background-color: #b78ecc;
}
.category-purple:nth-child(even) {
    background-color: #9c50c1;
}
```

Now you can use the Category CSS Class Suffix `-purple`.
