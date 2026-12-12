---
order: 9
source: https://www.kunena.org/docs/en/manual/backend/tools/uninstall-kunena
---

# Uninstall Kunena

> [!NOTE]
> Kunena 6 and older had an *Uninstall Kunena* tool under *Tools*. Kunena 7.1 and 8.0 do not have it: uninstall Kunena with
> the Joomla extension manager, as described below.

> [!WARNING]
> Uninstalling the component **Kunena Forum** deletes all the forum data in the database: categories, topics, messages,
> users' forum profiles and settings. Back up your site and database first. To update Kunena, do not uninstall it: install
> the new package over it.

***Backend -> System -> Manage -> Extensions***

- Search for *Kunena*
- Select the Kunena package (type *Package*, name *pkg_kunena* or *Kunena Forum Package*)
- Click **Uninstall** and confirm

Uninstalling the package removes the component, the library, the media and the plugins of Kunena. It does not remove
separate add-ons such as Kunena Discuss, the Kunena modules or the language packs: uninstall those separately.
