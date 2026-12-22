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

### Step 2: Group title

- Enter a **Group Title**, for example *Kunena Admins*.
- Choose a **Group Parent**, for example *Registered*.
- Click **Save & Close**.

![The new group Kunena Admins](images/group-kunena-admins.webp)

The new group is in the list.

### Step 3: Access level (optional)

- Go to **Users > Access Levels**.
- Open **Special**.
- Tick **Kunena Admins** and save.

### Step 4: Add users to the group

- Go to **Users > Manage**.
- Tick the users.
- Click **Actions > Batch**.
- Select the group **Kunena Admins** and **Add To Group**.
- Click **Process**.

### Step 5: Permissions of the group in Joomla

Go to **System > Global Configuration**, tab **Permissions**, and open **Kunena Admins**:

- Site Login: **Allowed**
- Administrator Login: **Allowed**
- Offline Access: **Allowed** (only if they must reach the site when it is offline)
- Click **Save & Close**.

### Step 6: Permissions of the group in Kunena

Go to **Components > Kunena Forum > Configuration**, tab **Permissions**, and open **Kunena Admins**:

- Access Administration Interface: **Allowed**
- Click **Save & Close**.

![The permissions of Kunena for the group Kunena Admins](images/permissions-kunena-admins.webp)

> [!K71]
> In Kunena 7.1 the Configuration of Kunena is the Options page of the component in Joomla, so the Permissions tab is there.

> [!K80]
> In Kunena 8.0 the Configuration page of Kunena has its own Permissions tab; only users who may change the permissions
> (Configure ACL & Options) see it.

### Finished

The Kunena Admins now log in to the backend and see Kunena, but not the other parts of Joomla. The right *Access
Administration Interface* of Kunena also makes them administrators of the forum in the frontend.

> [!WARNING]
> Kunena has no user management of its own: Kunena users and Joomla users are the same. If such an admin deletes a Kunena
> user, the Joomla user is deleted too.
