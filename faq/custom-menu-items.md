---
order: 9
source: https://www.kunena.org/docs/en/faq/custom-menu-items
---

# Custom Menu Items

Kunena menu items belong in the **Kunena Menu**. Do not create Kunena menu items in other menus, and do not move them from the
Kunena Menu to another menu (the main menu, the top menu...). Wrong Kunena menu items always lead to errors, even if the errors
do not show at once. This page shows the right way: create the item in the Kunena Menu, and link to it from the other menu with a
**Menu Item Alias**.

### 1. Create the Kunena menu item

In this example we link the main menu to one category, *Suggestion Box*.

Step 1) Go to **Menus > Kunena Menu** and click **New**.

![](images/new_item.png)

Step 2) **Menu Item Type**: **Kunena Forum > Show Category**.

![](images/show_category.png)

Step 3)

1. Enter a **Menu Title**.
2. Select the category.
3. Choose as **Parent Item** the menu item **Forum** (its type is *Kunena Forum » Home Page*).

![](images/menu_conf.png)

The menu item is in the Kunena Menu (1), and the forum shows it as a tab (2).

![](images/menu_item_list.png)

If you do not want this tab (or another tab) in the menu of the forum, hide it: in the menu item, tab **Link Type**, set
**Display in Menu** = *No*.

![](images/hidden_tab.png)

### 2. Create the Menu Item Alias in the main menu

Step 1) Go to **Menus > Main Menu** (or the menu you want) and click **New**.

Step 2) **Menu Item Type**: **System Links > Menu Item Alias**.

![](images/menu_item_alias.png)

Step 3) In **Menu Item**, click **Select**: you get the list of your menu items.

![](images/select.png)

Step 4) Select the new Kunena menu item. You can choose any existing menu item, but here we choose the new one.

![](images/select_menu_item.png)

Step 5) Enter the **Menu Title** (1) and save. The **Alias** (2) can be anything: it is not shown in the address. A Menu Item
Alias always shows the address of its target menu item.

![](images/name_of_menu.png)

> [!NOTE]
> Whatever menu items you create: a link to the forum in another menu must always have the type **Menu Item Alias**. See also
> [Menu Issues](../troubleshooting/menu-issues.md) and [Menu Tips](kunena-menu.md).
