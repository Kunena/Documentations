---
order: 2
source: https://www.kunena.org/docs/en/setup/public-write-access
---

# Public Write Access

The default settings of Kunena are:

- Registered users can read and write.
- Guests can read only.

## Allow guests to post

Two settings are needed: one in the configuration, one in each category where guests may post.

1. Turn on **Allow Guests to Post/Write** in the configuration:

   > [!K71]
   > ***Components -> Kunena Forum -> Configuration -> Security -> Allow Guests to Post/Write = Yes***

   > [!K80]
   > ***Components -> Kunena Forum -> Configuration -> Access and spam -> Guests and registration -> Allow
   > Guests to Post/Write = Yes***
2. Open the category in ***Components -> Kunena Forum -> Categories***, go to the tab **Category Permissions** and add
   **Public** (or **Guest**) to both lists:
   - User Groups Allowed To Post
   - User Groups Allowed To Reply

   Hold *Ctrl* (or *Cmd* on a Mac) to select a group without losing the groups already selected. These two lists are not
   shown for a section, because nobody can post in a section.

![](images/public_access.png)

The category must also be visible to guests: its **Access Level** (or **Primary User Group**) must include them, see
[Sections & Categories](sections-categories.md).

If you allow guests to post, protect the forum against spam: set the option **Display Captcha for** (see
[Captcha](../faq/captcha-spam-protection.md)) and consider [Stop Forum Spam](../faq/stopforumspam.md).

## Moderate the posts of guests

With **Moderate Guests = Yes** the posts of guests are kept on hold until a moderator approves them.

> [!K71]
> ***Configuration -> Security -> Moderate Guests***

> [!K80]
> ***Configuration -> Moderation -> Approval of posts -> Moderate Guests***
