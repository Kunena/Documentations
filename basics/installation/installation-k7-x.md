---
order: 2
source: https://www.kunena.org/docs/en/basics/installation/installation-k7-x
---

# Installation K7.x

This page describes the steps after the installation of Kunena 7.1, and what is different in Kunena 8.0. The installation
itself is described in [Installation](README.md).

> [!WARNING]
> Make a full backup of the site before the installation.

## Install Kunena

1. Check that your site meets the [requirements](../requirements/requirements-k7-x.md).
2. Make a full backup.
3. Install the Kunena package with **System > Install > Extensions**.
4. Go to **Components > Kunena Forum > Dashboard**.

## Install sample data (optional)

The sample data adds a few categories and a first topic, so that you can try the forum.

5. The Kunena dashboard asks **Would you like to install sample data?** Click **Yes**, then **Install** next to
   **Kunena Forum Sample Data**. Click **No** if you do not want them.

![sample_data](images/install_sample_data.png)

You can also install them later from the home dashboard of Joomla: the **Sample Data** module has the entry
**Kunena Forum Sample Data**.

## Create the Kunena menu

The forum needs a menu item to be reached on the site. As long as there is none, the dashboard shows the box
**Kunena Menus**.

6. Click **Install** in the box **Kunena Menus** (Kunena 8.0: **Install Menus**), or go to
   **Components > Kunena Forum > Tools > Menu Manager**.

![create_kunena_menu](images/create_kunena_menu.png)

7. In the **Menu Manager**, click **Restore Kunena Menu** and confirm with **Process**. Kunena creates the menu
   **Kunena Menu** with the pages of the forum, and a link **Forum** in the main menu of the site.

![kunena_menu_manager](images/kunena_menu_manager.png)

8. > [!K71]
   > In Kunena 7.1 the link **Forum** is created unpublished: go to **Menus** > your main menu and publish it.

   > [!K80]
   > In Kunena 8.0 the link **Forum** is published at once.

![publish_menu_item](images/publish_menu_item.png)

The forum is now ready. You can test it and change it as you like: see [Setup](../../setup/README.md).
