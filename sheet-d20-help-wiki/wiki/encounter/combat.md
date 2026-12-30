Fighting in an encounter goes in initiative order. The GM, or a sheet keeper, runs it:

- `+encounter/initiative` rolls 1d20 for everyone in it: a member adds Dexterity from their copy, a foe its initiative. Highest goes first.
- `+encounter/initiative =<name or foe>` rolls for one more, such as someone who joined late.
- `+encounter/next` passes the turn on. Whoever's turn it is may pass it too. Foes that are down and anyone who left are passed over; after the last comes a new round.
- `+encounter/order` shows the round, the order, hit points and conditions.
- `+encounter/condition <name or foe>=<condition> [<rounds>]` marks a condition, such as `prone 1`. With rounds, it counts down at the start of each of its holder's turns. `=!<condition>` takes it off.

Give the encounter's number before `=` when the room has more than one: `+encounter/initiative 2`.

For example:

`+encounter/next`

Output: `[ENCOUNTER] Round 2: Goblin 1's turn. No longer prone.`

See [[+help foe|help:sheet-d20.foe]] for adding and running foes.
