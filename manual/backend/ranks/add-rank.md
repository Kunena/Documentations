---
order: 1
source: https://www.kunena.org/docs/en/manual/backend/ranks/add-rank
---

# Add Rank

### Add a new Rank and Rank image

The rank images are in the folder `media/kunena/ranks` of the site. The Ranks view has no upload: copy a new image into that
folder with FTP or the file manager of your host.

#### Rank for Registered Users

##### Step 1

1. Create a rank image with an image editing program
2. Copy it into `media/kunena/ranks`
3. Go to ***Backend -> Components -> Kunena Forum -> Ranks***
4. Click **New Rank**

##### Step 2

1. Enter a **Rank Title**
2. Select your **Rank Image**
3. Enter the **Minimum Post Count** (the number of posts a user needs for this rank)
4. **Save & Close**

![A new rank for the users with 500 posts](images/new-rank.webp)

#### Rank for Special Users

Do the same steps, but instead of a minimum post count check **Special**.

![A new special rank](images/new-special-rank.webp)

> [!NOTE]
> A special rank must be assigned to the users (see [Edit User](../users/edit-user.md)).
