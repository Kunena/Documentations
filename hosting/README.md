---
order: 8
source: https://www.kunena.org/docs/en/hosting
---

# Hosting

### Chapter 7

Kunena runs inside Joomla: a host which runs a current Joomla site well can also run Kunena. This page lists what your host needs for Kunena 7.1 and 8.0. The installer of Kunena checks the versions and stops if they are too old.

## Requirements

| | Kunena 7.1 | Kunena 8.0 (beta) |
|---|---|---|
| Joomla | 5.4.12 or later, or 6 (6.0.4, 6.1.4, 6.2.2 or later) | 6.2.2 or later |
| PHP | 8.3 or later | 8.4.1 or later |
| MySQL | 8.0.16 or later | 8.0.16 or later |
| MariaDB | 10.4 or later | 10.6 or later |
| PHP extensions | dom, fileinfo, gd, json, mbstring, pcre, SimpleXML | the same |

- Kunena needs **MySQL or MariaDB**. Joomla also runs on PostgreSQL, but Kunena does not.
- Use the latest release of your versions of Joomla and PHP: the installer recommends newer versions than the minimums above.
- Kunena 6 and older are no longer supported. See [Requirements](../basics/requirements/README.md) for the details per version.

## Web server

Any web server which runs Joomla works: Apache, nginx, LiteSpeed or IIS.

- **Apache and LiteSpeed:** rename the `htaccess.txt` of Joomla to `.htaccess` and enable `mod_rewrite` to use **Use URL Rewriting** (URLs without `index.php`). The site needs `AllowOverride All` (at least `FileInfo` and `Options`), because Kunena puts an `.htaccess` in its upload folders.
- **nginx:** nginx does not read `.htaccess` files. Route the requests to Joomla and protect the upload folders of Kunena yourself, as shown below.

See [Not Found](../troubleshooting/page-not-found.md) if the forum pages give a 404 error.

### nginx

```nginx
location / {
    try_files $uri $uri/ /index.php?$args;
}

# Kunena: never run a script in the upload folders.
# Put this before the location block which passes .php files to PHP.
location ~* ^/media/kunena/(attachments|avatars)/.*\.(php[0-9]*|phtml|phar|pl|py|cgi|sh|shtml)$ {
    deny all;
}

# Kunena 8.0: the attachments of private messages are only sent through Joomla.
location ^~ /media/kunena/inbox/ {
    deny all;
}
```

If your site is in a subfolder, add the subfolder to these paths.

## PHP settings

| Setting | Advice |
|---|---|
| `memory_limit` | 256M. Resizing large images needs memory. |
| `upload_max_filesize` and `post_max_size` | At least the largest attachment or avatar you allow. The **Maximum File Size** options of Kunena cannot go above these limits. `post_max_size` must be a little larger than `upload_max_filesize`. |
| `max_execution_time` | 30 seconds or more; large uploads and the tools of the backend may need more. |
| OPcache | Enabled, for speed. See [Improving Performance](../troubleshooting/improving-performance.md). |

**System > System Information**, tab **PHP Information**, shows the settings of your server. **Components > Kunena Forum > Tools > Report Configuration** shows them together with the settings of Kunena; add this report when you ask for help.

## E-mail and scheduled tasks

- Kunena sends its e-mails (notifications of new posts, subscriptions) with the mail settings of Joomla (**System > Global Configuration > Server > Mail**). Use SMTP with an address of your own domain, so the e-mails do not end up as spam. In Kunena 8.0, **Components > Kunena Forum > Tools > Test email** sends a test message.
- The notifications wait in a queue (**Components > Kunena Forum > Mail Queue**). A scheduled task of Joomla, made when you install Kunena, sends them every 5 minutes. Other Kunena tasks remove expired bans and purge the trash. See **System > Manage > Scheduled Tasks**.
- By default Joomla runs the due tasks during the visits of the site (the *lazy scheduler*). On a quiet site, or for exact times, run them from a cron job of your host instead: `php /path/to/joomla/cli/joomla.php scheduler:run --all`, or use the web cron of the options of Scheduled Tasks.

## Files and disk space

- PHP must be able to write to the upload and cache folders of Kunena (`media/kunena/attachments`, `media/kunena/avatars`, `media/kunena/cache`) and to the cache, temporary and log folders of Joomla. See [Permissions](../troubleshooting/permissions.md).
- Attachments and avatars grow with your forum: count on enough disk space, and include `media/kunena` in your backups together with the database.

## A host for a busy forum

A forum makes many database queries and many users post at the same time. For a large forum, prefer a plan with guaranteed CPU and memory, SSD storage and PHP-FPM, over the cheapest shared hosting. See [Improving Performance](../troubleshooting/improving-performance.md) for sizes and settings.
