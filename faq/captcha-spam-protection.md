---
order: 4
source: https://www.kunena.org/docs/en/faq/captcha-spam-protection
---

# CAPTCHA Spam Protection

### Introduction

No solution removes all spam from a forum. The only truly effective remedy against spam is vigilance. **Kunena** makes spam
harder with a [CAPTCHA](https://en.wikipedia.org/wiki/CAPTCHA) in the form of a new topic and of a reply.

Kunena has no captcha of its own: it shows the captcha of Joomla.

### Step 1: The captcha of Joomla

1. Go to **System > Plugins**, filter on the type *captcha*, and enable a captcha plugin. Joomla 6.1 and later include
   **CAPTCHA - Proof of Work**; other captcha plugins (reCAPTCHA, hCaptcha, Turnstile...) are in the
   [Joomla Extensions Directory](https://extensions.joomla.org/). Fill in the keys of the service if the plugin asks for them.
2. Go to **System > Global Configuration > Site** and choose this plugin in **Default Captcha**.

Kunena always uses the **Default Captcha** of the Global Configuration. Without it, Kunena shows no captcha.

### Step 2: The settings of Kunena

The settings are in **Components > Kunena Forum > Configuration**:

> [!K71]
> Tab **Security**, group **CAPTCHA Configuration**.

> [!K80]
> Tab **Access and spam**, group **Captcha**.

![The group Captcha of Kunena 8.0](images/captcha.webp)

**Display Captcha for:**

- *Nobody*: no captcha at all.
- *Registered Users* (the default): registered users see the captcha as long as they have fewer posts than *CAPTCHA Challenge for
  Users*. Guests never see it.
- *Guests Users And Registered Users*: guests always see the captcha, and registered users as above.

**CAPTCHA Challenge for Users:** the number of posts. A registered user with fewer posts than this number gets the captcha.
A value of 3 or 4 suits most forums. 0 means no captcha for registered users. Moderators and administrators never get the
captcha.

> [!TIP]
> If guests may post (**Allow Guests to Post/Write** = *Yes*, in the tab *Security* of Kunena 7.1, *Access and spam* of Kunena
> 8.0), set **Display Captcha for** to *Guests Users And Registered Users*. Otherwise robots post spam as guests very easily.

See also [StopForumSpam](stopforumspam.md).
