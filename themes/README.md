---
order: 6
source: https://www.kunena.org/docs/en/themes
---

# Templates

### Chapter 5

The way your **Kunena** forum looks is controlled by its **template**. A Kunena template is not a Joomla site template: the forum is shown inside your Joomla site template (for example Cassiopeia), and the Kunena template draws the forum itself.

## The templates that come with Kunena

| Template | Kunena 7.1 | Kunena 8.0 |
|---|---|---|
| **Agora** | not available | the default of a new install |
| **Aurelia** | the default | included; upgraded forums keep it |

Both are built on Bootstrap 5, like Joomla 5 and 6.

![The forum index in Agora, the default template of Kunena 8.0](images/agora-index.png)

- **Aurelia** is the template of Kunena 6 and 7: a classic forum layout, styled with SCSS. In Kunena 8.0 it has more options; see [New options of the Aurelia template](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/template-options.md).
- **Agora** (Kunena 8.0) is a modern look built on Aurelia: cards, a light and a dark mode, and a mobile-first layout. It has all the features of Aurelia. Its settings, tab **Colors**, add:
  - **Style**: the look of the forum (Default, Soft, Midnight, Compact, Conversation, Nordic, Tonal);
  - **Layout**: the arrangement of the pages (Default, Cards, Columns, Dense, Chat, Profile, App), which works with every style;
  - **Colour scheme**: *Colours of the site* (follows the light or dark colours of your site template), **Light** or **Dark**;
  - **Accent colour**: the colour of the links, the buttons and the marks.

Kunena also has a folder `system` with the fallback layouts which every template uses. It is not a template you can choose.

A new install of Kunena 8.0 uses Agora. An upgrade from Kunena 7 keeps the template you had (usually Aurelia). See [Agora is the default template of a new install](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/default-template.md).

## Choose a template

1. Open **Components > Kunena Forum > Templates**.
2. Select the template in the list.
3. Click **Default** in the toolbar. The column **Default** shows which template the forum uses.

The forum shows the default template to all visitors.

## Change the settings of a template

In **Components > Kunena Forum > Templates**, select the template and click **Edit**. The settings are grouped in tabs such as **Advanced**, **Features**, **Colors**, **Bbcode** and **Avatar**. Click **Save** to keep them. The button **Restore** in the edit screen sets them back to the defaults.

For your own styles, use **Edit CSS** or **Edit SCSS** in the toolbar and put your rules in `custom.scss`. This file is kept when you update Kunena. See [Edit SCSS](../manual/backend/templates/edit-scss.md).

## Change the HTML of a template

Do not change the files of the Kunena templates themselves: an update of Kunena replaces them. Make an override in your Joomla site template (`templates/<your site template>/html/com_kunena/...`) instead. The developer documentation of Kunena 8.0 explains how:

- [Template overrides](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/README.md): the order in which Kunena looks for a layout, and the overrides for one template or for all.
- [Upgrading a template to Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/upgrading-to-8.0.md): what Kunena 8.0 removed (jQuery, old scripts, layouts and settings) and what replaces it, for overrides and templates made for Kunena 7.
- [Module positions](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/templates/module-positions.md): the module positions inside the forum.

See also [Template overrides](../custom-adjustments/template-overrides.md), [Templates in the backend](../manual/backend/templates/README.md) and, if the forum looks wrong in your site template, [My Joomla site template makes a mess of Kunena](../troubleshooting/my-joomla-site-template-makes-a-mess-of-kunena.md).
