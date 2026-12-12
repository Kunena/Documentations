---
order: 2
source: https://www.kunena.org/docs/en/basics/requirements/requirements-k7-x
---

# Requirements K7.x

The installer of Kunena checks the versions of Joomla, PHP and the database, and stops the installation when one is too
old. Its message tells you which version is needed. For each series (8.4, 11.4, 6.1...) it has its own minimum release, so
a recent version of an older series can pass where an early release of a newer series does not.

The PHP extensions, the PHP settings, the web server and the file permissions are the same for all versions: see
[Requirements](README.md).

## Kunena 7.1

These are the requirements of Kunena 7.1.2. Kunena 7.1.0 and 7.1.1 accepted Joomla 5.4.10 and 6.2.0.

| | Minimum | Recommended |
| --- | --- | --- |
| Joomla | 5.4.12; on Joomla 6: 6.0.4, 6.1.4 or 6.2.2 | 6.2 |
| PHP | 8.3.0; in the 8.4 series 8.4.1 | 8.5 |
| MySQL | 8.0.16; in the 8.4 series 8.4.2 | 9.6 |
| MariaDB | 10.4; in the 11.4 to 13.0 series the release .2 (for example 11.4.2, 12.2.2) | 12.2.3 |

Joomla 5.0 to 5.3 and PHP 8.2 are not supported by Kunena 7.1.

## Kunena 7.0

| | Minimum | Recommended |
| --- | --- | --- |
| Joomla | 5.3.4; 5.4.10; on Joomla 6: 6.0.4, 6.1.4 or 6.2.0 | 6.2 |
| PHP | 8.2.0; in the 8.4 series 8.4.1 | 8.5 |
| MySQL | 8.0.16; in the 8.4 series 8.4.2 | 9.6 |
| MariaDB | 10.4; in the 11.4 to 12.2 series the release .2 | 12.2.2 |

Kunena 7.0 is replaced by Kunena 7.1: update to 7.1 (see [Upgrade K7.x](../upgrade/upgrade-k7-x.md)).

## Kunena 8.0

Kunena 8.0 (beta) runs on Joomla 6 only:

| | Minimum | Recommended |
| --- | --- | --- |
| Joomla | 6.2.2 | 6.2 |
| PHP | 8.4.1 | 8.5 |
| MySQL | 8.0.16; in the 8.4 series 8.4.2 | 9.6 |
| MariaDB | 10.6; in the 11.4 to 13.1 series the release .2 | 12.2.3 |

What is new in Kunena 8.0: [Kunena 8.0 documentation](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/README.md).

## Joomla site

- A Bootstrap 5 site template, such as Cassiopeia. The forum template of Kunena 7 is Aurelia; Kunena 8.0 adds Agora, the
  default template of a new install.
- All extensions which integrate with Kunena updated to a version made for Kunena 7 (or 8.0).
- No plugins or modules made for older versions of Kunena or for Fireboard.
