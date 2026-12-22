---
order: 5
source: https://www.kunena.org/docs/en/basics/uninstall-kunena
---

# Uninstall Kunena

Since Kunena 7, Kunena is uninstalled like any other Joomla extension, in the extension manager of Joomla. This is the same
in Kunena 8.0. There is no longer a tool in Kunena itself to do it.

> [!WARNING]
> This removes Kunena completely, with all its database tables: the categories, topics, messages and users of the forum are
> deleted. To upgrade Kunena, do not uninstall it: see [Upgrade](../upgrade/README.md).

1. Make a full backup of your site.
2. Go to **System > Manage > Extensions**.

![ext1](images/ext1.png)

3. Search for **Kunena**.
4. Select the Kunena package (type **Package**). Uninstalling the package also removes the component, the library, the media
   files and the plugins of Kunena. Select also the Kunena language pack and the add-ons for Kunena
   (Kunena Discuss, the Kunena modules, the plugins of other developers), if you have them: they are not part of the package.
5. Click **Uninstall** and confirm.

![ext2](images/ext2.png)

The Kunena menu and the menu items of the forum are deleted too.

> [!TIP]
> If you may install Kunena again later, first make a separate backup of all the Kunena tables (`#__kunena_*`) and of the
> folder `media/kunena` (attachments and avatars). With them you can restore the forum.
