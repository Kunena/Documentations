---
order: 4
source: https://www.kunena.org/docs/en/languages/translating-kunena
---

# Translating Kunena

To install the translations, see [Install Languages](install-languages.md).

## Translate on Crowdin

The **Kunena project** uses [Crowdin](https://crowdin.com/project/kunena-forum-7-1) to maintain its translations (it used
Transifex before). Crowdin is an online tool: you translate in your browser, without any technical knowledge. It also
lets you download the current translation of a file.

1. Create an account on [Crowdin](https://crowdin.com/).
2. Open the [Kunena project](https://crowdin.com/project/kunena-forum-7-1) and choose your language. If your language is
   not in the list, ask the project managers on Crowdin to add it.
3. Open a file and translate its strings, or vote for and correct the strings already translated.

The source of the translations is the English text of the Kunena repository on GitHub. Every week the new English strings
are sent to Crowdin and the translations are brought back into the repository. They are then part of the next language
pack. Translating on Crowdin is the only way to get your language into the Kunena language pack.

## Test your translation

To check your work on your own site before the next release:

- Download the translated files of your language from Crowdin.
- Copy them over the files of your language in `administrator/language/<tag>/` and `language/<tag>/` (see
  [Language Files](language-files.md) for which file goes where).
- Open the forum and the backend in your language and check the texts.

The next language pack overwrites these files.

## What is allowed in .ini files

Crowdin writes the files for you. If you edit an .ini file by hand, follow the rules of Joomla:

- One line per string: the key in upper case, `=`, the text between double quotes:

  ```ini
  COM_KUNENA_A_TEMPLATE_MANAGER_COULD_NOT_WRITABLE="Could not make the template parameter file writable"
  ```

- Never split a text over several lines. For a line break in the text, write `<br>`:

  ```ini
  COM_KUNENA_A_TEMPLATE_MANAGER_COULD_NOT_WRITABLE="Could not make the<br>template parameter file writable"
  ```

- A double quote inside the text must be escaped with a backslash: `\"`. An unescaped double quote breaks the file.
- Keep the placeholders such as `%s`, `%d` or `%1$s` and the HTML tags of the English text.
- A line which starts with `;` is a comment.
- Save the file in UTF-8 without BOM, with Unix line endings (`\n`).

> [!WARNING]
> One syntax error makes Joomla ignore the whole file: all its strings then show as language keys. To find the faulty
> file, turn on **Debug System** and **Debug Language** in ***System -> Global Configuration -> System***: the debug bar
> of Joomla lists the language files with errors.
