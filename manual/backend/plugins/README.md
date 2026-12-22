---
order: 6
source: https://www.kunena.org/docs/en/manual/backend/plugins
---

# Plugins

***Backend -> Components -> Kunena Forum -> Plugins***

This view lists the plugins of Kunena (the group *kunena* and the other plugins with *kunena* in their name). Enable or
disable them here; click a name to open the settings of the plugin. The same plugins are also in
***System -> Manage -> Plugins*** of Joomla.

The integration plugins connect Kunena to Joomla and to other extensions. They provide the access control, the login, the
avatars, the profiles, the private messages and the activity stream. Enable the plugin of an extension only if that
extension is installed.

### Plugins in the package of Kunena

| Plugin | Page |
| --- | --- |
| Kunena - Joomla Integration | [Joomla Integration](joomla-integration.md) |
| Kunena - Kunena Integration | [Kunena Integration](kunena-integration.md) |
| Kunena - Gravatar Integration | [Gravatar Integration](gravatar-integration.md) |
| Kunena - Finder Integration | Keeps the Smart Search index up to date when posts change (with the plugin *Smart Search - Kunena Forum*) |

> [!K80]
> Kunena 8.0 adds the plugins *Kunena - Inbox* ([Inbox](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/inbox.md)), *Kunena - Reports in a category*
> ([Reports](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/reports.md)), *Kunena - Location of the IP address* ([GeoIP](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/geoip.md)) and
> *Kunena - ACL (Permission by Rank)* ([Access by rank](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/category-access-rank.md)).

### Add-ons for other extensions

These plugins are in the package of Kunena 7.1. Since Kunena 8.0 each of them is an add-on of the Kunena team, which you install
only when you use that extension:

| Plugin | Page |
| --- | --- |
| Kunena - Community Builder Integration | [Community Builder Integration](community-builder-integration.md) |
| Kunena - JomSocial Integration | [JomSocial Integration](jomsocial-integration.md) |
| Kunena - EasySocial Integration | [EasySocial Integration](easysocial-integration.md) |
| Kunena - Easyblog Integration | [EasyBlog Integration](easyblog-integration.md) |

> [!K80]
> To install an add-on, click **Install** in the toolbar of **Components > Kunena Forum > Plugins**: it lists the extensions of
> kunena.org for your version
> ([Install extensions](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/install-extensions.md)). Or download it from the
> [download page](https://www.kunena.org/download) and install it with **System > Install > Extensions**. Then enable the plugin.
>
> On a forum updated from Kunena 7.1, install the add-on over the old plugin: it keeps its settings.

### Plugins which no longer exist

- **UddeIM**: Kunena 7.1 still has the plugin *Kunena - UddeIM Integration*, with one option (**Enable Private Messages**). It is
  no longer developed, and there is no version of it for Kunena 8.0: use the inbox of Kunena 8.0 instead.
- **AlphaUserPoints**: removed.
