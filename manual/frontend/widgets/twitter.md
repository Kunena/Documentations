---
order: 1
source: https://www.kunena.org/docs/en/manual/frontend/widgets/twitter
---

# twitter

The BBCode `[tweet]` shows a post of X (formerly Twitter) in a message: `[tweet]1234567890[/tweet]`, with the number of
the post. The template setting **Show X button** (Templates, **Edit**) must be on, which is the default.
Without API keys, the message shows *Invalid consumer key/secret in configuration* instead of the post.

To show the post itself, Kunena needs the keys of an app of the X developer platform:

1. Create a developer account and an app on [developer.x.com](https://developer.x.com/).
2. Copy the *API Key* and the *API Key Secret* of the app.
3. Enter them in ***Backend -> Components -> Kunena Forum -> Configuration*** in **The X consumer key** and
   **The X consumer secret**:

   > [!K71]
   > On the tab *BBCode*.

   > [!K80]
   > On the tab *Embeds and maps* > *Keys of external services*.
