---
order: 3
source: https://www.kunena.org/docs/en/faq/avatar-gallery
---

# Avatar Gallery

### Purpose

Kunena does not install any images in the avatar gallery, the folder `media/kunena/avatars/gallery/` of your site. Some of the
images that older versions installed may have been protected by copyright, so you fill this folder yourself, with images that
you may use.

Copy your images into `media/kunena/avatars/gallery/`. Use simple file names (letters, digits, spaces, `-`, `_` and `.`).

> [!K71]
> Kunena 7.1 shows the files `.gif`, `.png`, `.jpg` and `.jpeg`.

> [!K80]
> Kunena 8.0 shows the files `.gif`, `.png`, `.jpg`, `.jpeg` and also `.webp`.

Users choose an avatar of the gallery when they edit their profile, if **Use Avatars Gallery** is *Yes* in **Components >
Kunena Forum > Configuration > Avatars**.

### Creating other avatar galleries

Create a subfolder in `media/kunena/avatars/gallery/`, for example `media/kunena/avatars/gallery/animals/`, and put the images in
it. When there is more than one gallery, the user can choose the gallery in a list.

#### What happens to the avatars of my users if I delete the files of the avatar gallery?

A user whose avatar file is gone gets the default avatar. The forum works on without other problems.

#### What happens to the avatars of my users when I upgrade?

Nothing. The upgrade does not add, change or delete files in the avatar gallery, so the avatars that your users chose stay as
they are.
