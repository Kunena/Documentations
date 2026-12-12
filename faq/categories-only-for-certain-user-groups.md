---
order: 5
source: https://www.kunena.org/docs/en/faq/categories-only-for-certain-user-groups
---

# Categories only for certain User Groups

#### Introduction

This tutorial shows how to create a category that only the users of one group can see.

### Step 1: Add a new user group

In the Joomla administrator, go to **Users > Groups** and click **New**.

![](images/add_new_group.png)

### Step 2: Group title

- Enter a **Group Title**.
- Choose a **Group Parent**, for example *Registered*.
- Click **Save & Close**.

![](images/group_title.png)

The new group is in the list.

![](images/own_user_group.png)

### Step 3: Add users to the group

- Go to **Users > Manage**.
- Tick the users.
- Click **Actions > Batch**.

![](images/add_users_to_the_group.png)

- Select the group and **Add To Group**.
- Click **Process**.

![](images/batch_proccess.png)

### Step 4: Category permissions

Now set the permissions of the category (see also [Sections & Categories](../setup/sections-categories.md)). Go to
**Components > Kunena Forum > Categories** and open the category.

- Select the tab **Category Permissions**.
- **Access Control Type:** *Joomla User Groups*.
- **Primary User Group:** your new group.
- **Primary Includes Child Groups:** *No* if only this group may see the category.
- **Secondary User Group:** your new group too (the same group as the primary group switches the secondary group off).
- Click **Save & Close**.

![](images/category_permissions_343.png)

> [!NOTE]
> Set this on every section and category which is only for this group. Administrators of the forum see every category.

> [!TIP]
> With **Access Control Type** *Joomla Access Levels* you can do the same with an access level (**Users > Access Levels**) that
> contains your group.
