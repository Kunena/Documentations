---
order: 6
source: https://www.kunena.org/docs/en/basics/folder-structure
---

# Folder Structure

Kunena installs its files in these folders of your Joomla site:

```
/administrator/components/com_kunena
/components/com_kunena
/api/components/com_kunena          (Kunena 8.0)
/libraries/kunena
/media/kunena
/plugins/kunena
/plugins/system/kunena
/plugins/finder/kunena
/plugins/privacy/kunena
/plugins/quickicon/kunena
/plugins/sampledata/kunena
/plugins/task/kunena
/plugins/webservices/kunena         (Kunena 8.0)
```

Kunena also uses the cache and log folders of Joomla.

> [!WARNING]
> Do not change the files of Kunena: an update replaces them and your changes are lost. Use
> [template overrides](../custom-adjustments/template-overrides.md) or plugins instead.

## /administrator/components/com_kunena

The backend of Kunena (**Components > Kunena Forum**), with the database scripts of the installation and the updates.

## /components/com_kunena

The frontend of the forum. The forum templates are in `/components/com_kunena/template`: Aurelia, and in Kunena 8.0 also
Agora, the default template of a new install.

## /api/components/com_kunena

Kunena 8.0 only: the REST API, through the web services of Joomla. See
[REST API](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/rest-api.md).

## /libraries/kunena

The library of Kunena: the code which makes the forum work, used by the component and the plugins.

## /media/kunena

The files of the forum which the browser loads, and the files of the users:

- `attachments`: the attachments of the messages, in a folder per user.
- `avatars`: the avatars uploaded by the users, and the avatar gallery.
- `category_images`, `emoticons`, `ranks`, `topic_icons`, `labels`: the images of the forum.
- `core`: the scripts and stylesheets of Kunena.

> [!TIP]
> Keep `media/kunena` in your backups: the attachments and the avatars are not in the database.

## /plugins/kunena

The Kunena plugins: the integration with Joomla, Gravatar, Smart Search... (see **Components > Kunena Forum > Plugins**). In
Kunena 7.1 the plugins for Community Builder, JomSocial, EasySocial, EasyBlog and UddeIM are here too; since Kunena 8.0 they are
add-ons. Add-ons and plugins of other developers for Kunena are installed in the same folder.

## The other plugin folders

- `system/kunena`: loads Kunena in Joomla.
- `finder/kunena`: the topics in Smart Search.
- `privacy/kunena`: the data of a user for the privacy requests of Joomla.
- `quickicon/kunena`: the Kunena button and update check on the dashboard of Joomla.
- `sampledata/kunena`: the sample data of the forum.
- `task/kunena`: the scheduled tasks of Kunena.
- `webservices/kunena`: the routes of the REST API (Kunena 8.0).

## Cache

Kunena stores its cache in the cache folder of Joomla (`/cache` and `/administrator/cache`), in the group `com_kunena`. You can
empty it at any time with **System > Maintenance > Clear Cache**: Kunena builds it again.

## Logs

Kunena writes its errors in the log folder of Joomla (by default `/administrator/logs`), in the file `kunena.php`. With the debug
mode of Joomla or of Kunena it writes more there.
