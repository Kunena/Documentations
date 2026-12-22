---
order: 3
source: https://www.kunena.org/docs/en/basics/installation
---

# Installation

**Kunena** is a Joomla extension. You install it like any other extension, with the installer of Joomla. The installation
takes a minute or two on most sites.

## Preparation

1. Check that your site meets the [requirements](../requirements/README.md).
2. Read the release notes of the version you install, in the
   [changelog](https://www.kunena.org/download/changelog).
3. Set up the search engine friendly URLs of Joomla ([SEO](../../faq/seo.md)).
4. Make a full backup of the site (files and database).

> [!TIP]
> Install a new version first on a copy of your site, and check it there.

### Installing or upgrading?

This page is for a site which never had Kunena. If your site already has Kunena, read [Upgrade](../upgrade/README.md): you do
not need to uninstall Kunena to upgrade it.

## Install Kunena

1. Download the Kunena package (`pkg_kunena_v<version>_<date>.zip`) from the
   [Download page](https://www.kunena.org/download) of kunena.org (the same files are on the
   [releases page on GitHub](https://github.com/Kunena/Kunena-Forum/releases)).
2. In the administration of Joomla, go to **System > Install > Extensions**.
3. Drop the file on the **Upload Package File** tab, or give its address in the **Install from URL** tab.
4. When the installation is finished, go to **Components > Kunena Forum > Dashboard**. It shows the next steps (sample
   data, menu) and any problem it found.

The package installs the component, the library, the media files and the plugins of Kunena in one step.

The steps after the installation (sample data, Kunena menu) are in [After the installation](installation-k7-x.md).

## Languages

Kunena comes in English. For another language:

1. Install the language of Joomla.
2. Install Kunena.
3. Install the Kunena language pack with the installer of Joomla.

More about the language packs: [Install Languages](../../languages/install-languages.md). Some texts may still be in English
when a translation is not complete. You can help to translate Kunena on [Crowdin](https://crowdin.com/project/kunena-forum-7-1).

## After the installation

A new forum is ready to use: guests can read, registered users can read and write. The same rights apply to a new category.
Add your own categories and change the [configuration](../../setup/configurations.md) as you need.

## Problems during the installation

- When the installer stops with a message about a version of Joomla, PHP, MySQL or MariaDB, update that software first
  (see [Requirements](../requirements/README.md)).
- Kunena writes its errors in the log folder of Joomla, by default `administrator/logs`, in the file `kunena.php`. Open it
  with a text editor.
- See also the [Troubleshooting](../../troubleshooting/README.md) section.

## Updates

Joomla tells you when a new version of Kunena is available. Go to **System > Update > Extensions**, select Kunena and click
**Update**. Then open the Kunena dashboard once. Details: [Upgrade](../upgrade/README.md).

> [!WARNING]
> Make a backup before every update.
