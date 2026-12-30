Wealth is money as a stress track. When cash would help, check a box for a bonus on your roll: box 1 adds +1, box 2 adds +2. A checked box stays checked until a parcel of Wealth comes in.

- `+wealth` shows your boxes; `+wealth <name>` someone else's, where you may read their sheet.
- `+wealth/spend <box>[=<what for>]` checks a box for a roll you made or are making.
- `+wealth/roll <box>=<skill>[+<n>][=<opposition>]` checks a box and rolls with it.
- `+wealth/log [<name>]` shows every entry on the ledger.
- `+wealth/aspect <slot>` says one of your aspects is about how well off you are, for one more box. Before approval only; after it, `+sheet/advance wealth <slot>=<aspect>` spends a milestone to rewrite an aspect as one about wealth.

You start with 2 boxes, and each aspect about wealth adds one, up to 3 more (`+help toolkit/settings`).

For example:

`+wealth/roll 2=rapport=fair`

Output: `[WEALTH] Pat checks Wealth box 2 and rolls (+2) Rapport: 4dF[-1, 1, 1, -1] + 2 = 2 (Fair) against Fair (+2): a tie, no shifts (roll 11)`

`+help wealth/staff` covers parcels.

**See also:** [[condition|help:fate-system-toolkit.condition]] · [[storm|help:fate-system-toolkit.storm]]
