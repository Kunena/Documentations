---
order: 1
source: https://www.kunena.org/docs/en/custom%20adjustments/language-overrides
---

# Language Overrides

Sometimes you want to change a word or a sentence of Kunena, or a language key such as `COM_KUNENA_PUBLISH` is shown
instead of a text. Joomla's language overrides change any text without editing the files of Kunena, so your change is
kept when you upgrade Kunena.

## Override a text

- In the backend, go to ***System -> Manage -> Language Overrides***.

![](images/language.png)

---

1. In the filter, select your language and the client: *Site* for the texts of the forum, *Administrator* for the texts
   of the backend.
2. Click **New**.

![](images/filter.png)

---

1. Under **Search text you want to change**, search for the text (search for *Value*) or for the key (search for
   *Constant*).
2. Click the search result. Its key and text are copied into the form on the left.
3. Change the **Text**.
4. Click **Save & Close**.

![](images/overwrite.png)

> [!TIP]
> If you know the language key, type it directly into the field **Language Constant**.

> [!NOTE]
> The search only finds the texts of the files that Joomla knows. If a text of Kunena is not found, click **Clear
> Cache** in the list of overrides and search again.

For more about overrides, see [Language Overrides in Joomla](https://docs.joomla.org/Language_Overrides_in_Joomla).
