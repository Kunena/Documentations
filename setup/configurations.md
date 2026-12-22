---
order: 1
source: https://www.kunena.org/docs/en/setup/configurations
---

# Configurations

The configuration of Kunena lets you tailor the forum to your site: the name of the forum, whether guests may post, how
e-mails are sent, what is shown on the pages and much more. Each option has a short help text next to it in the backend.

The default settings of a new installation are fine for most sites. When you upgrade Kunena, your settings are kept.

## Open the configuration

In the backend, go to ***Components -> Kunena Forum -> Configuration***. The **Configuration** button of the Kunena
dashboard and the **Options** button of the toolbars of Kunena open the same page.

> [!K71]
> The configuration is the Joomla options page of Kunena (the same page as ***System -> Global
> Configuration -> Kunena Forum***). The options are grouped in tabs. Click **Save** or **Save & Close** to keep your
> changes. The last tab, **Permissions**, holds the Joomla permissions of the component.

> [!K80]
> Kunena has its own configuration page. The sections are listed on the left under five headings
> (Forum, Posts, Members, Safety, Advanced). The search box above them (*Search all settings…*) finds an option by its
> name. The page warns you about *Unsaved changes*; click **Save** or **Save & Close** to keep them.

There is no button to restore the defaults: set an option back by hand to the value listed below.

## Options in Kunena 7.1

The tabs and their options, with the default value of a new installation.

### Main Options

**Basic settings**

- Forum Title: Kunena
- Forum E-mail Address: empty (the e-mail address of the site is used)
- Sender name for mail: empty
- Send E-mails to Users: Yes
- Forum Offline: No
- Forum Offline Message: *The Forum is currently offline for maintenance. Check back soon!*
- Read Only Mode: No
- Session Lifetime: 1800 (seconds)
- Enable RSS Feeds: Yes
- Enable Debug Mode: No
- Enable profiler: No
- Use English On Missing Strings: Yes
- Display Page Creation Time: Yes

**SEO Settings**

- Search Engine Friendly URLs: Yes
- Direct Component Access: Yes
- SEF Redirect: Yes

**Caching Settings**

- Caching: Yes
- Cache Time: 1 minute

### Frontend

**Look and Feel**

- Topics Per Page: 20
- Messages Per Page: 6
- Search Results: 15
- Show History: Yes
- History Limit: 6
- Message Time Format: time ago (for example *22 hours 13 minutes ago*)
- Hover Message Time Format: date and time
- Show New posts: Yes
- Show Announcement: Yes
- Show Avatar on Category Index and Recent Topics: No
- Show Moderators in Category Index: Yes
- Show Sub-Category Image: Yes
- Enable Category Jump: Yes
- Message Reporting: Yes
- Reply Numbering Inside Topic: Show Real Post ID
- Hide IP Addresses From Moderators: Yes
- Category Filter in Recent Topics: Show Categories
- Category List in Recent Topics: all categories
- Selectable Topic Icons: Yes
- Enable Lightbox for Images: Yes
- Recent Topics Time Period: Month
- Default topic layout: Flat
- Force users to pickup a category: No
- Choose how to display article by default: Intro
- Message Ordering: Oldest Post First
- Search Time: A year ago
- Let users edit the subject: Yes
- Allow rating: No
- Number of characters from start for shorten filename: 0
- Number of characters from end for shorten filename: 14
- Show Quick Reply: Yes
- Disable Re: on subject: No
- Display attachment filename: No
- Date format for datepicker: empty

### Users

**User Related**

- Display User Name: Yes
- Require E-mail: No
- Show E-mail: No
- Show User Statistics: Yes
- Show Karma Indicator: Yes
- Enable Thank You Feature: Yes
- Visible Thank You Limit: 10
- User Edits: Always
- User Edit Time: 0 (no time limit)
- User Edit Grace Time: 600 (seconds)
- Show Edited Mark Up: Yes
- Allow Favorites: Yes
- Check Shadow Topic Box: No
- Show Banned Reason: No
- Display profile tab to manage attachments: Yes
- User can report himself: Yes
- Define if you want to log action or moderation: No
- Show User Status: Yes
- Signatures: Yes
- Max. Signature Length: 300
- Personal: Yes
- Enable private message: Yes

### Subscriptions

- Email Header Image: `media/kunena/email/hero-wide.png`
- Header Height: 560
- Header Width: 560
- Allow Subscriptions: Yes
- Include Post Contents: Yes
- Plain Text Emails: No
- Category Subscriptions: E-mail New Posts
- Topic Subscriptions: E-mail Every Update
- Check Subscription Box: Yes
- Email Batch Size: 50
- Visible E-mail Recipient: empty
- Treat as System Email: No
- UTM Source: No
- Send a mail to the user when he is banned and unbanned: No
- Set the body of the mail when the user is banned / unbanned: empty

### Security

**Security Settings**

- Allow Guests to Post/Write: No
- Moderate Guests: No
- Allow Guests to see Userlist: Yes
- Allow Guests to see User Profiles: Yes
- Registered Users Only: No
- Moderate New Users: 0 (a number of posts: the posts of a user with fewer posts wait for a moderator)
- User Can Delete Own Post: Never
- Show Deleted Messages: Administrators Only
- Flood Protection: 0 (seconds between two posts; 0 turns it off)
- E-mail Moderators: Unapproved Posts
- E-mail Administrators: Unapproved Posts
- IP Address Tracking: Yes
- Allow Guests to see Stats link: Yes
- Max Links in message: 6
- Hide Replies For Guests: No
- Prevent posting topic or reply with URL in title: No
- Allow moderators to permdelete: No
- Prevent that new users are able to add url and image in his messages or profile: No
- Set the number minimum of user posts to able to add url and image: 10

**CAPTCHA Configuration**

- Display Captcha for: Registered Users
- CAPTCHA Challenge for Users: 0 (a number of posts: users with fewer posts must solve the captcha)

See [Captcha](../faq/captcha-spam-protection.md).

**Stop Forum Spam Configuration**

- API key: empty
- Check New User: No

### Avatars

- Default avatar type: Icontype
- Default avatar: `nophoto.png`
- Default small avatar: `s_nophoto.png`
- Allowed avatar types: gif,jpeg,jpg,png,webp,avif
- Allow Avatar Upload: Yes
- Use Avatars Gallery: Yes
- Max. Avatar File Size (KB): 2048
- Avatar Quality (%): 75
- Avatar Cropping: No
- Edit avatar by clicking on avatar: No

### Uploads

**Attachments**

- Limit Attachments: 8
- Protect Attachments: No
- Enable utf8 characters on attachments: Yes

**Images**

- Allow Image Uploads: Registered Users
- Show Images for Guests: Yes
- Allowed Image Types: jpg,jpeg,gif,png,webp,avif
- Check MIME Types: Yes
- Legal MIME Types: image/jpeg,image/jpg,image/gif,image/png,image/webp,image/avif
- Maximum Image File Size (KB): 150
- Maximum Image Width (px): 800
- Maximum Image Height (px): 800
- Thumbnail Width (px): 32
- Thumbnail Height (px): 32
- Image Quality for JPG Resizing (%): 50

**Files**

- Allow File Uploads: Registered Users
- Show Attachments for Guests: Yes
- Allowed File Types: txt,rtf,pdf,zip,tar.gz,tgz,tar.bz2
- Maximum File Size (KB): 120

### Ranking

- Ranking: Yes
- Show Rank: Image

### BBCode

- Trim Long URLs: Yes
- Front Portion of Trimmed URLs: 40
- Back Portion of Trimmed URLs: 20
- Auto-Link URLs: Yes
- Smart Auto Linking: No
- Auto Embed YouTube Videos: Yes
- Auto Embed eBay Items: Yes
- Auto Embed Instagram Items: Yes
- Auto Embed Soundcloud items: Yes
- Enable Code Highlighting: No
- Display Images With Non-standard File Extensions: Text
- eBay Widget Language Code, eBay Affiliate ID, eBay AppID key, eBay Cert ID (Client Secret): empty
- BlueSky App ID, The BlueSky consumer secret: empty
- The X consumer key, The X consumer secret: empty
- Google maps API key to get better stats usage of google API: empty

### RSS

- RSS Feed type: By Topic
- RSS Specification: RSS 2.0
- RSS History (timelimit): 1 month
- RSS Limit: 100
- Include Categories / Exclude Categories: none
- Render HTML & BBCode in RSS feeds: Yes
- Author Format: Name
- Render Author in Title: Yes
- Limit Number of Characters Per Item: All
- Use Oldstyle Titles: Yes
- Caching Interval: 15 (minutes)
- The URL of the basic RSS feed into FeedBurner: empty

### Extra

**Userlist Settings**

- Users Per Page: 30
- Online Status, Display Avatar, Show Number of Posts, Show Karma: Yes
- Show E-mail: No
- Show Join Date, Show Last Visit Date, Show Profile Hits: Yes
- Hide Super Users in user list: No
- Show User Types: No
- Online Users Contains: By time
- Online Users Time Limit: 1800 (seconds)

**Statistics Settings**

- Show Who is Online: Yes
- Show Statistics, Show General Statistics: Yes
- Show Popular User / Subject / Poll / Thank You Statistics: Yes
- Number of Popular Users / Subjects / Polls / Thank Yous: 5
- User Count Contains: All Real Users

**Poll Settings**

- Enable Polls: Yes
- Maximum Number Poll Options: 4
- Time Between Consecutive Votes: 00:15:00
- Maximum Number of Votes Per User: 100
- Single Vote Only: Yes
- Show Voters: Yes
- Set if you want allow the user to edit the poll when someone has voted: Not allow to edit

### Menu

Active menu class name, Mainmenu, Home ID, Index ID, Moderators ID, Topiclist ID, MISC ID, Profile ID and Search ID: empty.
They override the menu items Kunena uses for its links. Leave them empty unless you know you need them.

## Options in Kunena 8.0

Kunena 8.0 regroups the same options into smaller sections and adds new ones. Only *Use Oldstyle Titles* (RSS) is gone. The defaults of the options which already
existed in 7.1 have not changed. The sections and their groups:

| Heading | Section | Groups |
|---|---|---|
| Forum | General | Forum, Offline and read-only, Search engines and URLs, Caching, Troubleshooting |
| Forum | Layout and display | Lists and pages, Category index, Topics, Dates |
| Forum | E-mails and notifications | Sending e-mails, Look of the e-mails, Subscriptions, Notifications |
| Forum | RSS feeds | RSS feeds (Enable RSS Feeds moved here) |
| Forum | Statistics and who is online | Statistics, Who is online |
| Posts | Posting and editing | Writing, Editing and deleting, Closing topics |
| Posts | Editor and links | Editor, Links |
| Posts | Embeds and maps | Embedded media, Link cards, Maps, Keys of external services |
| Posts | Attachments | Attachments, Images, Files |
| Members | Users and profiles | Names, Profiles, Ranks, User list |
| Members | Avatars | Avatars |
| Members | Community | Thank you, karma and reactions; Favorites, bookmarks and messages; Polls |
| Safety | Moderation | Approval of posts, Reports, Moderators, Bans, Warnings |
| Safety | Access and spam | Guests and registration, Spam protection, Captcha, Stop Forum Spam |
| Advanced | Menu items | Menu items |
| Advanced | Permissions | The Joomla permissions of the component |

Some options moved, for example:

- Allow Guests to Post/Write, Registered Users Only, Hide Replies For Guests: ***Access and spam -> Guests and registration***.
- Moderate Guests, Moderate New Users: ***Moderation -> Approval of posts***.
- Flood Protection, Max Links in message: ***Access and spam -> Spam protection***.
- E-mail Moderators, E-mail Administrators: ***E-mails and notifications -> Notifications***.
- Thank You, Karma, Favorites, private messages and polls: ***Community***.
- Display User Name became **Name of a user** (***Users and profiles -> Names***).

New options of 8.0 include: Category id in the alias, Unique topic subjects, Redirect deleted topics with 410 Gone,
Structured data for the search engines, Open Graph and X card tags, Show
Moderators in Topic View, Use the mail templates of Joomla, Extra e-mail headers, Digest e-mails, E-mail to mentioned users,
Popup notifications, Enable Drafts, Tag topics (Joomla Tags), Edit history, Close inactive topics after (days), Lock topics
with a reason, Authors can lock their own topics, Accepted answers, Enable Markdown, Enable HTML, Own domains, the Spotify,
Deezer and Bluesky embeds, Link cards, Maps, Reactions, Bookmarks of messages, Enable Follow User, Enable Ignore User, E-mail
to moderators for reports, Copy moderation actions to the User Actions Log, the Ban button on messages and Warnings with
points. Each of them is described in
[What is new in Kunena 8.0](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/README.md).

### The mail templates of Joomla

With **Use the mail templates of Joomla** (***E-mails and notifications -> Sending e-mails***, default: No) Kunena makes its e-mails
from the mail templates of Joomla. They have a text and a modern HTML version.

A new Joomla site has the mail format *Plaintext*: the HTML is then not sent, and you do not see it when you open a template. To show
and send it:

1. Go to ***System -> Mail Templates*** and click **Options**.
2. Set **Mail Format** to *Both* and save.
3. Open a template of Kunena: the field **HTML Body** is below the text.

- *Both* sends the HTML, with the text for mail programs which do not show HTML. *HTML* sends the HTML, and hides the field of the
  text.
- The mail format counts for all mails which Joomla makes from a mail template, also those for a new password.
- Joomla saves a changed template as a copy for one language, which does not change with an update of Kunena. Save a template only
  when you want to change it. **Reset To Default HTML Body** puts the HTML of Kunena back in the field.

More about the templates:
[Mail templates of Joomla for the e-mails of the forum](https://github.com/Kunena/Kunena-Forum/blob/K8.0/docs/8.0/features/mail-templates.md).
