---
order: 24
source: https://www.kunena.org/docs/en/faq/use-kunena-user-profile-together-with-other-profiles
---

# Use Kunena user profile together with other profiles

If you use the profiles of another extension (Community Builder, JomSocial, EasySocial), all the profile links of the forum go to
the profile of that extension. Then users cannot edit their Kunena profile, for example to add a signature or other details.
To still edit the Kunena profile, create a new Kunena menu item.

### Edit the Kunena profile when Community Builder or JomSocial is active

Go to **Menus > Kunena Menu** and click **New**:

1. **Menu Item Type**: **Kunena Forum > Edit User**.
2. Enter a **Menu Title**.
3. **Parent Item**: *Forum*.
4. **Access**: *Registered*.

After you save, the forum has a new tab where users edit their Kunena profile.

![](images/g4162.png)

> [!TIP]
> Whether the profile links go to the other extension is set in its Kunena plugin, in **Components > Kunena Forum > Plugins**
> (for example *Kunena - Community Builder Integration*).
