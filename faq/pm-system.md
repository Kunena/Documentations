---
order: 17
source: https://www.kunena.org/docs/en/faq/pm-system
---

# PM System

### Private part of a reply

Kunena can add a private text to a reply. It was developed in 2014 for the forum of RocketTheme, when they moved from phpBB to
Kunena. It is not a full private message system like uddeIM: it only lets you send someone a private note during a forum
discussion.

The option is **Enable private message** in **Components > Kunena Forum > Configuration**:

> [!K71]
> Tab **Users**.

> [!K80]
> Tab **Community**, group **Favorites, bookmarks and messages**.

When it is *Yes*, the editor of a logged-in user has a second tab, **Private message**, next to **Message**.

#### How to write a private note and who gets it

Click **Reply** directly below the post of the user who must get the private note.

![reply_to_horsti](images/reply_to_horsti.png)

Write your post for everyone in the tab **Message**.

![readable_for_all](images/readable_for_all.png)

Write the private text in the tab **Private message** (here, for the user horsti).

![private_message](images/private_message.png)

The result: the text outlined in red can only be read by the user you replied to and by the moderators.

![private_message_result](images/private_message_result.png)

### Real private messages

> [!K80]
> **Kunena 8.0** has an inbox for private messages and notifications, with the plugin **Kunena - Inbox**. See
> [Inbox](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/inbox.md).

> [!K71]
> **Kunena 7.1** has no private message system of its own. Use an integration such as uddeIM, Community Builder or JomSocial
> (**Components > Kunena Forum > Plugins**).
