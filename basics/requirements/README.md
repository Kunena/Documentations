---
order: 2
source: https://www.kunena.org/docs/en/basics/requirements
---

# Requirements

Kunena has few requirements. It runs on your local computer and on almost every web hosting provider.

| | Kunena 7.1 (stable) | Kunena 8.0 (release candidate) |
| --- | --- | --- |
| Joomla | 5.4.12 or later, or 6.0.4, 6.1.4, 6.2.2 or later | 6.2.2 or later |
| PHP | 8.3.0 or later (8.5 recommended) | 8.4.1 or later (8.5 recommended) |
| MySQL | 8.0.16 or later (9.6 recommended) | 8.0.16 or later (9.6 recommended) |
| MariaDB | 10.4 or later (12.2.3 recommended) | 10.6 or later (12.2.3 recommended) |

Kunena 7.0 is replaced by Kunena 7.1: update to 7.1 (see [Upgrade](../upgrade/README.md)). Kunena 6.4 is supported until
31 December 2026; older versions are no longer supported.

The installer checks these versions and stops the installation when one is not met. Its message tells you which version is
needed.

> [!NOTE]
> Each series (8.4, 11.4, 6.1...) has its own minimum release, so a recent release of an older series can pass where an early
> release of a newer series does not: PHP 8.4 from 8.4.1, MySQL 8.4 from 8.4.2, MariaDB 11.4 and later from the release .2 (for
> example 11.4.2 or 12.2.2). Joomla 5.0 to 5.3 and PHP 8.2 are not supported by Kunena 7.1, and Joomla 5 is not supported by
> Kunena 8.0.

## PHP extensions

The installer also checks that these PHP extensions are loaded: `dom`, `gd`, `json`, `pcre`, `SimpleXML`, `fileinfo` and
`mbstring`. Most hosting providers have them. On a minimal PHP install (some Linux distributions, some Windows setups) you
may have to install or enable them. The features which fetch other websites (embedded posts, link previews) also need
`curl` and `openssl`.

The database must be MySQL or MariaDB (Joomla database driver MySQLi or MySQL (PDO)). PostgreSQL is not supported.

## Recommended PHP settings

```ini
max_execution_time = 30      ; or more
memory_limit = 128M          ; or more, depends on the other extensions of the site
allow_url_fopen = On
upload_max_filesize = 12M    ; at least the largest attachment you allow
post_max_size = 12M          ; at least upload_max_filesize
```

## Joomla site

- A Bootstrap 5 site template, such as Cassiopeia, the default site template of Joomla 5 and 6.
- All extensions which integrate with Kunena updated to a version made for your Kunena version.
- No plugins or modules made for older versions of Kunena or for Fireboard.

## Web servers

Kunena runs on every web server which runs Joomla: Apache, Nginx, LiteSpeed, IIS. For a local test site you can use a
package with a web server, PHP and a database, for example [XAMPP](https://www.apachefriends.org/) (Windows, Linux, macOS)
or [MAMP](https://www.mamp.info/) (macOS, Windows).

### Apache

Most Apache installations have everything needed. For search engine friendly URLs Kunena, like Joomla, needs `mod_rewrite`
and the `.htaccess` file of Joomla. `mod_expires` and `mod_headers` are recommended for the caching of images, scripts and
stylesheets in the browser.

### IIS

To use search engine friendly URLs on IIS, install the [URL Rewrite](https://www.iis.net/downloads/microsoft/url-rewrite)
module and use the `web.config` file of Joomla.

## Permissions

The web server must be able to write in the folders of Joomla (for the installation and the updates), in the cache and log
folders, and in `media/kunena` (attachments and avatars).

Most hosting providers run PHP as your user account, and Kunena works without changes. The usual permissions are `644` for
files and `755` for folders.

On your own server, or on a local site, you may have to adjust the permissions so that both your user and the web server can
change the files:

1. On a local site, let the web server run as your user.
2. Or give the group of the web server write access. Replace `www-data` by the group of your web server (`www-data`,
   `apache`, `nobody`...) and run this in the root folder of Joomla:

```bash
chgrp -R www-data .
find . -type f -exec chmod 664 {} +
find . -type d -exec chmod 775 {} +
find . -type d -exec chmod g+s {} +
umask 0002
```
