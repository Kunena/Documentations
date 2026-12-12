---
order: 2
source: https://www.kunena.org/docs/en/manual/frontend
---

# Frontend

The frontend is the forum as visitors and users see it. Its look comes from the Kunena template: **Aurelia** in Kunena 7.1,
**Agora** (the default of a new install) or Aurelia in Kunena 8.0. Both are built with Bootstrap 5. The pages are the same in
both templates; only their look differs.

The installer creates the **Kunena Menu** with these items: *Index*, *Recent Topics*, *Unread*, *New Topic*, *No Replies*,
*My Topics*, *Profile*, *Help* and *Search*. You can add more Kunena menu items in Joomla (*Menus -> (a menu) -> New ->
Kunena Forum*).

### The main pages

- **Index** (menu item type *Category List*): the sections and categories with their number of topics and posts and the last
  post. A category with new posts since your last visit is marked. At the bottom: who is online and the forum statistics.

  ![The forum index in the Agora template of Kunena 8.0, as a guest](images/forum-index.png)

- **Category** (*Show Category*): the topics of one category, with its sub-categories, its description and header, and a
  **New Topic** button.

  ![A category with its topics](images/forum-category.png)

- **Topic** (*Show Topic*): the messages of a topic. Each message has the author's profile box (avatar, rank, posts) and
  buttons to **Reply**, **Quote**, **Thank you** and **Report**, and for the author or a moderator **Edit** and **Delete**.
  The topic has buttons to subscribe, mark as favourite and, for moderators, sticky, lock, move or merge (**Moderate**) and
  delete. A poll and the rating are shown above the first message when the category allows them.

  ![A topic, as a guest: the buttons to reply appear after logging in](images/forum-topic.png)

- **New Topic** (*Create New Topic*): the form of a new topic: category, subject, topic icon, the editor with its BBCode
  buttons, attachments, a poll (in categories which allow polls) and the subscription.
- **Recent Topics**, **Unread**, **No Replies**, **My Topics**, **Recent Posts** (menu item types *Recent Topics*, *Unread*,
  *My Topics*, *Recent Posts*): lists of topics or posts, with a time period. Moderators can select topics and delete,
  approve or move them.
- **Profile** (*User Profile*): the profile of a user with the tabs *Posts*, *Subscriptions*, *Favorites*, *Thank You*,
  for moderators *Unapproved*, *Attachment Manager* and the ban manager. **Edit** opens the tabs *User Account*,
  *Profile Information*, *Avatar Image* and *Forum Settings* (message ordering, hide e-mail, show online, default
  subscription, clear cache...).

  ![The profile of a user](images/forum-profile.png)

- **User List** (*User List*), **Search** (*Search Topics*), **Statistics** (*General Statistics*) and
  **Who Is Online**.
- **Help** (*Custom Content*): a page with your own text.

> [!K80]
> Kunena 8.0 adds pages such as the **Inbox**, **My Drafts**, the **Moderation Log**, the tabs *Following*, *Followers*,
> *Ignored users* and *Warnings* of the profile, and many new features in the topic: see
> [What is new in Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/README.md).

### Widgets

The [widgets](widgets/README.md) show posts of other sites in a message, such as a post of X.
