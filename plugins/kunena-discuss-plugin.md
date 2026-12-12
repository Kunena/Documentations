---
order: 1
source: https://www.kunena.org/docs/en/plugins/kunena-discuss-plugin
---

# Kunena Discuss Plugin

#### Introduction

Kunena Discuss (the plugin *Content - Kunena Discuss*) is a separately installed add-on for Kunena. The purpose of the extension is to allow users to comment or discuss Joomla articles. With Kunena Discuss you can selectively control which Joomla articles you want to allow your users to discuss on the forum, which forum category in which those discussions will occur, how long after the article was created to allow those discussions to happen as well as many other useful features. This tutorial will show you the main settings.

### Download and install

1. Download Kunena Discuss from the [Kunena download page](https://www.kunena.org/download) (or the
   [releases of Kunena-Addons on GitHub](https://github.com/Kunena/Kunena-Addons/releases)). Take the version made for your
   Kunena version (7.1 or 8.0).
2. Install it with ***System -> Install -> Extensions***.
3. Go to ***System -> Manage -> Plugins***, find **Content - Kunena Discuss** and enable it.
4. Click the plugin name to set its options (shown in the picture).

The main options: where the discussion is shown (front page, blog pages, articles, other pages), the number of posts shown
(**Limit Posts**), the quick reply, **Create Topic on** (*First Reply* or *First Visit*), and the category mapping below.
With **Allow Custom Topics**, the tag `{kunena_discuss:#}` in an article links it to the existing topic `#`;
`{kunena_discuss:0}` turns the discussion off for that article.

![](images/discuss_configuration.png)

### Joomla to Kunena category mapping

#### First Example

1. Default Forum Category: All topics are created in Kunena category two
2. Enter a 0 to allow **all categories**: All new Joomla articles will automatically get a topic created in Kunena (depending on the setting either after the **First Reply** or **First Visit**).

![](images/mapping.png)

#### Second Example

1. Default Forum Category: All topics are created in Kunena category two
2. Allowed Content Categories: Enter the category IDs. You must separate category IDs with a comma. All new Joomla articles in this categories will automatically get a topic created in Kunena (depending on the setting either after the **First Reply** or **First Visit**).
3. Enter a 0 to disable all categories except approved categories.

![](images/mapping_2.png)

#### Third Example

1. Default Forum Category: All topics are created in Kunena category two
2. Enter a 0 to allow **all categories**. All new Joomla articles except denied categories will automatically get a topic created in Kunena (depending on the setting either after the **First Reply** or **First Visit**).
3. Denied Content Categories: Enter the category IDs. You must separate category IDs with a comma.

![](images/mapping_3.png)

#### Fourth Example

**Category Mapping** with different Joomla and Kunena categories: enter comma-delimited pairs of category IDs to map a Joomla category to a Kunena category, and separate the pairs with semi-colons. A parent Joomla category maps all its child categories. If Joomla category 8 should create/map to topics in Kunena category 2 and Joomla category 14 should create/map to topics in Kunena category 3, enter 8,2;14,3; into the field using semi-colons to separate the pairs.

![](images/mapping_4.png)

#### Also combinations are possible

Here is an example; other combinations are possible too: Joomla category 8 creates a topic in the Kunena category 2 and Joomla category 14 creates a topic in the Kunena category 3. The rest of Joomla categories creates topics in the Kunena default category 5. Field 1: the category mapping. Field 2: the default Kunena category. Field 3: the allowed Joomla categories (0 means all categories).

![](images/mapping_5.png)
