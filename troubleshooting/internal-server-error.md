---
order: 3
source: https://www.kunena.org/docs/en/troubleshooting/internal-server-error
---

# Internal Server Error

> The server encountered an internal error or misconfiguration and was unable to complete your request.
>
> Please contact the server administrator at webmaster@localhost to inform them of the time this error occurred, and the actions you performed just before this error.
>
> More information about this error may be available in the server error log.

This error page of the web server (HTTP 500) means that the server or PHP stopped the request before Joomla could show a page. It can be caused by:

- an error in the configuration of the server (`httpd.conf`) or in `.htaccess`;
- a fatal PHP error (out of memory, a missing PHP extension, a PHP version which is too old);
- a security module of the server such as ModSecurity.

The cause is written in the **error log of the web server** (and the PHP error log, if it is a separate file). Look there first: your hosting control panel usually shows the latest errors. For errors which Joomla or Kunena still catch, see [Server Error](server-error.md) and [Internal Server Error and Kunena](internal-server-errors-and-kunena.md).

## Check the PHP version and settings

In Joomla, **System > System Information**, tab **PHP Information**, shows the PHP version, its settings and the loaded extensions. Compare them with the [requirements](../basics/requirements/README.md): Kunena 7.1 needs PHP 8.3 or later, Kunena 8.0 needs PHP 8.4 or later.

If you cannot log in to the administrator, create a temporary file `info.php` in the root of your Joomla site with this code, open `https://example.com/info.php` in your browser, and **delete the file right afterwards**: it shows details of your server to anyone.

```php
<?php phpinfo();
```

## .htaccess

A line in `.htaccess` which the server does not allow (for example `Options +FollowSymLinks` on some shared hosts, or a directive of a module which is not loaded) gives a 500 error on every page. To test, rename `.htaccess` and set **Use URL Rewriting** to **No** in **System > Global Configuration > Site**. Then start again from the `htaccess.txt` of your Joomla version and add your own changes one at a time. Joomla's file explains which lines to comment out when a host does not allow them.

If only the attachments or the avatars fail with a 500 error, look at the `.htaccess` in the upload folders of Kunena (`media/kunena/attachments`, `media/kunena/avatars/users`, `media/kunena/avatars/resized`). It contains `Options -Indexes`: when the error log says `Options not allowed here`, ask your host to allow `AllowOverride Options` for the site. Do not delete these files: they stop uploaded scripts from running.

## Memory and time limits

Large pages, image resizing and big uploads need memory and time. If the log shows *Allowed memory size exhausted* or *Maximum execution time exceeded*, raise `memory_limit` (256M is a good start) and `max_execution_time` in `php.ini`, or ask your host to do it.

## ModSecurity

Some hosts use ModSecurity rules which block a request when it looks like an attack. A forum post that contains code, SQL or some words can trigger them: posting then gives a 500 or a 403 error. The server error log names the rule. Ask your host to disable that rule for your site. See also [403 Forbidden](forbidden.md).

## ThreadStackSize on Windows

On Apache for Windows, the default stack of a thread is small. Some PHP code, such as complex regular expressions on long texts, can then crash the process: you get a 500 error or a reset connection. Add this to the end of `httpd.conf`:

```apache
<IfModule mpm_winnt_module>
  ThreadStackSize 8388608
</IfModule>
```

Then restart Apache.
