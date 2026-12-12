---
order: 8
source: https://www.kunena.org/docs/en/troubleshooting/improving-performance
---

# Improving Performance

Is your forum too slow for your taste? Or is it fast until the busiest time of the day? This page helps you tune your site and your server so that they handle the load, often without a more powerful server. Check first that your server meets the [requirements](../basics/requirements/README.md) of your version of **Kunena**.

## Why Kunena may be slow on your site

Most **Kunena** pages should load in well under a second on a good server. If your site is slower, these are the usual causes:

- many Joomla plugins on your site;
- many modules on the pages of the forum;
- integration with other components (profiles, points, activity streams);
- a complex site template;
- no caching;
- untuned web server, PHP or database settings;
- images, CSS and JavaScript which browsers do not cache;
- slow JavaScript in the browser.

### If your site is always slow

Load a page of the forum when nobody else is on the site (at night, for example). If every page is slow even then (over 1 to 2 seconds for Joomla, over 3 seconds for Kunena), your hosting plan is probably too small for a busy, dynamic site like a forum. Rough guidelines:

- **Small forums** (10,000 posts, 1,000 users): 1 to 2 GB of RAM and one CPU core guaranteed, an SSD.
- **Large forums** (100,000 to 200,000 posts, 10,000 users): 4 GB of RAM or more and two CPU cores or more guaranteed, an SSD.

The real needs depend on your content and above all on how many users are active at the same time. *Guaranteed* CPU time and memory matter: on a shared server, other sites take what is not guaranteed to you at their busy times.

### If your site is slow at peak times

If your site is fast most of the time but slows down badly when many users are online, the server runs out of CPU, memory or disk I/O. While the server can handle the load, all runs smoothly; once a resource runs out, page loads of 30 seconds or more can follow within minutes. Tuning Joomla, Kunena and the server, as below, often solves this without a bigger server.

## Optimising Joomla

Having less is faster. Many Joomla sites load modules and plugins which they do not need. All of them cost memory and CPU time on every page.

### Remove unused plugins

Review the plugins which you installed and enabled in **System > Manage > Plugins**. Every system, user and content plugin is loaded on every page. Do not disable plugins which other extensions need.

### Remove extra modules

Do not put too many modules on the forum pages. The forum needs the width of the page, and some modules display content of other components or run many database queries, which can bring your server down at peak times.

To measure a module, turn on **Debug System** in **System > Global Configuration > System** and reload the page. The debug bar at the bottom of the page shows the time, the memory and the number of database queries of the page. Reload a few times to get stable numbers, then try again without the module. If the numbers are clearly smaller without it, remove it from the forum pages. Turn **Debug System** off again when you are done.

> [!NOTE]
> Set the module assignment so that the module is hidden on **all** Kunena menu items, otherwise it appears when you open another page of the forum.

### Use caching

- **Joomla caching:** **System > Global Configuration > System > Cache**: *Conservative caching* helps modules which support it, such as the Kunena Latest module.
- **Kunena caching:** a short **Cache Time** (1 to 3 minutes) keeps *Who is online* and the statistics up to date.

  > [!K80]
  > **Components > Kunena Forum > Configuration**, tab **General**, group **Caching**.

  > [!K71]
  > The same options are on the tab **Main Options**, group **Caching Settings**.

> [!WARNING]
> Avoid the plugin **System - Page Cache** on the forum. It caches whole pages and does not work well with dynamic content such as a forum, especially when guests may post.

### Optimise the Kunena configuration

Some options of **Kunena** cost speed. Some are on by default because most sites want them. If you do not need them, change them in **Components > Kunena Forum > Configuration**:

- **Enable Debug Mode = No** (Kunena 8.0: tab **General**, group **Troubleshooting**; Kunena 7.1: tab **Main Options**). Only turn it on to find an error. The option **Enable profiler** next to it should also stay off.
- **Topics Per Page**: a smaller value makes the topic lists faster (Kunena 8.0: tab **Layout and display**, group **Lists and pages**; Kunena 7.1: tab **Frontend**, group **Look and Feel**).
- **Messages Per Page**: a smaller value makes the topics faster (same place).
- **Show Avatar on Category Index and Recent Topics = No** (Kunena 8.0: tab **Layout and display**, group **Category index**; Kunena 7.1: tab **Frontend**, group **Look and Feel**).
- **Show Who is Online = No** can help when many users are online (Kunena 8.0: tab **Statistics and who is online**, group **Who is online**; Kunena 7.1: tab **Extra**, group **Statistics Settings**).

### Prefer a simple site template

A fancy site template can make your site feel slow, even on the fastest server, when the browser needs seconds to draw the page. See also [My Joomla site template makes a mess of Kunena](my-joomla-site-template-makes-a-mess-of-kunena.md). The developer tools of your browser (the *Network* and *Performance* tabs, and *Lighthouse* in Chrome and Edge) show what makes a page slow.

## Server optimisation

Most servers come with default web server, PHP and database settings, which are not ideal for a dynamic site like Joomla. Kunena also has a lot of data in the database.

### Cache static files in the browser

Much of the load time of a page goes to images, stylesheets, scripts and fonts. Once a browser has them, it should not ask for them again on every page. On Apache with `mod_expires` enabled, add this to `.htaccess`:

```apache
<IfModule mod_expires.c>
  ExpiresActive On
  # By default cache all files for one day
  ExpiresDefault "access plus 1 day"
  # The pages and the data: never cached
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType application/json "access plus 0 seconds"
  ExpiresByType application/xml "access plus 0 seconds"
  ExpiresByType text/xml "access plus 0 seconds"
  # Feeds
  ExpiresByType application/rss+xml "access plus 5 minutes"
  ExpiresByType application/atom+xml "access plus 5 minutes"
  # Images
  ExpiresByType image/x-icon "access plus 1 week"
  ExpiresByType image/gif "access plus 1 week"
  ExpiresByType image/png "access plus 1 week"
  ExpiresByType image/jpeg "access plus 1 week"
  ExpiresByType image/webp "access plus 1 week"
  ExpiresByType image/svg+xml "access plus 1 week"
  # Fonts
  ExpiresByType font/woff2 "access plus 1 month"
  ExpiresByType font/woff "access plus 1 month"
  # CSS and JavaScript
  ExpiresByType text/css "access plus 1 day"
  ExpiresByType text/javascript "access plus 1 day"
  ExpiresByType application/javascript "access plus 1 day"
</IfModule>
```

After an update of Kunena or a change of the template settings, a browser may use the old images, CSS or JavaScript until their cache time is over. A reload with Ctrl+F5 fetches the new files at once.

On nginx, use the `expires` directive in a `location` block for the same file types.

### Web server

- **HostnameLookups Off** (Apache): the server does not ask a DNS server for the name of every visitor.
- **KeepAlive On** with a short **KeepAliveTimeout** (2 to 5 seconds): a browser loads all files of a page over one connection, but a slow visitor does not keep a server process waiting.
- **MaxRequestWorkers** (Apache 2.4, formerly *MaxClients*): the number of requests handled at the same time. Too low, and requests wait in a queue; too high, and the server runs out of memory and starts swapping, which is far worse. A starting point: the memory you give to the web server, divided by the memory of one PHP process.
- Prefer **PHP-FPM** with the Apache **event** MPM (or nginx) over `mod_php`: the PHP processes are then separate from the processes which serve the static files.

More information: [Apache performance tuning](https://httpd.apache.org/docs/2.4/misc/perf-tuning.html).

### Database (MySQL or MariaDB)

The tables of Kunena use InnoDB. The most important setting is the memory of InnoDB:

```ini
[mysqld]
# Larger than the size of your database, if you have the memory
innodb_buffer_pool_size = 1G
# 2 or 3 times MaxRequestWorkers (or the PHP-FPM processes)
max_connections = 300
max_allowed_packet = 64M
```

With a buffer pool larger than the database, the whole database stays in memory and pages need no disk access. The query cache of old MySQL versions no longer exists (removed in MySQL 8.0): do not look for it.

> [!K80]
> In Kunena 8.0, **Components > Kunena Forum > Tools > Database tables** shows the size of the Kunena tables and can optimise or analyse them.

### PHP

- **OPcache:** PHP keeps the compiled scripts in memory, which saves a lot of CPU time. It is part of PHP; make sure it is enabled (`opcache.enable=1`) with enough memory (`opcache.memory_consumption=256`) and enough files (`opcache.max_accelerated_files=20000`). **System > System Information > PHP Information** shows its settings.
- **memory_limit:** 256M is a good value for Joomla with Kunena. Resizing large images and integrations with other components need memory. If memory runs out, the page fails with a blank page or an error. The debug bar of Joomla shows how much memory a page used.
- **Use a current PHP version:** every new version of PHP is faster. Kunena 7.1 runs on PHP 8.3 and later, Kunena 8.0 on PHP 8.4 and later.
