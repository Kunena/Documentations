---
order: 14
source: https://www.kunena.org/docs/en/faq/kunena-menu
---

# Menu Tips

#### Change the default page of the forum

You choose which page people see first when they open the forum.

Step 1) Go to **Menus > Kunena Menu** and open the menu item **Forum**.

![](images/edit_menu_item.png)

Step 2) Change **Default Menu Item**, for example to *Index* or *Recent Topics*.

![](images/change_default.png)

---

#### Restore the Kunena menu

Use the trash-burn-build technique (see also [Menu Issues](../troubleshooting/menu-issues.md)):

1. Trash all menus and menu items of your forum, in the Kunena Menu and in other menus.
2. Empty the trash of the menu items.
3. Go to **Components > Kunena Forum > Tools > Menu Manager** and click **Restore Kunena Menu**. It deletes the Kunena Menu and
   creates it again.
4. Kunena also creates a menu item **Forum** (a Menu Item Alias) in the menu of your home page. Move or rename it if you want.

#### Change the URL / menu alias

To change `www.example.com/forum` to `www.example.com/discussions`, change the alias of the Kunena menu item, not of a link in
another menu:

1. Go to **Menus > Kunena Menu**.
2. Open the menu item **Forum**.
3. Change its **Alias**.

#### Rename or translate the menu items (Index, Recent Topics...)

The text of the tabs of the forum is the title of the menu items: **Menus > Kunena Menu**, open the menu item and change its
**Menu Title**.

#### Show and hide menu items

Publish or unpublish the menu items in the Kunena Menu. You can also restrict a page to some users with the **Access** of the
menu item.

> [!NOTE]
> Hiding a page from the menu does not hide it from resourceful users: they can still open it with its address. But they never
> see the posts of categories they may not read.

#### Menu item types

These are the menu item types of **Kunena Forum** (**Menus > Kunena Menu > New > Menu Item Type**):

- **Home Page**: the parent of the other Kunena menu items (the menu item *Forum*).

  > [!K80]
  > In Kunena 8.0 it can also show only some categories, to run several forums on one site
  > ([Multiple forums on one site](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/multi-forum-menu.md)).
- **Category List**: the index of the categories. **Category Id** shows only a part of the category tree.
- **Show Category**: the topics of one category.
- **Recent Topics**, **Recent Posts**, **My Topics**, **Unread**, **Moderator Topics**: lists of topics or posts (see below).
- **Create Topic**: a new topic, in any category or in one category.
- **Search Topics**: the advanced search.
- **User Profile**, **Edit User**, **User List**: the profiles and the list of users.
- **Custom Content**: a page of your own, for example [rules or help pages](rules-or-help-pages.md).
- **General Statistics**, **Who Is Online**, **Category Subscriptions**, **Manage Categories** and others.
- > [!K80]
  > **Inbox**, **My Drafts**, **Moderation Log**.

#### Recent Topics

**Select View** chooses the list:

- **Recent Topics**: the topics with a new post
- **Newest Topics**: the new topics
- **Unanswered Topics**: the topics without a reply
- **Sticky Topics**, **Locked Topics**
- **Unapproved Topics**, **Deleted Topics**: for the moderators

The type **My Topics** lists the topics of the current user: **My Recent Topics**, **Posted By Me**, **Started By Me**,
**My Subscriptions**, **My Favorites**.

#### Create Topic

Starts a new topic, in any category (the default) or in one category.

#### User Profile

The profile of the current user. To restrict it to registered users, use the **Access** of the menu item.

- **Use Integration**: *Yes* sends the user to the profile of another component (Community Builder, JomSocial...) when one is
  integrated.

#### Show Category

Shows the topics of one category. Use it to put a category in your menu (see [Custom Menu Items](custom-menu-items.md)).
