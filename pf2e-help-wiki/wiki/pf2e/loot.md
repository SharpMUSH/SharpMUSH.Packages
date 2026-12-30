`+loot` shows the loot in the room: items and coins, or a shop's wares and prices. A party's stash is the loot where they keep it.

- `+loot/take <item>[=<count>]` and `+loot/drop <item>[=<count>]` move gear; `+loot/take 10 gp` and `+loot/drop 10 gp` move coins.
- `+loot/split` shares the coins among the connected characters here with a sheet.
- An item no one has identified shows as Unusual and what it looks like, such as an Unusual Liquid: [[+help pf2e/identify|help:pf2e.pf2e/identify]].
- Items of one kind share their runes, so a weapon or armor with other runes than yours waits until you drop or sell yours.
- In a shop, `+loot/take` buys and `+loot/drop` sells, runes included. A shop buys only what you have identified.

## Staff

- `+loot/add <item>[ with <runes>][=<count>]`, such as `+loot/add longsword with +1, striking`. Magic and alchemical items come in unidentified; `+loot/add/known` puts in one everyone knows. `+loot/add 30 gp` adds coins.
- `+loot/shop <sell %>=<buy %>` makes it a shop: `+loot/shop 100=50`. `+loot/shop off` ends it.
- `+loot/name <name>` names it, `+loot/clear` empties it. Staff see what each unidentified item is.

Example:

`+loot/take unusual liquid=2`

Output: `[PF2E] Done: Rook takes 2 Unusual Liquid from the loot.`

**See also:** [[pf2e/identify|help:pf2e.pf2e/identify]] · [[pf2e/build|help:pf2e.pf2e/build]] · [[pf2e/advance|help:pf2e.pf2e/advance]]
