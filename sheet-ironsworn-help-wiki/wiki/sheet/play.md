In play you keep your own meters:

- `+sheet/health`, `/spirit` and `/supply` run from 0 to 5 and start at 5.
- `+sheet/momentum` runs from -6 to +10 and starts at +2.

Each takes `+<n>`, `-<n>`, `<n>`, or `reset` to go back to where it starts: `+sheet/health -2`, `+sheet/momentum reset`.

A companion asset has health of its own, up to the most its asset gives: `+sheet/companion <asset>=-1` hurts it, `+<n>` heals it, `reset` puts it back to its most. At 0 it is out of action.

In an encounter, the meters and companions change your copy there. See [[+help encounter|help:sheet-ironsworn.encounter]].

For example:

`+sheet/momentum +2`

Output: `[SHEET] Done: Alice's momentum is +4.`
