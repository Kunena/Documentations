---
order: 22
source: https://www.kunena.org/docs/en/faq/template-overrides
---

# Template Overrides

A template override changes a layout of Kunena without changing the files of Kunena, so it survives an upgrade. Put a copy of
the layout in the `html/com_kunena` folder of your Joomla template and change the copy.

#### Kunena 7.1 and 8.0

Example: add HTML to a message.

1. Copy `components/com_kunena/template/aurelia/layouts/message/item/default.php` to
   `templates/cassiopeia/html/com_kunena/layouts/message/item/default.php` (replace `cassiopeia` by the folder of your Joomla
   template).
2. Edit the copy.
3. Remove the HTML you do not want, or add your own.
4. Save the file.

An override in `html/com_kunena/layouts/...` applies to every Kunena template. In Kunena 8.0 you can also make an override for
one Kunena template only, in `html/com_kunena/<Kunena template>/layouts/...`, for example
`html/com_kunena/agora/layouts/message/item/default.php`. Agora is built on Aurelia: it uses the layouts of Aurelia it does not
have itself.

The order in which Kunena 8.0 looks for a layout, and the changes of the layouts in Kunena 8.0:
[Template overrides](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/README.md) and
[Upgrading a template to Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/upgrading-to-8.0.md).

> [!WARNING]
> After an upgrade of Kunena, compare your overrides with the new layouts: an override keeps the old code, and a layout which
> changed may need the same change in your copy.

#### Older versions

Kunena 4 (Blue Eagle, `html/com_kunena/topic/...`) and Kunena 5 and 6 (Crypsis, Protostar) are no longer supported. Their
overrides do not work in Kunena 7.1 and 8.0: make them again from the layouts of Aurelia.

See also [Template Overrides](../custom-adjustments/template-overrides.md) in the chapter Custom Adjustments.
