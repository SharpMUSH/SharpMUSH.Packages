In a group check one character leads and the others support:

- `+check/support <leader>=<attribute>+<attribute>` rolls against 10 to help the leader. You may invoke on it like any check.
- `+check/group <attribute>+<attribute>[=<difficulty>]` is the leader's check. Each supporter who succeeded in the last 10 minutes adds 1, and the strongest bond any of them has with the leader adds its strength.

A supporter's help counts once: the leader's check uses it up.

For example:

`+check/support Alice=ins+wlp`, then Alice types `+check/group dex+ins=hard`

Output: `[SHEET] Alice leads a group check with Bob (+1, +2 for a bond): Dexterity + Insight: d10[5] + d8[4] + 3 = 12 vs 13: a failure, high roll 5 (roll 44)`
