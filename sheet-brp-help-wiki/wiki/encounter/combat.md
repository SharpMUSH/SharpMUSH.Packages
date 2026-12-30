Fighting in an encounter goes in order. The GM, or a sheet keeper, runs it:

- `+encounter/initiative` puts everyone in it in order: highest DEX first. With the `strikeranks` setting, lowest strike rank first: DEX gives 1 to 4 and SIZ 0 to 3.
- `+encounter/initiative =<name or creature>` puts one more in, such as someone who joined late.
- `+encounter/next` passes the turn on. Whoever's turn it is may pass it too. Creatures that are down and anyone who left are passed over; after the last comes a new round.
- `+encounter/order` shows the round, the order, hit points and conditions.
- `+encounter/condition <name or creature>=<condition> [<rounds>]` marks a condition, such as `prone 1`. With rounds, it counts down at the start of each of its holder's turns. `=!<condition>` takes it off.

Give the encounter's number before `=` when the room has more than one: `+encounter/initiative 2`.

For example:

`+encounter/next`

Output: `[ENCOUNTER] Round 2: Wolf 1's turn.`

See [[+help foe|help:sheet-brp.foe]] for adding and running creatures.
