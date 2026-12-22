---
order: 20
source: https://www.kunena.org/docs/en/faq/seo
---

# SEO

### Introduction

Joomla can write its addresses in a readable form, for example `www.example.com/forum/index` in place of
`www.example.com/index.php?option=com_kunena&view=category&layout=list&Itemid=101`. These are search engine friendly (SEF)
URLs. This page shows how to use them with Kunena.

### Joomla SEO settings

Go to **System > Global Configuration**, tab **Site**, group **SEO Settings**:

- **Search Engine Friendly URLs** = *Yes*: Joomla writes readable addresses. Most items of Joomla have an **Alias**, which is the
  part of the address that names them.
- **Use URL Rewriting** = *Yes*: the addresses have no `index.php`. This needs a rewrite rule on the web server:
  - Apache: rename the file `htaccess.txt` in the root folder of Joomla to `.htaccess` (with the leading dot). Do not change
    `.htaccess` unless you understand how it works.
  - Nginx, IIS and other servers: add the rewrite rules of Joomla to the configuration of the server; see the
    [Joomla documentation](https://docs.joomla.org/Enabling_Search_Engine_Friendly_(SEF)_URLs).

If the address of the forum gives a *404 Not Found* after you set **Use URL Rewriting**, the rewrite rule is missing: set it
back to *No* until the server is ready. See also [Not Found (404)](../troubleshooting/page-not-found.md).

#### Every component needs a menu item

A component has SEF URLs only if it has a menu item. Kunena has the **Kunena Menu**, created when Kunena is installed (see
[Menu Tips](kunena-menu.md)). Its items must exist and be published, even if the menu is not shown in a module.

### Kunena settings

**Kunena** works with the SEF URLs of Joomla. Kunena has its own option, **Search Engine Friendly URLs** = *Yes* (the default),
in **Components > Kunena Forum > Configuration**:

> [!K71]
> Tab **Main Options**, group **SEO Settings**.

> [!K80]
> Tab **General**, group **Search engines and URLs**. Kunena 8.0 has more options in this group, for example the id of the
> category in its alias ([Category alias with id](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/category-alias-with-id.md)).

It only works together with the SEF URLs of Joomla.

### What Kunena does for the search engines

- The index, the categories, the topics and the lists of topics have a canonical link to their main address.
- The pages which do not belong in a search engine (the forms to post and edit, the search results, the unread topics...) have
  `noindex`.

> [!K80]
> Kunena 8.0 also gives Google the structured data of the topics and profiles, and the pages Open Graph and X card tags: see
> [Structured data and social tags](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/search-and-social-metadata.md).

Add your site to the [Google Search Console](https://search.google.com/search-console) and look at the pages which Google reports.
The URL parameters of Kunena (`start`, `limitstart`...) need no setting there: Google removed that tool in 2022.
