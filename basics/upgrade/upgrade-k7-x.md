---
order: 2
source: https://www.kunena.org/docs/en/basics/upgrade/upgrade-k7-x
---

# Upgrade to Kunena 7.1 or 8.0

Kunena is upgraded like any other Joomla extension: install the new package over the version you have. Read
[Upgrade](README.md) first.

1. Check the [requirements](../requirements/README.md).
2. Set up the search engine friendly URLs of Joomla ([SEO](../../faq/seo.md)).

> [!WARNING]
> Make a full backup before the upgrade. **Also keep a separate backup of the Kunena database tables and of the folder
> `media/kunena`.**

## Upgrade from Kunena 6.4 to Kunena 7.1

The installer of Kunena 7.1 accepts an upgrade from Kunena 6.4.5 or later only. Update to the latest Kunena 6.4 first.

### On Joomla 5

1. Uninstall the modules and plugins of other developers which are not made for Kunena 7.
2. Update Joomla to the latest 5.4 (Kunena 7.1 needs Joomla 5.4.12 or later).
3. Update Kunena to the latest 6.4 release.
4. Go to the Kunena dashboard and check that the site works.
5. If everything is fine, make a full backup again.
6. Install Kunena 7.1.
7. Go to the Kunena dashboard again and check that it shows no problem.
8. If you want, upgrade Joomla to 6 now (see the documentation of Joomla on [docs.joomla.org](https://docs.joomla.org/)).

### On Joomla 6

If Joomla is already on version 6, you can still upgrade: Kunena 6.4.9 and later install on Joomla 6, only as a step to
Kunena 7.

> [!NOTE]
> Kunena 6.4 is not made for Joomla 6. Use it on Joomla 6 only for the time of the upgrade to Kunena 7.

1. Uninstall the modules and plugins of other developers which are not made for Kunena 7.
2. Update Kunena to the latest 6.4 release (6.4.9 or later).
3. Go to the Kunena dashboard and check that the site works.
4. If everything is fine, make a full backup again.
5. Install Kunena 7.1.
6. Go to the Kunena dashboard again and check that it shows no problem.

## Upgrade from Kunena 7.0 to Kunena 7.1

Install the Kunena 7.1 package over Kunena 7.0, or use **System > Update > Extensions** (see [Upgrade](README.md)). Kunena 7.1
does not support PHP 8.2 and Joomla 5.3: update them first.

## Upgrade from Kunena 7.1 to Kunena 8.0

Kunena 8.0 is a release candidate: try it on a copy of your site, not on your live forum.

1. Update Joomla to 6.2.2 or later, and PHP to 8.4.1 or later.
2. Check that the other extensions which integrate with Kunena have a version for Kunena 8.0.
3. Make a full backup.
4. Install the Kunena 8.0 package over Kunena 7.1.
5. Go to the Kunena dashboard and check that it shows no problem.
6. If your forum works with Community Builder, JomSocial, EasySocial or EasyBlog, install the add-on for it, see below.

### Community Builder, JomSocial, EasySocial and EasyBlog

The plugins for these extensions are no longer in the package of Kunena 8.0: they are add-ons of the Kunena team. The update
keeps the plugin of Kunena 7.1 on a site which has the other extension, and removes it from a site which does not. After the
update, install the add-on over it: the plugin keeps its settings, and stays enabled or disabled as it was. How to get the
add-ons: [Plugins](../../manual/backend/plugins/README.md#add-ons-for-other-extensions).

The plugin for UddeIM is no longer developed, and there is no add-on for it. Kunena 8.0 has an
[inbox](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/inbox.md) of its own.

### Your template and your code

An upgraded forum keeps its template (Aurelia); Agora is the default template of a new install only. What changed in 8.0:
[Kunena 8.0 documentation](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/README.md). For your own templates and
code: [Upgrading a template to Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/upgrading-to-8.0.md)
and [Upgrading code to Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/development/upgrading-to-8.0.md).
