Healing with Medicine. A tier after `=` sets the DC and the healing: `trained` DC 15, `expert` DC 20 and 10 more, `master` DC 30 and 30 more, `legendary` DC 40 and 50 more. No tier above your Medicine rank is used. Medic Dedication adds 5 a tier past trained, and Magic Hands your level and d10s for d8s.

- `+act treat wounds [<player>][=<tier>]`: 2d8 Hit Points on a success, 4d8 on a critical success, both ending wounded; 1d8 damage on a critical failure. It heals the sheet, in an encounter or not, and the patient is then immune to Treat Wounds for an hour.
- `+act battle medicine <target>[=<tier>]`: the same healing for one action with the Battle Medicine feat, without ending wounded. The target is immune to your Battle Medicine for a day.
- `+act treat poison <target>`: against the DC of its poison, the highest when it has several. Its next save against the poison has +4 on a critical success, +2 on a success, -2 on a critical failure.
- `+act treat disease vs <DC>`: the same against a disease, over 8 hours, outside an encounter.

Immunity runs on the world clock, `+pf2e/time`, which staff move with `+pf2e/time/advance`.

Example:

`+act treat wounds Wren=expert`

Output: `[PF2E] Brom uses Treat Wounds on Wren with Medicine: 1d20[15] + 6 = 21 (expert) vs DC 20: Success. 2d8[6, 3] + 10 = 19 healing: Wren regains 12 Hit Points, 15 of 15. Wren is immune to Treat Wounds until Day 1, 01:00.`

**See also:** [[pf2e/act/checks|help:pf2e.pf2e/act/checks]] · [[pf2e/staff|help:pf2e.pf2e/staff]]
