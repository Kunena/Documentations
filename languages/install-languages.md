---
order: 1
source: https://www.kunena.org/docs/en/languages/install-languages
---

# Install Languages

The **Kunena** installation package contains English only. The other languages are in a separate package, the **Kunena
language pack**, which contains every translated language, complete or not. The translations are made by volunteers on
Crowdin, see [Translating Kunena](translating-kunena.md).

## The Kunena language pack

Each release of Kunena has its own language pack. Download both files from the
[releases of Kunena on GitHub](https://github.com/Kunena/Kunena-Forum/releases): `pkg_kunena_v<version>.zip` is Kunena,
`pkg_kunena_languages_v<version>.zip` is the language pack. Always use the language pack of the same version as your
Kunena: when you upgrade Kunena, install the new language pack too.

Incomplete translations show the English text for the missing strings (the option **Use English On Missing Strings** of
the configuration is on by default). With that option off, or in debug mode, the missing strings show as language keys
such as `COM_KUNENA_THIS_IS_THE_KEY`.

## Installation

The language pack only installs the languages which are already installed in Joomla. Install your language in Joomla
first:

1. Go to ***System -> Install -> Languages***, search for your language and click **Install**.
2. Go to ***System -> Manage -> Languages***: your language is now in the list. Make it the default language of the
   site (and of the administrator) if you want.
3. Install Kunena first, then the language pack: ***System -> Install -> Extensions -> Upload Package File***, and upload
   `pkg_kunena_languages_v<version>.zip`.

The installer lists the languages it installs. If you add a language to Joomla later, install the language pack again.

Each language is installed as a separate extension, *Kunena Language - <your language>*, and the extension *Kunena
Language Pack* groups them. To remove a language, uninstall it in ***System -> Manage -> Extensions***; uninstalling the
*Kunena Language Pack* removes all of them.

## Not everything may be translated

The titles of the menu items of the forum (the menu *Kunena Menu*) are written in the language of the site when Kunena
is installed. To translate them, go to ***Menus -> Kunena Menu*** and edit each menu item. To change any other text, use
a [language override](language-overrides.md).

## Help with the translation

Many languages are not complete. If you can complete a translation, or start a language which is missing, join the
translators on Crowdin: see [Translating Kunena](translating-kunena.md).
