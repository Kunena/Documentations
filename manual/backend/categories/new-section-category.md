---
order: 4
source: https://www.kunena.org/docs/en/manual/backend/categories/new-section-category
---

# New Section/Category

### Sections, Categories, Sub-Categories

#### Definitions

Kunena topics (also called threads) are organised in categories, and categories are organised in sections. Before you can
create a topic you need a category, and before you can create a category you need a section.

### Categories

The categories of Kunena are not Joomla categories: Kunena has its own table of categories, and every category has its own
ID. Topics are created in categories and can be moved between categories.

### Sections

Sections are a special kind of category. The differences between sections and categories:

![](images/category_table.png)

A section (parent *Top Level*) never has a parent. You can never write posts in a section or move topics into it. A category
always has a parent: a section or another category. The hierarchy is: Section -> Category -> Sub-Category.

![The section Main Forum with its categories Welcome Mat and Suggestion Box](images/categories.webp)

"Child boards" are simply sub-categories. You can write posts in categories and sub-categories (at any depth), never in
sections.

### Create a new Section

***Backend -> Components -> Kunena Forum -> Categories***

- Click **New Category**
- Select *Parent*: *Top Level*
- Enter a *Name* for your section
- Select *Published*
- *Description* and *Category Header* are optional (see [Category Description](category-description.md)).
- Click **Save & Close**

![A new section: the parent is Top Level](images/new-section.webp)

### Create a new Category

The steps are the same as for [a new section](#create-a-new-section), but choose an existing section (or category) as
the *Parent*. See also [Sections & Categories](../../../setup/sections-categories.md).

> [!NOTE]
> A new category uses the Joomla access level *Public*: everybody can read it, registered users can write in it. Change this
> on the tab *Category Permissions*. You can edit a category later by clicking its name in the list.
