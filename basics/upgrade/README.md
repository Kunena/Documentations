---
order: 4
source: https://www.kunena.org/docs/en/basics/upgrade
---

# Upgrade

An upgrade of **Kunena** is installed like a new installation, with the installer of Joomla, over the version you have. You
do not need to uninstall Kunena first: uninstalling Kunena 7 or later deletes the forum (see
[Uninstall Kunena](../uninstall-kunena/README.md)).

## Preparation

1. Check that your site meets the [requirements](../requirements/README.md) of the new version.
2. Read the release notes of the new version in the
   [changelog](https://www.kunena.org/download/changelog).
3. Make a full backup of the site (files and database).
4. Test the upgrade on a copy of your site first.

> [!K80]
> In Kunena 8.0, **Components > Kunena Forum > Tools > Before you update** checks the site before an update: the requirements,
> the database, what an update can break (template overrides, own templates, plugins outside the package) and whether there is a
> recent backup (of Akeeba Backup).

## What an upgrade keeps

The upgrade keeps the configuration, the categories, the moderators, the users, the topics, the messages and the attachments.
It may change the structure of the database tables.

Files of Kunena which you changed yourself are replaced by the new version: your changes are lost. Files which you added
yourself stay. Put your changes in [template overrides](../../custom-adjustments/template-overrides.md) instead.

## Check your Joomla site

Most sites have other extensions next to Kunena. Old extensions which were not updated for a long time can conflict with a new
version of Kunena. Before you upgrade:

1. Update Joomla to the latest version of its series.
2. Update the other extensions, above all those which integrate with Kunena (Community Builder, EasySocial, JomSocial...).
   For Kunena 8.0 the plugins which connect Kunena to them are add-ons: see
   [Upgrade to Kunena 8.0](upgrade-k7-x.md#upgrade-from-kunena-71-to-kunena-80).
3. Use a site template made for your version of Joomla (Bootstrap 5, such as Cassiopeia). If in doubt, ask the author of the
   template.
4. If you use a third-party SEF extension and see problems after the upgrade, disable it to find out whether it is the cause.
   The Kunena team does not support third-party SEF extensions.

## From which version can I upgrade?

The installer of Kunena 7.1 and 8.0 accepts an upgrade from Kunena 6.4.5 or later only. It stops with a message for an older
version.

| You have | Upgrade path |
| --- | --- |
| Kunena 7.0 or 7.1 | Install the latest Kunena 7.1. |
| Kunena 6.4.5 or later | Install Kunena 7.1: see [Upgrade to Kunena 7.1 or 8.0](upgrade-k7-x.md). |
| Kunena 6.0 to 6.4.4 | First update to the latest Kunena 6.4, then to Kunena 7.1. |
| Kunena 5.1 or 5.2 (Joomla 3) | Import the forum into a new site with Kunena 8.0: see [Migration](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/migration/README.md). Or first upgrade to Joomla 4 or 5 and Kunena 6.4, then to Kunena 7.1. |
| Kunena 5.0 or older, FireBoard | Most versions can be imported too: see [Migration](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/migration/README.md#from-an-old-kunena). Or first upgrade to Kunena 5.2 on Joomla 3 (through [Kunena 4.0.12](https://github.com/Kunena/Kunena-Forum/releases/tag/4.0.12) for Kunena 3.0 and older). |

To move another forum (phpBB, SMF, MyBB, vBulletin, bbPress...) to Kunena, see [Migration](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/migration/README.md).

Kunena 8.0 (release candidate) needs Joomla 6.2.2 or later: update Joomla first, then Kunena.

## Upgrading

### Method 1: Install the package

1. Download the Kunena package from the [Download page](https://www.kunena.org/download) of kunena.org (or the
   [releases page on GitHub](https://github.com/Kunena/Kunena-Forum/releases)).
2. Install it with **System > Install > Extensions**, over the version you have.
3. If you use a Kunena language pack, install its new version too.
4. Go to **Components > Kunena Forum > Dashboard** and check that it shows no problem.

### Method 2: Update from Joomla

Joomla shows when a new version of Kunena is available.

1. Go to **System > Update > Extensions**.
2. Select Kunena and, if you have it, the Kunena language pack.
3. Click **Update**.
4. Go to **Components > Kunena Forum > Dashboard** and check that it shows no problem.

> [!WARNING]
> Make a backup before every update. If the update stops halfway, restore the backup and install the package by hand
> (method 1).
