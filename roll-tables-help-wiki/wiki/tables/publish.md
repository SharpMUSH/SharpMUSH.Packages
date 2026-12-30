`+table/publish <name>=<namespace:page>` writes a table to a wiki page, so players can read it in the portal. Only a table keeper who also holds `wiki.create` and `wiki.edit` can publish.

```
+table/publish weather=main:coast_weather
```

Output: a confirmation naming the page, which then shows the table and the die it rolls.

- The table stays the source. Publishing again rewrites the page; an edit made on the wiki page is overwritten.
- The package never reads a page back, and only rewrites a page it created: a name that is already another page is refused.
- Publishing needs a server whose MarkupString has the Markdown format, which MarkupString 2.20 adds. On an older server the command says so and writes nothing.

**See also:** [[wiki|help:wiki-reader.wiki]]
