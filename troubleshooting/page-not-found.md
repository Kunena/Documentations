---
order: 1
source: https://www.kunena.org/docs/en/troubleshooting/page-not-found
---

# Not Found

There are a few reasons why you may get a **Not Found** (404) error. Look first at who shows the error: the web server or Joomla.

![404 Not Found](images/404-not-found.png) {.bordered}

## A plain error of the web server

If the home page of your site loads but the forum (or any other page with a search engine friendly URL) shows a plain *Not Found* page of the web server, the URL rewriting of the server is not working. Kunena uses the routing of Joomla: these settings belong to Joomla, not to Kunena.

> [!NOTE]
> The examples below are for the Apache web server. An nginx configuration is shown at the end of this section.

### URL rewriting in Joomla

In **System > Global Configuration > Site > SEO**, the option **Use URL Rewriting** removes `index.php` from the URLs. It only works when the web server rewrites the URLs:

- on Apache (or LiteSpeed) the site needs the `.htaccess` file of Joomla;
- if you cannot get rewriting to work, set **Use URL Rewriting** to **No**. The URLs then contain `index.php` (`/index.php/forum/...`) and work without `.htaccess`.

### Missing .htaccess file

Joomla ships the file as `htaccess.txt` in the root of the site: rename it to `.htaccess`. Because the name starts with a dot, it is a hidden file: you may not see it in your file manager or FTP program, and it is easy to leave it behind when you move a site.

### AllowOverride All

Apache only reads `.htaccess` when the `<Directory>` or `<VirtualHost>` of the site allows it. With `AllowOverride None` the file is ignored. Change it to `AllowOverride All` (or at least `AllowOverride FileInfo Options`) and restart Apache.

More details: [AllowOverride in the Apache documentation](https://httpd.apache.org/docs/2.4/mod/core.html#allowoverride).

### RewriteBase

Some setups (an alias, a virtual host or a user folder such as `/~name/`) have URLs which do not match the folders on the disk. Then set `RewriteBase` in `.htaccess`. The Joomla file has the line ready:

```apache
##
# Uncomment the following line if your webserver's URL
# is not directly related to physical file paths.
# Update Your Joomla! Directory (just / for root).
##

# RewriteBase /
```

Remove the `#` before `RewriteBase` and put the path of your Joomla site, for example `RewriteBase /` for a site at the root of the domain or `RewriteBase /joomla` for a site in a subfolder.

### Missing rewrite module

Some local server packages (WAMP, XAMPP and others) do not load the Apache **rewrite** module by default. Enable it in the settings of the package, or remove the `#` before these lines in `httpd.conf`:

```apache
LoadModule rewrite_module modules/mod_rewrite.so
LoadModule headers_module modules/mod_headers.so
```

Then restart Apache.

### nginx

nginx does not read `.htaccess`. Send the requests which are not a file or a folder to Joomla in the `server` block of the site:

```nginx
location / {
    try_files $uri $uri/ /index.php?$args;
}
```

See also [nginx on docs.joomla.org](https://docs.joomla.org/Special:MyLanguage/Nginx).

## A 404 page of Joomla or Kunena

If you get the error page of your Joomla site, or a Kunena page with the message *You do not have permissions to access this page.*, the rewriting works but the page was not found:

![The 404 page of Kunena for a category that does not exist](images/kunena-404.png)

- **The forum has no menu item.** Kunena needs a published menu item of the type **Kunena Forum** (the Home Page of the forum, made for you at the installation). Without it, visitors cannot reach the forum. The **Dashboard** of Kunena tells you when it is missing; its button **Install Menus** opens the **Menu Manager**, which makes the Kunena menus again. See [Menu Issues](menu-issues.md).
- **The category or topic does not exist**, was deleted, or the visitor may not read it. Kunena then answers with a 404 to hide whether it exists. Log in as an administrator, or check the access of the category in **Components > Kunena Forum > Categories**.
- **Kunena 8.0:** on a multilingual site a category of another language is not shown, and a Home Page menu item with **Categories of this forum** set does not show the other categories.
