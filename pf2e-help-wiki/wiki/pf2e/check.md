`+check <statistic>[=<DC>]` rolls a d20 with every modifier that counts, and against a DC tells you the degree of success.

- A statistic is a skill, a save, Perception or a Lore: `+check athletics`, `+check will=18`, `+check society lore=15`.
- The modifiers that counted are listed under the roll; Foundry's stacking rules decide which.
- Fortune and misfortune roll two d20s and keep the higher or the lower. When both apply, neither does.
- A feat or effect can change the degree, such as a success at Fortitude that becomes a critical success. The roll names it and what was rolled.
- Notes from your feats and effects follow the roll when they apply to its result.
- `with <name>` uses something that replaces the d20, such as Assurance: `+check athletics with assurance=20`. A rule that must replace it does so on its own.
- What your toggles turn on counts: [[+help pf2e/toggle|help:pf2e.pf2e/toggle]].

Example:

`+check athletics with assurance=20`

Output:

```
[PF2E] Tess rolls Athletics: 10 + 9 = 19 (Fortune (Assurance)) vs DC 20: Failure (roll 10)
Expert +9
```

**See also:** [[pf2e/sheet|help:pf2e.pf2e/sheet]] · [[pf2e/toggle|help:pf2e.pf2e/toggle]] · [[pf2e/hero|help:pf2e.pf2e/hero]] · [[pf2e/dc|help:pf2e.pf2e/dc]]
