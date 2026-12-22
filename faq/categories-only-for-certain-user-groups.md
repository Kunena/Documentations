---
order: 5
source: https://www.kunena.org/docs/en/faq/categories-only-for-certain-user-groups
---

# Categories only for certain User Groups

#### Introduction

This tutorial shows how to create a category that only the users of one group can see.

### Step 1: Add a new user group

In the Joomla administrator, go to **Users > Groups** and click **New**.

### Step 2: Group title

- Enter a **Group Title**.
- Choose a **Group Parent**, for example *Registered*.
- Click **Save & Close**.

![The new group Players](images/group-players.webp)

The new group is in the list.

### Step 3: Add users to the group

- Go to **Users > Manage**.
- Tick the users.
- Click **Actions > Batch**.
- Select the group and **Add To Group**.
- Click **Process**.

### Step 4: Category permissions

Now set the permissions of the category (see also [Sections & Categories](../setup/sections-categories.md)). Go to
**Components > Kunena Forum > Categories** and open the category.

- Select the tab **Category Permissions**.
- **Access Control Type:** *User Groups*.
- **Primary User Group:** your new group.
- **Primary Includes Child Groups:** *No* if only this group may see the category.
- **Secondary User Group:** your new group too (the same group as the primary group switches the secondary group off).
- Click **Save & Close**.

![The access of a category with user groups](images/category-access-groups.webp)

> [!NOTE]
> Set this on every section and category which is only for this group. Administrators of the forum see every category.

> [!TIP]
> With **Access Control Type** *Access Level* you can do the same with an access level (**Users > Access Levels**) that
> contains your group.
