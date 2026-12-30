Every table is an attribute tree on the Roll Tables Data object, so a table keeper with access to it can also edit tables by hand with `&`, `examine` and `@edit`.

```
&TABLE`OMENS`DIE <data>=d6
&TABLE`OMENS`TITLE <data>=Omens at the harbour
&TABLE`OMENS`ROW`1 <data>=Gulls circle the harbour
&TABLE`OMENS`ROW`1`KEY <data>=1-3
```

Output: none; the table omens then rolls d6 and has one row.

## The tree

- ``TABLE`<NAME>`DIE``: a roll formula, `weight`, or `none`.
- ``TABLE`<NAME>`TITLE``: the title.
- ``TABLE`<NAME>`LOCK``: a lock key; who may read the table. Left out, everyone may.
- ``TABLE`<NAME>`ROW`<n>``: the result of row `<n>`, evaluated when it is rolled.
- ``TABLE`<NAME>`ROW`<n>`KEY``: its key: a number or range, a weight, or a name.
- ``TABLE`<NAME>`PAGE``: the wiki page the table was published to.

## Why one attribute per row

Each row is a leaf of its own, so a row is edited, examined or removed without touching the others, an upgrade of this package merges row by row, and a table of several hundred rows still reads and rolls in well under a second. Row numbers are names rather than places: a table keeps them when a row is removed, and a new row takes the next number.
