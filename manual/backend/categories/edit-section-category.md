---
order: 3
source: https://www.kunena.org/docs/en/manual/backend/categories/edit-section-category
---

# Edit Section/Category

***Backend -> Components -> Kunena Forum -> Categories -> (click the category) -> (tab) Display Settings***

The edit page of a category has the tabs *Category Name and Description*, *Category Permissions*, *Category Settings*,
*Display Settings* and *Moderation settings for this category* (Kunena 8.0 adds *Translations* and *Subscribers*).

### Display Settings

These settings choose what the **category index** shows. *Display This Category* and *Display Sub-Categories* have the
values *Never in Category Index*, *Up to Section Level*, *Up to Category Level* and *Up to Sub-Category Level*.

The default of both is *Up to Sub-Category Level*.

![The tab Display Settings](images/display-settings.webp)

#### Examples

A forum has the category *Welcome Mat* with two sub-categories.

| Display This Category | Display Sub-Categories | The category index shows |
| --- | --- | --- |
| Up to Sub-Category Level | Up to Sub-Category Level | *Welcome Mat* and its sub-categories (the default) |
| Up to Sub-Category Level | Never in Category Index | *Welcome Mat* without its sub-categories; open the category to see them |
| Never in Category Index | Up to Sub-Category Level | Not *Welcome Mat*; open its section to see it |

This works also for a sub-category: set *Display This Category* of one sub-category to *Never in Category Index*, and the index
shows only the other one. **See More...** shows all of them.
