---
order: 2
source: https://www.kunena.org/docs/en/faq/announcements2
---

# Announcements

Kunena can show an announcement at the top of the forum, for example the latest news or something important that every user
should see. Announcements support BBCode and emoticons.

There are two ways to do this:

1. **The announcements of Kunena.** The option **Show Announcement** must be *Yes* (the default):

   > [!K71]
   > **Components > Kunena Forum > Configuration > Frontend > Look and Feel**

   > [!K80]
   > **Components > Kunena Forum > Configuration > Layout and display > Category index**

   Administrators and global moderators manage the announcements in the frontend: add, edit, publish, unpublish and delete
   them. The newest published announcement is shown at the top; click it to see all of them.

   > [!K80]
   > In Kunena 8.0 an administrator can choose which announcement is shown by default, with the star in the list
   > ([Choose the default announcement](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/default-announcement.md)).
2. **A module.** Put any Joomla module (text, images, HTML, advertising...) in the [module position](module-positions.md)
   `kunena_announcement`.

### Add an announcement

#### Step 1

1. Open the user menu at the top of the forum and click **Announcements**.
2. Click **Add New**.

![](images/announcement_g332.png)

#### Step 2

1. Enter the **Title**.
2. Enter the **Short Text**.
3. Enter the **Long Text** (optional).
4. Enter the **Publish Date** and the **Unpublish Date** (optional).
5. **Show Date** (optional).
6. **Publish**: *Yes*.
7. Click **Save**.

![](images/add_new_8h77.png)

The announcement is published and its short text is shown at the top of the forum. **Read More...** shows the short and the
long text.

![](images/announcement_bc434.png)

---

### Edit an announcement

Click the announcement (or **Announcements** in the user menu) to open the list. Each announcement has these actions:

1. Publish / Unpublish
2. Edit
3. Delete

![](images/edit_announcement_77.png)
