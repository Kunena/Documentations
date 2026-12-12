---
order: 6
source: https://www.kunena.org/docs/en/troubleshooting/permissions
---

# Permissions

Joomla and Kunena must be able to write some files and folders: the cache, the log files, the uploaded attachments and avatars, and the files of the extensions when you install or update them. If PHP cannot write there, you get errors such as *failed to open stream: Permission denied*, uploads which fail, a template whose settings or styles are not saved, or an update which stops halfway.

## Where Kunena writes

- `media/kunena/attachments`: the attachments of the messages.
- `media/kunena/avatars/users` and `media/kunena/avatars/resized`: the avatars and their resized copies.
- `media/kunena/cache`: the compiled styles (CSS) of the Kunena templates.
- `components/com_kunena/template/<template>/config/params.ini`: the settings of a Kunena template, saved from **Components > Kunena Forum > Templates**.
- the folders of Joomla: `cache`, `administrator/cache`, the temporary folder (`tmp`) and the log folder (`administrator/logs`), see **System > Global Configuration > System** and **Server**.

When you install or update Kunena, Joomla writes to the folders of the extension itself: `components/com_kunena`, `administrator/components/com_kunena`, `libraries/kunena`, `media/kunena` and `plugins`.

**System > System Information**, tab **Folder Permissions**, shows which folders of Joomla are writable.

## Who owns the files

Problems come when the user who owns the files (your FTP or SSH user) is not the user that PHP runs under (often the web server, such as `www-data` or `apache`). There are three common setups:

1. **PHP runs as the same user who owns the files** (preferred). Most shared hosts work this way (PHP-FPM, suPHP or a similar setup per account). Files `644` and folders `755` are enough.
2. **Different users, same group.** Put your user and the PHP user in one group and give that group write access: files `664`, folders `775`. Set `umask 0002` so new files get the same permissions.
3. **Different users, fix the permissions afterwards.** After you copy files to the server, change their owner and permissions so the PHP user can read and write them.

Never use `777`: anyone on the server could then change your files.

A shell script for setup 2 or 3 (change the user `joeblow` and the group `www-data` to yours, and run it in the root of your Joomla site):

```bash
#!/bin/sh
chown -R joeblow:www-data .
find . -type f -exec chmod 664 {} +
find . -type d -exec chmod 775 {} +
find . -type d -exec chmod g+s {} +
```

What it does:

1. Gives all files and folders the owner `joeblow` and the group `www-data`.
2. Gives the files `664`: read and write for the owner and the group, read for the others.
3. Gives the folders `775`: read, write and open for the owner and the group, read and open for the others.
4. Sets the *setgid* bit on the folders, so that new files and folders get the group of their folder.

Afterwards, set `configuration.php` of Joomla back to `644` (or `640`, if the web server reads it through the group), so that nobody but its owner can change it.
