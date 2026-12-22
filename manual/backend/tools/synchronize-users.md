---
order: 8
source: https://www.kunena.org/docs/en/manual/backend/tools/synchronize-users
---

# Synchronize Users

***Backend -> Components -> Kunena Forum -> Tools -> Synchronize Users***

![Synchronize Users](images/tool-syncusers.webp)

Choose one or more actions and click **Sync**:

- **Add user profiles to everyone**: creates a Kunena profile for every Joomla user who has none (usually needed after a
  migration).
- **Remove user profiles from deleted users**: removes the Kunena profiles of users who no longer exist in Joomla.
- **Update user names in messages / topics**: sets the author names in the posts to the current user names.
- **Delete lifetime ban users**: deletes the users who are banned for life.

> [!WARNING]
> *Delete lifetime ban users* is not recommended: it deletes Joomla users.
