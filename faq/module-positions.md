---
order: 16
source: https://www.kunena.org/docs/en/faq/module-positions
---

# Module Positions

### Kunena module positions

Kunena has its own module positions, for example `kunena_top`, `kunena_announcement`, `kunena_index_top` and `kunena_bottom`.
To place a module in one of them, open the module in **Content > Site Modules**, type the name of the position in **Position**
and press Enter (the positions of Kunena are not in the list of the Joomla template), then assign the module to the menu items
of the forum.

Most positions are only shown when **Display modules** is *Yes* in the settings of the Kunena template (**Components > Kunena
Forum > Templates**, open the template), the default.

The list of every position of Aurelia and Agora, and where it is shown:
[Module positions](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/module-positions.md). The positions are the
same in Kunena 7.1 (Aurelia).

### See the positions on the page

##### Step 1

Go to **System > Site Templates** (or **Site Template Styles**), click **Options** and set **Preview Module Positions** =
*Enabled*.

##### Step 2

Open a page of the forum and add `?tp=1` to its address (`&tp=1` if the address already has a `?`), then press Enter. The page
shows the module positions of your Joomla template and of Kunena.

![](images/module_positions.png)

> [!NOTE]
> Set **Preview Module Positions** back to *Disabled* afterwards.
