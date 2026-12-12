---
order: 2
source: https://www.kunena.org/docs/en/custom%20adjustments/template-overrides
---

# Template Overrides

A template override changes the HTML of one part of the forum without editing the files of Kunena: an upgrade of Kunena
replaces its own files, but not your overrides. The override is a copy of a layout file of Kunena in the folder
`html/com_kunena` of your Joomla template.

## Example: change the HTML of a message (Kunena 7.1 and 8.0)

The layouts of the Kunena templates Aurelia and Agora (Agora is built on Aurelia) are in
`components/com_kunena/template/aurelia/layouts/`. To change the HTML of a message:

1. Copy `components/com_kunena/template/aurelia/layouts/message/item/default.php` to
   `templates/cassiopeia/html/com_kunena/layouts/message/item/default.php` (replace `cassiopeia` with the folder of your
   Joomla site template). Create the missing folders.
2. Edit the copy: remove the HTML you do not want or add your own.
3. Save the file and reload a topic of the forum.

The same works for every file of the folders `layouts` and `pages` of a Kunena template: keep the path of the file after
the name of the Kunena template.

> [!TIP]
> With Cassiopeia, the default template of Joomla, you can put your overrides in a child template of Cassiopeia
> (***System -> Site Templates -> Cassiopeia Details and Files -> Create Child Template***).

## Where Kunena looks for a layout

Kunena uses the first file it finds:

> [!K71]
> `templates/<Joomla template>/html/com_kunena/layouts/...`, then the folders of the Kunena template and of
> the templates it is built on (`components/com_kunena/template/<Kunena template>/layouts/...`, then `aurelia`, then
> `system`).

> [!K80]
> An override can also be made for one Kunena template only, in
> `templates/<Joomla template>/html/com_kunena/<Kunena template>/layouts/...`. An override in
> `html/com_kunena/layouts/...` applies to every Kunena template and comes first. See the full search order in
> [Template overrides](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/README.md).

## After an upgrade of Kunena

An override is a copy of an older version of the layout: it does not get the fixes and new features of the new version.
After an upgrade, compare your overrides with the new layout files and apply your changes again where they differ. The
overrides made for the old templates Crypsis and Blue Eagle (Kunena 5 and older) do not work with Kunena 7.1 or 8.0.

To upgrade overrides to Kunena 8.0, read
[Upgrading a template to Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/upgrading-to-8.0.md),
which lists the layouts, helpers and strings that 8.0 removed or changed.
