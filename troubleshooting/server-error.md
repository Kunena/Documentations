---
order: 2
source: https://www.kunena.org/docs/en/troubleshooting/server-error
---

# Server Error

When something unexpected happens and Kunena cannot show the page, you see either the error page of Joomla (*An error has occurred*, with an error code) or a message of Kunena at the top of the forum, for example:

- *Kunena Internal Error: Please enable Kunena Debug Mode and report problem in the www.kunena.org forum.*
- *Kunena Internal Error: Please contact the site administrator to fix this issue!*

On a live site Kunena and Joomla hide the details of the error from your visitors. To see them, use one of the ways below.

## Where the error is logged

- **The Kunena log file.** Kunena writes its errors to `kunena.php` in the log folder of Joomla (by default `administrator/logs`; see **System > Global Configuration > System > Path to Log Folder**). With the Kunena debug mode on, it logs every message, not only the errors.
- **The Kunena logs.** The errors of the forum are also stored in **Components > Kunena Forum > Logs**, with the type **ERR**.
- **The error log of the web server and of PHP.** A fatal PHP error (out of memory, a missing PHP extension, a syntax error in an override) is only in these logs. Your hosting control panel usually shows them.

## See the error on the page

Log in on the frontend as an administrator: Kunena then shows you the message, the file and the line of the error. For more details, turn on the debug mode of Kunena and, if needed, the one of Joomla: see [Internal Server Error and Kunena](internal-server-errors-and-kunena.md). Turn the debug modes off again when you are done.

## Common causes

- **The versions do not match.** Kunena 7.1 needs Joomla 5.4 or 6, Kunena 8.0 needs Joomla 6.2.2 or later and PHP 8.4. Check the [requirements](../basics/requirements/README.md) and update Joomla and Kunena to their latest releases.
- **An incomplete update.** Install the Kunena package again over the existing one (it keeps your data). **Components > Kunena Forum > Tools > Diagnostics** checks the data of Kunena for problems.
- **A template or layout override** made for an older version of Kunena. Rename the folder `templates/<your Joomla template>/html/com_kunena` to test without the overrides.
- **A third-party Kunena plugin or module** made for an older version. Disable it in **System > Manage > Plugins** or **Content > Site Modules** and try again.
- **Old cached files.** Empty the cache in **System > Maintenance > Clear Cache**. In Kunena 8.0, **Components > Kunena Forum > Tools > Empty the caches** also empties the compiled template styles.
- **File permissions** which prevent Kunena from writing its cache, its uploads or its log. See [Permissions](permissions.md).

When you ask for help on the forum of kunena.org, add the report of **Components > Kunena Forum > Tools > Report Configuration** and the exact error message. See [Getting help](../basics/getting-help.md).
