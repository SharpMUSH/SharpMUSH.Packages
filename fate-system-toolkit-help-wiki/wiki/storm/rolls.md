`+storm/<roll> [<storm>] [<words>][=<opposition>]` calls your storm. Name the storm when you have more than one.

- `/attack`: `far <n>` takes -1 for each zone away; `zone` hits everyone in a zone (Earthquake -1, Flood -2, Inferno -1); `spread <n>` reaches more zones (Earthquake, -2 each); `chain <n>` hits more targets (Thunder, -1 each); `freeze` holds the target in place for half the damage (Glacier).
- `/barrier`: rolled against 0, the result is the barrier's rating. `surround` and `seal` close a zone (Earthquake); `length <n>` runs it further, 1 off for each length past the first (Glacier).
- `/defend`, `/overcome` (`barrier` against a physical barrier) and `/advantage`.

Every roll takes `held` (-1 while you hold a barrier), `with <approach>` on a game of approaches, and `+<n>` or `-<n>` for invokes.

For example:

`+storm/barrier length 3 +4`

Output: `[STORM] Kim calls the Glacier to raise a barrier (+1 for the Glacier and +4 more): Stormcaller: 4dF[0, 0, 1, 1] + 5 = 7 (Epic) (roll 23) A Superb (+5) barrier stands 3 lengths long, 1 off for each past the first: getting past it takes 5, and a defender behind it may take 5 in place of a defence roll. It stays.`
