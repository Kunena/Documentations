---
order: 7
source: https://www.kunena.org/docs/en/faq/ckeditor-configuration
---

# CKEditor configuration

The editor of Kunena is CKEditor: CKEditor 4 in Kunena 7.1, CKEditor 5 in Kunena 8.0. The editor is a project of its own; for
questions about it, search its documentation first. Here are some settings that directly affect Kunena.

### Hide buttons of the editor

In **Components > Kunena Forum > Templates**, open your template: the settings of the editor are in the tab **Bbcode**. There
each button has its own setting, for example **Show Bold button** = *No* hides the button Bold. This works in Kunena 7.1 and 8.0.

### Kunena 8.0: CKEditor 5

Kunena 8.0 has no custom configuration file and no skins for the editor any more. CKEditor 5 takes its colours from the Kunena
template; Agora follows its light and dark theme. The settings for the skin and for the prefix of a custom configuration file
were removed. See [CKEditor 5](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/ckeditor5.md).

### Kunena 7.1: CKEditor 4

The rest of this page is only for Kunena 7.1. See the [CKEditor 4 documentation](https://ckeditor.com/docs/ckeditor4/latest/).

#### Create your own configuration file

The configuration file of the editor is `media/kunena/core/js/ckeditor_config.js`. You can change it, for example to remove
buttons or to add languages. An upgrade of Kunena overwrites this file, so make a copy with a prefix, for example
`customckeditor_config.js`, and change the copy.

Then go to **Components > Kunena Forum > Templates**, open your template, tab **Bbcode**, and enter the prefix (`custom`) in
**Set the name of the prefix to load a custom config file for CKeditor**. Empty the Joomla cache and the browser cache: the
editor now uses your file.

![](images/prefix.png)

#### Use a different look (skins)

Download a skin of CKEditor 4, unzip it, and copy its folder to `media/kunena/core/js/skins/`.

Then go to **Components > Kunena Forum > Templates**, open your template, tab **Bbcode**, and enter the name of the skin in
**Set the name of the skin which needs to be used with CKeditor.** Empty the Joomla cache and the browser cache: the editor now
uses the new skin.

![](images/skin.png)

**Sources:** most of these procedures come from the [CKEditor 4 documentation](https://ckeditor.com/docs/ckeditor4/latest/)
and were adapted for Kunena. All credit goes to their authors.
