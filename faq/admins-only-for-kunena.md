---
order: 1
source: https://www.kunena.org/docs/en/faq/admins-only-for-kunena
---

# Admins only for Kunena

This tutorial shows how to create administrators who manage Kunena in the backend, without access to the rest of Joomla.

> [!WARNING]
> Make a backup of the database first. Joomla has no reset button for wrong permissions.

### Step 1: Add a new user group

In the Joomla administrator, go to **Users > Groups** and click **New**.

![](images/new_group_g5.png)

### Step 2: Group title

- Enter a **Group Title**, for example *Kunena Admins*.
- Choose a **Group Parent**, for example *Registered*.
- Click **Save & Close**.

![](images/group_title_66.png)

The new group is in the list.

![](images/kunena_admin.png)

### Step 3: Access level (optional)

- Go to **Users > Access Levels**.
- Open **Special**.
- Tick **Kunena Admins** and save.

![](images/access_levels.png)

![](images/viewing_access.png)

### Step 4: Add users to the group

- Go to **Users > Manage**.
- Tick the users.
- Click **Actions > Batch**.

![](images/add_users_to_the_group_22.png)

- Select the group **Kunena Admins** and **Add To Group**.
- Click **Process**.

![](images/add_656.png)

### Step 5: Permissions of the group in Joomla

Go to **System > Global Configuration**, tab **Permissions**, and open **Kunena Admins**:

- Site Login: **Allowed**
- Administrator Login: **Allowed**
- Offline Access: **Allowed** (only if they must reach the site when it is offline)
- Click **Save & Close**.

![](images/permissions_settings_33.png)

### Step 6: Permissions of the group in Kunena

Go to **Components > Kunena Forum > Configuration**, tab **Permissions**, and open **Kunena Admins**:

- Access Administration Interface: **Allowed**
- Click **Save & Close**.

![](images/admin_access_3.png)

> [!K71]
> In Kunena 7.1 the Configuration of Kunena is the Options page of the component in Joomla, so the Permissions tab is there.

> [!K80]
> In Kunena 8.0 the Configuration page of Kunena has its own Permissions tab; only users who may change the permissions
> (Configure ACL & Options) see it.

### Finished

The Kunena Admins now log in to the backend and see Kunena, but not the other parts of Joomla. The right *Access
Administration Interface* of Kunena also makes them administrators of the forum in the frontend.

![](images/backend_control_panel.png)

> [!WARNING]
> Kunena has no user management of its own: Kunena users and Joomla users are the same. If such an admin deletes a Kunena
> user, he deletes the Joomla user too.
