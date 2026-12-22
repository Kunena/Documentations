---
order: 12
source: https://www.kunena.org/docs/en/faq/frequently-asked-questions
---

# Frequently Asked Questions

### What version of Kunena should I use (and does it matter what version of Joomla I use)?

Use the latest stable version of Kunena: Kunena 7.1, for Joomla 5.4 and Joomla 6. Kunena 8.0 (for Joomla 6 and PHP 8.4 or later)
is a release candidate: try it on a test site first. Kunena 6.4 is supported until 31 December 2026. Download it from the
[Download page](https://www.kunena.org/download) of kunena.org, or from the [releases page](https://github.com/Kunena/Kunena-Forum/releases) on GitHub.

If you use an older version of Kunena, upgrade to the latest version, and at the same time to the latest version of Joomla,
before you ask for support.

### What do I need to know to install or upgrade Kunena?

Read the [installation guide](../basics/installation/README.md) and the [upgrade guide](../basics/upgrade/README.md). Also check
the [requirements](../basics/requirements/README.md) and the release notes of the version on the
[releases page](https://github.com/Kunena/Kunena-Forum/releases).

### What information should I include when I ask for help?

> [!TIP]
> Include your configuration report when you ask a question on the forum. An unedited configuration report gives you a much
> better chance of a quick answer.

To help us help you (especially if you report a bug or a serious problem), include your
[Kunena configuration report](configuration-report.md). Some of its information is confidential: only you and the moderators
of the forum can see it. Do not edit the report.

If your website is not reachable on the internet (or only for registered users), we cannot look at it, and we can only give
general answers. The people who help are volunteers, and not experts in everything. Describe your problem as fully as you can,
and add a screenshot or two if they show the problem.

### "Confidential information" - what does that mean?

The configuration report contains information about your site and the software it runs on: the web server (for example Apache),
the database (for example MySQL) and PHP, among other things. Others could use this information against you. The Kunena team
takes this seriously. The BBCode `[confidential]` tags of Kunena hide this information from everyone except you and the
moderators of the forum.

Removing the confidential parts from your configuration report only slows down the answer. If you still remove them, we respect
your decision, but we may then be unable to help.

The Kunena team does not answer support questions sent by private message or by e-mail: the forum is the place to get help.

If we need access to your site to find the problem, create a test account for us. In most cases a normal user account is enough.
Post its details between `[confidential]` tags, like this: `[confidential]Username Password[/confidential]`, and delete the
account when the problem is solved.

Kunena is a community project. It is free, open source software with no company behind it and no license fees. Please extend the
same courtesy to the volunteers who give their time to help you.

### JavaScript problems

#### Why can I not see the toolbar of the editor, use the quick reply or the quote, insert emoticons, or edit my profile?

These features need JavaScript. Most often another extension (a template, module, plugin or component) loads a script that
breaks the scripts of the page, or a script is blocked.

- Open the developer tools of your browser (F12), tab **Console**, and reload the page: the first error usually names the
  script that causes the problem.
- Switch temporarily to the default Joomla template (Cassiopeia) and disable the extensions you added recently, to find which one
  conflicts.
- Empty the cache of Joomla (**System > Maintenance > Clear Cache**) and of the browser.

See also [My Joomla site template makes a mess of Kunena](../troubleshooting/my-joomla-site-template-makes-a-mess-of-kunena.md).

### Kunena menu issues

#### How do I change the "default view" of the forum, for example from Recent Topics to Index?

Go to **Menus > Kunena Menu**, open the menu item **Forum** and change **Default Menu Item** (see [Menu Tips](kunena-menu.md)).

#### How do I restore my Kunena menu?

The Kunena menu is the row of tabs at the top of the forum pages. Sometimes it is missing or broken (see also
[Menu Issues](../troubleshooting/menu-issues.md)).

**The Kunena trash-burn-build technique:**

1. Trash all menus and menu items of your Kunena forum.
2. Empty the trash of the menu items.
3. Go to **Components > Kunena Forum > Tools > Menu Manager** and click **Restore Kunena Menu**.
4. Check the menu item **Forum** that Kunena creates in the menu of your home page.

#### How do I edit, hide, disable or translate menu items in Kunena (e.g. rules, help, search)?

Use the menu manager of Joomla: **Menus > Kunena Menu**, then open the menu item (see [Menu Tips](kunena-menu.md)).

#### This webpage has a redirect loop

This happens on sites with [SEO](seo.md) URLs when two menu items have the same alias but point to different pages. Sometimes the
Kunena menu is also missing or unpublished. Give each menu item a unique alias. The
[Kunena trash-burn-build technique](#how-do-i-restore-my-kunena-menu) can also solve it.

### Template and layout issues

#### How do I insert banner advertisements (e.g. Google AdSense) in Kunena?

The Kunena templates have [module positions](module-positions.md) where you can place any Joomla module, for advertising or
anything else. Think about the size: a big module takes a lot of room on the screen.

#### How do I change the colours of my template in Kunena?

- Many things can be changed in the settings of the template: **Components > Kunena Forum > Templates**, then open the template.
  Agora (Kunena 8.0) has several styles and a light and a dark theme.
- For your own CSS rules, use the file `custom.scss` of the template (see [Edit SCSS](../manual/backend/templates/edit-scss.md)). It is kept when you
  upgrade Kunena.
- To find the classes of an element of the page, use the developer tools of your browser (F12).

### General Joomla issues

#### How do I implement Search Engine Optimisation (SEO) in Joomla?

See [Search engine optimisation (SEO)](seo.md).

#### How do I register new users to my website and where should they log in?

**Kunena is not responsible for the registration or the login of your users.** These are Joomla features (which extensions
such as Community Builder, JomSocial or EasySocial may replace). If your users cannot register, check **Users > Manage > Options > Allow
User Registration**. To show the login of Joomla in the forum, enable **Enable Joomla Login** in **Components > Kunena Forum >
Plugins > Kunena - Joomla Integration**.

Kunena is also not responsible for:

- sending the confirmation e-mails when people register;
- the content of these e-mails;
- making sure that people actually use the forum;
- checking that the registration details of the users are correct, or that their e-mail address is valid.

### Building a website and managing a forum

#### Which comes first: the template or the forum?

Good planning comes first. Ask yourself what you want to achieve with your website. If you want your users to take part in your
site, and Kunena is the way to do it, the forum comes first and the rest is secondary. If the looks matter most and the forum
does not, Kunena may not fit into your plans as smoothly as you would like.

Set your priorities, plan your website, and choose the extensions you need with care. Keep a test site to try new ideas. If Kunena
is the most important part of your site, build the site around it rather than adding it at the end.

#### How do I protect my forum from spam?

Every forum gets spam, whatever its software. There is no simple cure. Some sites (for example about online games) attract more
spam than others.

There are many ways to reduce spam, but the only truly effective remedy is vigilance: watch what happens on your forum and act at
once. Some measures:

- Do not let guests post, unless you really want it (**Allow Guests to Post/Write**).
- Use a [captcha](captcha-spam-protection.md) for guests and new users.
- Use [StopForumSpam](stopforumspam.md) to block known spammers when they register, and to report the ones you ban.
- Limit what new users can do: the posts of new users can wait for approval, and new users can be kept from posting links and
  images (**Components > Kunena Forum > Configuration**, tab *Security* in Kunena 7.1, tabs *Moderation* and *Access and spam* in
  Kunena 8.0).
- Make it harder for spammers to register on your Joomla site.
