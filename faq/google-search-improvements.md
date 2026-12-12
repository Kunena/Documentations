---
order: 13
source: https://www.kunena.org/docs/en/faq/google-search-improvements
---

# Google search improvements

### URL parameters in the Google Search Console

This page used to explain how to declare the URL parameters of Kunena (`start`, `limit`, `limitstart`, `q`, `childforums`,
`exactname`) in the tool **Crawl > URL Parameters** of the Google Search Console. Google removed that tool in 2022: Google now
decides itself how to handle the parameters of a URL, and there is nothing to set.

Kunena helps the search engines itself:

- the index, the categories, the topics and the lists of topics have a canonical link to their main address;
- the pages that do not belong in a search engine (the forms to post and edit, the search results, the unread topics...) have
  `noindex`.

What you can still do:

- Use search engine friendly URLs, see [SEO](seo.md).
- Add your site to the [Google Search Console](https://search.google.com/search-console) and look at the pages that Google
  reports.
