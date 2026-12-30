Table keepers, who hold the `softcode.tables.admin` permission (wizards have it, and the Table Keeper role gives it), make and change tables with these commands. They can read every table.

## Making a table

- `+table/create <name>=<die>`: a new, empty table. The name is one word; the die is a formula such as `d20` or `2d6`, `weight`, or `none`.
- `+table/title <name>=<title>`: what it is called on screen.
- `+table/die <name>=<die>`: roll it another way. Every row must fit the new die.

## Rows

- `+table/row <name>=<key>|<result>`: add a row. The key is a number or range such as `11-16` on a die table, a whole number on a weight table, and a name on a none table, where it may be left out: `+table/row <name>=<result>`.
- `+table/row <name>/<number>=<key>|<result>`: replace a row. `+table <name>` shows the numbers.
- `+table/delrow <name>/<number>`: remove a row. The other rows keep their numbers.

On a die table the ranges may not overlap, and they must fit inside what the die can roll.

Example:

```
+table/create omens=d6
+table/row omens=1-3|Gulls circle the harbour
+table/row omens=4-6|The bell buoy is silent
```

Output: each command confirms the change, and +table omens then shows two rows rolled on d6.

## Who may read a table

- `+table/lock <name>=<lock key>`: only someone who passes the key may read, roll or look up the table, for example `role^gm` or `perm^softcode.tables.admin`.
- `+table/lock <name>=`: everyone may read it again.

## Removing a table

- `+table/delete <name>` says what would go, and `+table/delete <name>=yes` removes the table and all its rows.

To put a table on the wiki, see [[tables/publish|help:roll-tables.tables/publish]]. To edit tables by hand, see [[tables/format|help:roll-tables.tables/format]].
