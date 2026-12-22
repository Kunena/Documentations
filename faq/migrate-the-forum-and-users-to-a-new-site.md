---
order: 15
source: https://www.kunena.org/docs/en/faq/migrate-the-forum-and-users-to-a-new-site
---

# Migrate the forum and users to a new site

This page moves the forum and its users from an existing Joomla site to a newly installed Joomla site, with phpMyAdmin.
To import another forum, or Kunena 5 and older, use the Kunena Importer: see [Migration](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/migration/README.md).

> [!WARNING]
> Make a complete backup of both sites before you begin.

> [!NOTE]
> Use the same major version of Joomla on both sites (for example Joomla 5 on both), and a supported Kunena (7.1 or later) on
> the old site. Upgrade the old site first if needed (see [Upgrade](../basics/upgrade/README.md)). To move a whole site, a
> backup tool such as Akeeba Backup is simpler.

### Export from the old site

Export the Joomla user tables of your old site: `#__users`, `#__user_usergroup_map`, `#__usergroups`, `#__viewlevels`, and
`#__user_profiles` and `#__user_notes` if you use them (`#__` is the prefix of your tables).

![](images/export_joomla_user_tables.png)

Export all the Kunena tables (`#__kunena_...`) of your old site.

![](images/export_kunena_tables.png)

Copy the folders `media/kunena/avatars` and `media/kunena/attachments` of your old site.

### On the new site

Install Joomla, then drop the same Joomla user tables from the new database.

![](images/empty_or_drop.png)

Import the Joomla user tables and the Kunena tables into the new database.

![](images/import_database.png)

If the old site used another table prefix, select the imported tables and rename their prefix to the prefix of the new database.

![](images/rename_old_prefix.png)

In the Joomla administrator go to **System > Maintenance > Database** and check the database. If it shows problems, click
**Update Structure**.

Copy the folders `avatars` and `attachments` into `media/kunena` of the new site.

Install Kunena: the same version as on the old site, or a newer one. Then go to **Components > Kunena Forum > Tools** and run
**Synchronize Users** and **Recount Statistics**.
