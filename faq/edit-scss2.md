---
order: 11
source: https://www.kunena.org/docs/en/faq/edit-scss2
---

# Edit SCSS

### Custom SCSS

Your own styles for the forum go into the file `custom.scss` of the Kunena template. Kunena compiles it into the style sheet
`kunena-custom.css`, which is loaded after the styles of the template, and keeps it when you upgrade Kunena. This works with
Aurelia (Kunena 7.1 and 8.0) and Agora (Kunena 8.0).

- Go to **Components > Kunena Forum > Templates**.
- Tick your template.
- Click **Edit SCSS**.

![editscss](images/editscss.png)

---

- Tick `custom.scss`.
- Click **Edit SCSS**.

![custom_scss](images/custom_scss.png)

---

- Enter your code.
- Click **Save** or **Save & Close**.

![scss_code_form](images/scss_code_form.png)

- Reload the forum page in the browser (Ctrl+F5).

> [!NOTE]
> Edit `custom.scss` only in this way.

> [!K80]
> In Kunena 8.0, if the code does not compile, Kunena says so when you save, and the forum keeps its last style sheet until
> the error is fixed.

### Without the SCSS of Kunena

You can also put your CSS in the custom style sheet of your Joomla template, for example `user.css` of Cassiopeia (**System >
Site Templates > Cassiopeia Details and Files**, create `css/user.css`). Put `#kunena.layout` in front of each rule, so that it
only applies to the forum.

Example:

```css
#kunena.layout .kmsgtext-quote {
  color: #000;
}
```
