Hero Points: you have 0 to 3, and 1 until a GM gives or sets them. `+sheet` shows them, and `+hero` on its own.

- `+hero/reroll` spends one to reroll your last `+check` and keep the new result. In an encounter it rerolls your last roll there, a Strike, a check or a save, while nothing else has happened since. A Strike is made again from the start; a save is rolled again for you alone.
- A reroll is a fortune effect, so a roll that had one already cannot take it, nor a roll rerolled already, nor Assurance, which is no roll. Against a misfortune effect the two cancel, and the reroll is a single d20.
- `+hero/recover` is Heroic Recovery: while you are dying in an encounter, it spends all your Hero Points and you are no longer dying, stable at 0 Hit Points. Your wounded value stays as it was. Since the encounter raises dying on its own, you may spend them right after the rise that would have killed you.
- In an encounter you spend and gain them in the encounter's copy of you, which the GM's `+enc/keep` writes back to your sheet.
- Staff, and the GM of an encounter for those in it, give them with `+hero/award <players>[=<points>]` and set them with `+hero/set <players>=<points>`, such as `+hero/set Amiri Lini=1` at the start of a session.

Example:

`+check perception=15`, then `+hero/reroll`

Output:

```
[PF2E] Tess rolls Perception: 1d20[6] + 1 = 7 vs DC 15: Failure (roll 184)
[PF2E] Tess rolls Perception: 1d20[17] + 1 = 18 (Hero Point reroll) vs DC 15: Success (roll 185)
```

**See also:** [[pf2e/check|help:pf2e.pf2e/check]] · [[pf2e/enc|help:pf2e.pf2e/enc]]
