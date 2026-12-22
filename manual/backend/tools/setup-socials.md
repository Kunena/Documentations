---
order: 9
---

# Setup Socials

***Backend -> Components -> Kunena Forum -> Tools -> Setup Socials***

The social networks which users fill in on their profile are stored in one column (`socials`) of the table of the Kunena users.
An upgrade from an older version creates this column and moves the values into it.

You only need this tool when that step of the upgrade failed. The page shows the state:

- *Socials column are present*: all is well, there is nothing to do.
- *Socials column isn't present*: click **Launch Setup Socials**. Kunena creates the column and imports the values of the users.

> [!WARNING]
> Back up your database first.
