---
order: 9
source: https://www.kunena.org/docs/en/troubleshooting/my-joomla-site-template-makes-a-mess-of-kunena
---

# My Joomla site template makes a mess of Kunena

## Introduction

There are thousands of Joomla site templates, and their developers build them in different ways. **Kunena** shows the forum inside your site template, so the styles of both meet on the same page. Most questions about a forum that "looks broken" come from this meeting: a style of the site template changes the forum, or the forum needs something the site template does not load.

**Kunena** is tested with **Cassiopeia**, the default site template of Joomla 5 and 6. Its templates (**Agora** and **Aurelia** in Kunena 8.0, **Aurelia** in Kunena 7.1) use Bootstrap 5, like Joomla itself. A site template that is built on Bootstrap 5 and follows the Joomla standards usually works well with them. See [Templates](../themes/README.md).

### Your Joomla site template is the most important thing to you

If your site template matters most to you and the forum does not look right in it, contact the developer of your site template. Explain the problem and ask for help: a good template developer supports this, especially for a template you bought. Before you buy a template, ask whether it works with **Kunena**.

### Your forum is the most important thing to you

Then choose a site template that works well with **Kunena**, or fix the problems of your site template so that both work together. If you find a problem with Cassiopeia, report it to the Kunena team: we fix those.

## How to fix your problems

Most problems are fixed quickly with a little knowledge of CSS.

1. **Test with Cassiopeia.** Make Cassiopeia the default site template for a moment (or assign it to the forum menu items only). If the forum looks right there, the cause is in your site template.
2. **Look for overrides.** Remove the overrides of Kunena in your site template for a test: rename the folder `templates/<your site template>/html/com_kunena`. Overrides made for an older version of Kunena often break the layout. See [Template overrides](../custom-adjustments/template-overrides.md).
3. **Find the style that causes it.** Use the developer tools of your browser (press F12, then right-click the broken part and choose *Inspect*). They show which CSS rule of which file changes the element.
4. **Add your own CSS.** Put your corrections in the custom style sheet of the Kunena template (**Components > Kunena Forum > Templates**, select the template, **Edit CSS** or **Edit SCSS**, file `custom.scss` in Agora and Aurelia). It is kept when you update Kunena.
5. **Agora and dark site templates.** With the **Colour scheme** option *Colours of the site* (tab **Colors** of the template settings), Agora follows the light or dark colours of your site template. If your site template is dark but Agora stays light (or the other way around), set the scheme to **Light** or **Dark**.

When you ask for help on the forum of kunena.org, give the URL of your forum and a screenshot of the problem: every site is different, and others can help you much faster when they can see it. See [Getting help](../basics/getting-help.md) and the [Frequently asked questions](../faq/frequently-asked-questions.md).
