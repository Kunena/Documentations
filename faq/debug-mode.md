---
order: 10
source: https://www.kunena.org/docs/en/faq/debug-mode
---

# Debug Mode

> [!NOTE]
> Switch the site to English first, so that the error message is in English too.

When the forum shows an error, the debug mode gives a more detailed error message. Post this message on the support forum: it
makes it easier to find the cause.

1. Go to **System > Global Configuration > System** and set **Debug System** = *Yes*.

![jdebug](images/jdebug.png)

2. Go to **System > Global Configuration > Server** and set **Error Reporting** = *Maximum*.

![maxerror](images/maxerror.png)

3. Enable the debug mode of Kunena: **Enable Debug Mode** = *Yes*, in **Components > Kunena Forum > Configuration**:

   > [!K71]
   > Tab **Main Options**.

   > [!K80]
   > Tab **General**, group **Troubleshooting**.

![kdebug](images/kdebug.png)

4. Open the page again and repeat the action that gives the error. Post the error message with a description of your problem
   on the support forum.

> [!WARNING]
> When you are done, set these settings back to their defaults. The debug mode is only for finding errors: it shows details of
> your site to every visitor.

See also [Internal Server Error and Kunena](../troubleshooting/internal-server-errors-and-kunena.md) and
[Server Error](../troubleshooting/server-error.md).
