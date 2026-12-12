---
order: 4
source: https://www.kunena.org/docs/en/troubleshooting/internal-server-errors-and-kunena
---

# Internal Server Error and Kunena

Sometimes an error gives no useful message at all: a blank page, or a short *Internal Error* message. To find the cause, turn on the debug mode of Kunena and, if needed, the one of Joomla. Turn them off again when you are done: they slow the site down and can show details of your site to visitors.

## Enable Kunena Debug Mode

> [!K80]
> **Components > Kunena Forum > Configuration**, tab **General**, group **Troubleshooting**: **Enable Debug Mode = Yes**.

> [!K71]
> **Components > Kunena Forum > Configuration**, tab **Main Options**: **Enable Debug Mode = Yes**.

With the Kunena debug mode on, Kunena shows its error messages on the page and writes every message to its log file `kunena.php` in the log folder of Joomla (see [Server Error](server-error.md)). Search the forum of kunena.org for the error message: the problem may be known, with a solution.

Before you report an error, update to the latest release of Joomla and of Kunena: many errors are already fixed there.

## Using Joomla debug mode

When the Kunena debug mode is not enough, also turn on the debug mode of Joomla in **System > Global Configuration**:

- tab **System**: **Debug System = Yes**;
- tab **Server**: **Error Reporting = Maximum**.

Joomla then shows the full error, with the files and lines that led to it, and a debug bar at the bottom of the page. The error log of your web server may have more details. See also [Debug Mode](../faq/debug-mode.md).
