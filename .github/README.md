# Kunena documentation

The user documentation of [Kunena](https://github.com/Kunena/Kunena-Forum), the forum component for Joomla. It is shown on
[kunena.org](https://www.kunena.org) by the Kunena Docs component, which reads these Markdown files as they are. The
documentation of what is new in Kunena 8.0, and of its development, lives with the code in
[Kunena-Forum/docs](https://github.com/Kunena/Kunena-Forum/tree/K8.0/docs) and is shown in the same place.

## Contributing

Fix a page directly on GitHub (every page of the website has an **Edit** link), or fork the repository, make a branch and
open a pull request. Report a problem with a page as an [issue](https://github.com/Kunena/Documentations/issues/new).

## How the pages are written

- One folder per chapter (`basics`, `setup`, `faq`...). A folder's `README.md` is its own page; the other `.md` files are
  pages under it. Images go into an `images` folder next to the page.
- A page starts with front matter, then one `# Title`:

  ```markdown
  ---
  order: 3
  ---
  # Upgrade
  ```

  `order` sorts the pages of a folder; `title` and `icon` are optional.
- Kunena opens some of these pages with its **Help** buttons (`docs.kunena.org/en/<path>` in the code): do not move or delete them
  without a change there.
- Link to another page with its relative path to the `.md` file: `[Requirements](../requirements/README.md)`.
- Notes: `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]`.
- Text for one version of Kunena only: `> [!K71]` or `> [!K80]`. The website shows them as boxes, and visitors can choose
  to see only their version.
- Plain, short sentences; the names of options, buttons and menus exactly as Kunena shows them.

## Screenshots

`python tools/screenshots.py --site https://localhost/<your test site>` retakes the screenshots listed in
`tools/screenshots.json` from a test site with Kunena, as a guest. Use a site with test data only: the images are
published.
