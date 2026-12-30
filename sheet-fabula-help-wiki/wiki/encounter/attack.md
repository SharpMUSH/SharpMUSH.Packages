- `+attack <target>=<attribute>+<attribute>[+<n>]` rolls against the target's Defense, and `+attack/magic` against its Magic Defense. It is your last check, so `+check/invoke` and `+check/bond` change it. On your side's turn it takes your turn.
- `+attack/damage <n> [<type>]` deals a hit's high roll plus `<n>`: physical, air, bolt, dark, earth, fire, ice, light or poison.
- At 0 HP you are down. `+encounter/surrender` takes you out of the conflict and gives you Fabula Points.
- `+sheet/affinity <type>=<vu|rs|im|ab> [<source>]` records what makes you vulnerable, resistant or immune to a type, or able to absorb it. `+sheet/revoke` takes it off.

Vulnerable doubles the damage, resistant halves it, rounded down, immune stops it and absorbent heals it instead. Resistance and vulnerability cancel.

For example:

`+attack imp a=dex+mig`

Output: `[SHEET] Dana attacks Bramble Imp A's Defense: Dexterity + Might: d10[2] + d10[8] = 10 vs 8: a success, high roll 8 (roll 2581). A hit: +attack/damage <n> [<type>] deals the high roll plus <n>. Round 1: the foes' turn. Bramble Imp A, Bramble Imp B, and Rust Hound have turns left.`

`+attack/damage 5 fire`

Output: `[SHEET] Dana hits for 13: Bramble Imp A takes 26 fire damage (vulnerable) and is in crisis.`

`+encounter/surrender`

Output: `[SHEET] Finn surrenders and is out of the conflict, gaining 2 Fabula Points (11 now). The GM says what it costs them.`
