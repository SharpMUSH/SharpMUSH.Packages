Your sheet keeps three ledgers. The build ledger holds each attribute die, class level, skill, raise and bonus; the experience ledger and the zenit ledger hold each award and each spending. Every entry says where it came from, and what `+sheet` shows adds up from them.

- `+sheet/ledger` lists your entries; `+sheet/ledger <name>` another character's, when you may read their sheet. It shows the newest 50 experience and zenit entries; `+sheet/ledger <name>=2` the 50 before them.
- Until you are approved, changing an attribute, class or skill rewrites its character creation entry, so the ledger stays short.
- After approval each level-up, raise, new skill level and bonus is an entry of its own.
- `+sheet/revoke <entry>` takes an entry off. You take off your own equipment bonuses at any time, and any entry until you are approved, as long as the rest still adds up. Staff take off the rest.

The build ledger holds at most 200 entries, and the experience and zenit ledgers 1000 each.

For example:

`+sheet/bonus def=1 Bronze shield`

Output: `[SHEET] Done: Alice gains Defense +1 from Bronze shield, so Defense is 7. Ledger entry 6.`
