---
order: 21
source: https://www.kunena.org/docs/en/faq/stopforumspam
---

# StopForumSpam

Kunena can report spammers to [StopForumSpam](https://www.stopforumspam.com/), and check new users against it. The report sends
the IP address of the spammer, so Kunena must store the IP addresses. Check that this is allowed by the privacy rules of your
country.

1. Get an API key from [StopForumSpam](https://www.stopforumspam.com/).
2. Enter it in **API key**, in **Components > Kunena Forum > Configuration**:

   > [!K71]
   > Tab **Security**, group **Stop Forum Spam Configuration**.

   > [!K80]
   > Tab **Access and spam**, group **Stop Forum Spam**.
3. Check that **IP Address Tracking** is *Yes* (the default). Without the IP address, a user cannot be reported.

**Check New User** = *Yes* (same group) checks the user name, the e-mail address and the IP address of a new user on
StopForumSpam: if they are known there, the account is not created.

#### Report a spammer

- When a moderator bans a user in the frontend, Kunena reports this user to StopForumSpam.
- > [!K80]
  > Kunena 8.0 also has **Report to StopForumSpam** in the Moderate menu of a message
  > ([Report to StopForumSpam](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/stopforumspam-report.md)).

> [!TIP]
> Report a user before you delete his spam posts permanently: Kunena can take the IP address from his posts.

#### IP Address Tracking

**IP Address Tracking** stores the IP address of the users who post in the forum. It is in **Components > Kunena Forum >
Configuration**:

> [!K71]
> Tab **Security**.

> [!K80]
> Tab **Moderation**, group **Moderators**.

Administrators see the addresses in **Components > Kunena Forum > Users** and at the posts in the frontend. Moderators see them at
the posts only if **Hide IP Addresses From Moderators** = *No* (the default is *Yes*). This option is in:

> [!K71]
> The tab **Frontend**.

> [!K80]
> The tab **Moderation**, group **Moderators**.

#### Remove stored IP addresses

Delete the IP addresses you no longer need with **Components > Kunena Forum > Tools > Cleanup IP Addresses**.
