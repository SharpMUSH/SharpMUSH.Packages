Card keepers choose the rules played where.

- `+nf/rulesets` lists the rule sets and where each applies.
- `+nf/ruleset <key>=<title>` makes a rule set or renames it. `+nf/ruleset <key>` shows one.
- `+nf/ruleset <key>/rules=<rules>` sets its rules: `faceup blind twin balance cascade walls terrain
  overtime`. `/stakes=` sets `friendly`, `pick` or `spoils`. `/mode=` says what it does as an event:
  `replace` the local rules or `add` its rules to them. `/delete=yes` removes it.
- `+nf/default <rule set>` is played where nothing else applies.
- `+nf/room <room>=<rule set>` and `+nf/zone <zone>=<rule set>` give a room or every room of a zone a
  rule set. Nothing after `=` clears it.
- `+nf/event <rule set>=<how long>` runs an event game-wide, such as `=3h` or `=2d`; leave the time out
  to run it until `+nf/event none`. `+nf/event` shows it.

Example:

`+nf/zone #45=tavern`

Output: `[NINEFOLD] Done: Games in rooms of the zone Harbor District play Tavern Rules now.`
