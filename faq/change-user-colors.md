---
order: 6
source: https://www.kunena.org/docs/en/faq/change-user-colors
---

# Change user colors

### Colours of the user types

Kunena shows the names of the users in the colour of their type: administrator, global moderator, moderator, user, guest,
banned and blocked. You can change these colours in the file `custom.scss` of your Kunena template (see
[Edit SCSS](../manual/backend/templates/edit-scss.md)): **Components > Kunena Forum > Templates**, tick your template, click **Edit SCSS**, then open
`custom.scss`.

Add these rules, with your own colours:

```scss
.kwho-admin {
    color: #FF0000 !important;
}
.kwho-globalmoderator {
    color: #800000 !important;
}
.kwho-moderator {
    color: #0000FF !important;
}
.kwho-user {
    color: #5388B4 !important;
}
.kwho-guest {
    color: #666666 !important;
}
.kwho-banned {
    color: #A39D49 !important;
}
.kwho-blocked {
    color: #FF0000 !important;
}
```

The rules work with Aurelia (Kunena 7.1 and 8.0) and Agora (Kunena 8.0). Keep `!important`: Agora sets these colours with
`!important` too.

Change the hexadecimal colour of each rule as you like. For example, to show the moderators in orange, replace `#0000FF` by
`#F47D00` in `.kwho-moderator`. Save the file, then reload the forum page (Ctrl+F5) to see the result.

> [!TIP]
> Agora has a light and a dark theme: choose colours that can be read on both.
