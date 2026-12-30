A roll table turns a die roll into something that happens: the weather on the road, who is at the inn, what the storm brings. Rolling one tells everyone in the room what came up.

## Reading

- `+table/list`: the tables you can read. A long list comes in pages: `+table/list/2`.
- `+table <name>`: one table, its rows and the die it rolls. `+table/2 <name>` is its second page of fifty rows.

## Rolling

- `+table/roll <name>`: roll once and tell the room.
- `+table/roll <name>=<times>`: roll up to 20 times at once.
- `+table/roll/private <name>`: only you see the result. `+table/private <name>` is the same.
- `+table/lookup <name>=<number or key>`: the row a number falls in, or the row with that key, without rolling.

Example:

```
+table/roll weather
```

Output: everyone in the room sees a line such as Ash rolls 14 on Weather on the coast road: Overcast, with a fine drizzle blowing in from the headland.

## How a table rolls

- A **die** table rolls its formula, such as `d20`, `2d6` or `d100`, and each row holds a number or a range such as `11-16`. A number no row holds gives no result.
- A **weight** table picks one row, each as likely as its weight: a row of weight 3 comes up three times as often as a row of weight 1.
- A table with **none** for its die makes every row equally likely. Rolling it several times deals different rows, like cards from a deck, and its keys are names you can look up.

A row can roll another table as part of its result, as the weather's storm row does.

Staff keep the tables: see [[tables/staff|help:roll-tables.tables/staff]]. For code, see [[tables/code|help:roll-tables.tables/code]].
