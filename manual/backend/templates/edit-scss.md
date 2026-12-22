---
order: 4
source: https://www.kunena.org/docs/en/manual/backend/templates/edit-scss
---

# Edit SCSS

### Custom SCSS

- Go to ***Backend -> Components -> Kunena Forum -> Templates***
- Select the template
- Click **Edit SCSS**

![Select the template and click Edit SCSS](images/edit-scss.webp)

---

- Select `custom.scss`
- Click **Edit SCSS**

![custom_scss](images/custom_scss.png)

---

- Enter your code
- **Save** or **Save & Close**

![scss_code_form](images/scss_code_form.png)

- Reload the forum page in the browser (Ctrl+F5)

> [!K80]
> If the code does not compile, Kunena 8.0 says so when you save, and the forum keeps its last style sheet until the error is
> fixed.

> [!NOTE]
> `custom.scss` is in the folder `assets/scss` of the template. Kunena compiles it into `kunena-custom.css` and keeps it when
> the template is updated. Create it here, in the backend: a file made another way may not be recognised.

If you use a Joomla template that you style yourself, you can also put the code in the custom CSS of the Joomla template.
For Cassiopeia this is the file `css/user.css` (***System -> Site Templates -> Cassiopeia Details and Files***).
In that case, start each rule with `#kunena.layout`, so that it only applies to the forum.

Example:

```css
#kunena.layout .kmsgtext-quote {
  color: #000;
}
```
