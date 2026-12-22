---
order: 7
source: https://www.kunena.org/docs/en/troubleshooting/menu-issues
---

# Menu Issues

The Kunena menu is the bar of links across the top of the forum pages (Index, Recent Topics, New Topic, ...). Kunena builds it from the menu items below the **Home Page** item of the Joomla menu **Kunena Menu**. The bar is missing, or its links go to the wrong page, when these menu items were changed: for example when a forum link in another menu (the main menu, a top menu) was made as a new Kunena menu item instead of an alias, or when Kunena menu items were moved to another menu.

> [!TIP]
> A link to the forum in any other menu must have the menu item type **System Links > Menu Item Alias**, pointing to the **Home Page** item in **Kunena Menu**. The installation of Kunena makes such a link, **Forum**, in the menu which holds the home page of your site. Trashed menu items can still cause problems: empty the trash of the menus too.

![The menu item type Menu Item Alias](images/menu-type-alias.webp)

## Solutions

### Repair wrongly configured menu items

If a forum link in another menu (main, top, ...) was made as a menu item of Kunena, edit it in **Menus > [that menu]** and change its **Menu Item Type** to **System Links > Menu Item Alias**, with the **Home Page** of **Kunena Menu** as **Menu Item**.

### Repair the menu with the Menu Manager

Open **Components > Kunena Forum > Tools > Menu Manager**. It lists the problems it finds in your menus: legacy, conflicting and invalid menu items.

- **Fix Legacy** updates menu items made by older versions of Kunena.
- **Restore Kunena Menu** deletes the menu **Kunena Menu**, all its menu items and its menu modules, and makes them again with the default items. It also makes the **Forum** alias in the menu of your home page if it is missing. Changes you made to the Kunena menu items are lost. In Kunena 8.0 it needs the permission **Configure ACL & Options** of Kunena (a Super User has it).

Afterwards, check the links to the forum in your other menus: they must be of the type **Menu Item Alias**.

If the forum has no menu item at all, the **Dashboard** of Kunena tells you so; its button **Install Menus** opens the Menu Manager.

### Start again with a new Kunena Menu

When nothing else helps:

1. Trash all menu items that link to your Kunena forum, in all menus.
2. Empty the trash of the menus (**Menus > All Menu Items**, filter **Trashed**, then **Empty Trash**).
3. Use **Components > Kunena Forum > Tools > Menu Manager > Restore Kunena Menu**.
4. Check that the **Forum** link in the menu of your home page is published.

See also [Kunena Menu](../faq/kunena-menu.md) and [Menu Manager](../manual/backend/tools/menu-manager.md).
