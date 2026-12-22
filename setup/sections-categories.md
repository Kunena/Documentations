---
order: 3
source: https://www.kunena.org/docs/en/setup/sections-categories
---

# Sections & Categories

This tutorial shows how to set up sections and categories.

## Step 1: Create a section

The categories are the places where your members post their topics. They are grouped in **sections**. A section is a top
level category: it is a header for the categories below it, and nobody can post in a section itself. A new installation
has the section *Main Forum* with the categories *Welcome Mat* and *Suggestion Box*. You can add your categories to *Main
Forum* or create a new section. Let us create a new section to learn the whole process.

- Go to ***Components -> Kunena Forum -> Categories***.
- Click **New Category**.

![The list of the categories](images/categories.webp)

On the tab **Category Name and Description**:

- **Parent**: choose *Top Level*. This makes the new category a section.
- **Name**: the name of your section.
- **Published**: *Published*.
- **Description** and **Category Header** are optional. BBCode is allowed, HTML is not. You can decide later whether
  you want them, once you have seen where they show up in the forum.
- Click **Save & Close**.

![A new section: the parent is Top Level](images/new-section.webp)

The new section is added to the list of categories in the backend. In the forum, the index page shows the *Name* and the *Description* of the new section, once it has a category.

> [!K80]
> In Kunena 8.0 an administrator can also create, edit and delete sections and categories from the forum itself, see
> [Create, edit and delete categories in the forum](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/frontend-categories.md).

## Step 2: Create categories

Now create the categories that go in this section:

- Go to ***Components -> Kunena Forum -> Categories***.
- Click **New Category**.
- **Parent**: choose the section you created earlier.
- Fill in the other fields. For our example we create three categories:
  - Joomla Questions
  - WordPress Questions
  - Drupal Questions

![A new category: the parent is the section](images/new-category.webp)

The tab **Category Name and Description** also has:

- **Alias**: the part of the URL of the category. It is filled in from the name when you leave it empty.
- **Category Icon**: the name of an icon, see [Category Icons](../custom-adjustments/category-icons.md).
- **Category CSS Class Suffix**: text added to the CSS classes of the category, for a different design per category.
- **Topic Template**: the text the editor is prefilled with when a user starts a new topic in this category.
- > [!K80]
  > **Icon image** (upload an image instead of an icon class) and, on a multilingual site, **Language**.

## Step 3: Define the permissions of the categories

On many sites some categories are meant for certain users only. Kunena uses the Joomla access levels and user groups for
this. Open the tab **Category Permissions**.

**Access Control Type** chooses how the access is defined:

- **Access Level**: **Access Level** is the Joomla access level which may see the category. This is enough for most
  sites. You can define your own access levels in ***Users -> Access Levels***.
- **User Groups**: choose this only if you want a finer control, see below.
- > [!K80]
  > With the plugin *Kunena - ACL* enabled: **Rank**, a minimum rank to see, post and reply, see
  > [Access by rank](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/category-access-rank.md).

![The access of a category with an access level](images/category-access-level.webp)

With the access control type **User Groups** you get these settings:

- **Primary User Group**: the user group that is allowed to view this category. By default everyone who inherits the
  user group may see it; set *Primary Includes Child Groups* to *No* to restrict it to this group only.
- **Primary Includes Child Groups**: should the child groups of the primary group have access as well? If set to *No*,
  only the selected group has access.
- **Secondary User Group**: a second user group that is allowed to view this category, useful for example if both
  *Publishers* and *Managers* need to see it. You can disable it by choosing the same group as the *Primary User
  Group*. It is often better to create an access level instead.
- **Secondary Includes Child Groups**: should the child groups of the secondary group have access as well?

> [!NOTE]
> **Public** means either everyone or only guests, depending on *Includes Child Groups*, as long as you have not changed
> the *Guest User Group* in ***Users -> Manage -> Options***.

![The access of a category with user groups](images/category-access-groups.webp)

For a category (not a section), both access control types also have **User Groups Allowed To Post** (who may start a new
topic) and **User Groups Allowed To Reply**. They only apply to users who can already see the category. To let guests
post, see [Public Write Access](public-write-access.md).

## Step 4: Category settings

The tab **Category Settings** (not shown for a section):

- **Locked**: nobody but moderators and administrators can create new topics or replies in a locked category (or move
  posts to it).
- **Review posts**: posts are reviewed by moderators before they are published in this category. If the category has no
  moderators, the administrators must approve the posts, which are kept on hold.
- **Allow anonymous messages**: registered users can post anonymously in this category. No user related information is
  stored with an anonymous message (not even the IP address).
- **By default post replies as**: if anonymous messages are allowed, the default choice for the user. Users can later
  edit their own posts to be anonymous, but only moderators can edit anonymous posts.
- **Allow Polls**: allow polls in this category.
- **Category Channels**: show the topics of other categories in this one (category aliases, announcements in several
  categories, collections of categories).
- **Order Topics By**: the default order of the topics in this category.
- **Topic Icons**: the set of topic icons of this category, see [Own Topic Icons](../custom-adjustments/own-topic-icons.md).
- **Allow rating**: let users rate the topics of this category.
- > [!K80]
  > **Hide replies for guests**, **Users see only their own topics** (a helpdesk category) and **Close
  > inactive topics after (days)**.

![The tab Category Settings](images/category-settings.webp)

The tab **Display Settings** chooses whether the category and its subcategories are shown on the category index. The tab
**Moderation settings for this category** (once the category is saved) lists the moderators of the category.

> [!K80]
> In Kunena 8.0 you can also choose **Moderator groups** in the tab **Moderation settings for this category**. On a
> multilingual site, Kunena 8.0 adds the tab **Translations** for the name and the descriptions in the other languages.

## Step 5: Publish the categories

- Check the list in ***Components -> Kunena Forum -> Categories***.
- Make sure the categories are indented under their section.
- Make sure the status of each category is published (a green check mark). If it is not, click the status icon.

## You've finished

Open the forum: its index shows the new section with the categories. For more features, see the [add-ons](../plugins/README.md)
for Kunena.

This tutorial first appeared at [OSTraining](https://www.ostraining.com/blog/joomla/kunena/) and all credit for the
original text and images goes to its author. It has been updated for the current versions of Kunena.
