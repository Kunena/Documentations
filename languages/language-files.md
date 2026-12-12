---
order: 2
source: https://www.kunena.org/docs/en/languages/language-files
---

# Language Files

## Introduction

This page shows where the language files of **Kunena** are, on your site and in the
[Kunena repository on GitHub](https://github.com/Kunena/Kunena-Forum). The language files contain the texts of thousands
of language keys used by Kunena. To find where a key (or a text) is defined, search the files with a tool such as
`grep` or the search of your code editor.

Do not edit the files of Kunena to change a text: an upgrade overwrites them. Use a
[language override](language-overrides.md) instead.

The Kunena package installs English only. The other languages come with the Kunena language pack, see
[Install Languages](install-languages.md). To help with the translations, see [Translating Kunena](translating-kunena.md).

## The files of Kunena

In Kunena 7.1 and 8.0 the files are named without the language tag, as Joomla 4 and later allow: `com_kunena.ini`, not
`en-GB.com_kunena.ini`.

English (installed with Kunena):

- `administrator/components/com_kunena/language/en-GB/`: `com_kunena.ini`, `com_kunena.controllers.ini`,
  `com_kunena.install.ini`, `com_kunena.libraries.ini`, `com_kunena.models.ini`, `com_kunena.sys.ini`,
  `com_kunena.views.ini` (the backend)
- `components/com_kunena/language/en-GB/`: `com_kunena.ini`, `com_kunena.models.ini`, `com_kunena.templates.ini`,
  `com_kunena.views.ini`, `kunena_tmpl_aurelia.ini` (Kunena 8.0 also `kunena_tmpl_agora.ini`), `mod_kunenamenu.ini`,
  `mod_kunenamenu.sys.ini` (the forum)
- `plugins/<group>/<plugin>/language/en-GB/`: the files of each plugin, for example
  `plugins/kunena/joomla/language/en-GB/plg_kunena_joomla.sys.ini` or
  `plugins/system/kunena/language/en-GB/plg_system_kunena.sys.ini`

The other languages, installed by the language pack, go into the language folders of Joomla, with the same file names:

- `administrator/language/<tag>/` (the backend), for example `administrator/language/de-DE/com_kunena.ini`
- `language/<tag>/` (the forum)

The plugins of Kunena bring the files of all their languages in their own `language` folder.

## In the repository

In the Kunena repository the same files are in `src/admin/language/<tag>/`, `src/site/language/<tag>/` and
`src/plugins/<plugin>/language/<tag>/`. The English files (`en-GB`) are the source of the translations; the other
folders are updated from Crowdin.
