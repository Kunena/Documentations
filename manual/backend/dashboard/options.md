---
order: 1
source: https://www.kunena.org/docs/en/manual/backend/dashboard/options
---

# Options

### ACL Kunena User Permissions

***Backend -> Components -> Kunena Forum -> Options -> (tab) Permissions***

> [!K71]
> In Kunena 7.1 the **Options** button opens the Kunena options in the Joomla configuration.

> [!K80]
> In Kunena 8.0 the **Options** button opens the Kunena configuration.

The tab **Permissions** sets which Joomla user groups may manage Kunena.

The user group **Super Users** has:

1. *Configure ACL & Options*
2. *Access Administration Interface*

The user group **Administrator** has: *Access Administration Interface*

All other user groups have **no access**.

![The permissions of the group Administrator](images/permissions.webp)

> [!WARNING]
> Do not change these settings, unless you want an administrator group only for Kunena (see
> [Admins only for Kunena](../../../faq/admins-only-for-kunena.md)).
