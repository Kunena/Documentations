---
order: 5
source: https://www.kunena.org/docs/en/troubleshooting/forbidden
---

# 403 Forbidden

A **403 Forbidden** error means that a page exists but may not be shown. Look first at who refuses it: the web server or Kunena.

## A plain error of the web server

A short *Forbidden: You don't have permission to access this resource* page comes from the web server, before Joomla runs.

- **File permissions.** The web server cannot read the file or the folder. Folders usually need `755` and files `644`. See [Permissions](permissions.md).
- **A folder without an index file.** Joomla's `.htaccess` has `Options -Indexes`, so the server refuses to list the content of a folder. Kunena's upload folders (`media/kunena/attachments`, `media/kunena/avatars/users`, `media/kunena/avatars/resized`) have their own `.htaccess` which does the same. This is wanted: open the forum through its menu item, not a folder.
- **A blocked script in an upload folder.** The `.htaccess` of these upload folders refuses every script file (`.php`, `.phtml`, `.phar`, `.pl`, `.py`, `.cgi`, `.sh` and others), so an uploaded script can never run. This is a protection: do not remove it.
- **The exploit rules of Joomla.** Joomla's `.htaccess` refuses URLs whose query contains `base64_encode(`, `GLOBALS=` or `_REQUEST=`. A normal forum link never does.
- **ModSecurity or a firewall of the host.** A rule of the server blocks a request which looks like an attack. In a forum this often happens when you post or edit a message which contains code, SQL, a script tag or a long URL: saving the message gives a 403 (or a 500) error. The error log of the server names the rule (for example `ModSecurity: Access denied ... [id "949110"]`). Ask your host to disable that rule for your site, or for the URLs of the forum.
- **A blocked IP address or country** in the firewall of the host or a security extension of Joomla.

If the server's error log says `Options not allowed here`, the server does not allow `Options` in `.htaccess`: the result is a 500 error, see [Internal Server Error](internal-server-error.md).

## A message of Kunena

When Kunena itself refuses a page, it shows the page of the forum with a message such as *You do not have permissions to access this page.* The usual causes:

- **The user may not see the category.** Check the access of the category in **Components > Kunena Forum > Categories**, tab **Category Permissions** of the category, and the user groups of the user.
- **The visitor is not logged in.** Some pages (the profile settings, the subscriptions, a new topic in a category where guests may not post) need a login.
- **The user is banned** from the forum.
- **An expired form.** *You have entered information to an obsolete form from another session.* The session ended while the form was open, or the form was sent twice. Reload the page and send it again. If it happens often, raise **Session Lifetime** in **System > Global Configuration > System**.

For a 404 error of Kunena (a category or topic which does not exist or which the user may not read), see [Not Found](page-not-found.md).
