---
order: 1
source: https://www.kunena.org/docs/en/manual/backend/tools/diagnostics
---

# Diagnostics

***Backend -> Components -> Kunena Forum -> Tools -> Diagnostics***

Diagnostics checks the database of the forum for broken data: for example messages without a topic, topics without a
category, or attachments without a message. Such items can give pages which no longer exist, which search engines report as
errors.

> [!WARNING]
> Back up your database first. Fixing the issues removes items.

![The diagnostics of Kunena 8.0](images/tool-diagnostics.webp)

> [!K71]
> Each check shows **TEST PASSED** or **TEST FAILED** with the number of issues. For a failed test, click **FIX ISSUES** or
> **DELETE BROKEN ITEMS**.

> [!K80]
> The checks which found something are on top, under **Needs attention**. **Show items** lists what they found, **Fix** or
> **Delete broken items** repairs it.

Run it once, then from time to time. Some issues cannot be fixed automatically: then check the settings of the categories.

#### Attachments

When an attachment is removed, its file is also deleted from the server, not only its entry in the database.
