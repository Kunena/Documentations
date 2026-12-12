---
order: 19
source: https://www.kunena.org/docs/en/faq/rules-or-help-pages
---

# Rules or Help Pages

#### Introduction

Rules and help pages tell your users what you expect of them and how to use the forum. **Kunena** has no standard text for
these pages: you write them yourself. A page *Help* is created with the Kunena Menu; you can change its text.

The procedure is the same for a rules page and a help page.

### Create a rules page for Kunena

- Create an article in Joomla.
- Write your rules.
- Save the article.
- Note the ID of the article.

#### Create the Kunena menu item for the rules

Go to **Menus > Kunena Menu**:

- Click **New**.
- **Menu Item Type**: **Kunena Forum > Custom Content**.
- **Menu Title**: *Rules*.
- **Parent Item**: *Forum*.
- In the tab **Main Settings**:
  - **Format**: *BBCode*;
  - **Contents**: the ID of the article in the BBCode `[article=full]123[/article]`.
- Click **Save & Close**.

**You can also use HTML instead of BBCode**

- Copy the source code of the Joomla article.
- **Format**: *HTML*.
- Paste the source code in **Contents**.
- Click **Save & Close**.

**Text with BBCode**

- Copy the text with its BBCode from the Kunena editor.
- **Format**: *BBCode*.
- Paste the text in **Contents**.
- Click **Save & Close**.

The **Format** *Text* is possible too, but it has no formatting.
