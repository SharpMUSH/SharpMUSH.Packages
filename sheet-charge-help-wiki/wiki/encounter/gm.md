Whoever starts an encounter is its GM. The GM and sheet keepers run it:

- `+encounter/add <name>[=<n>]` brings a character in with a copy of their sheet.
- `+encounter/remove <name>[=<n>]` drops a member's copy.
- `+encounter/threat`, `/danger`, `/tick` and `/dismiss` put threats and danger clocks in it: [[+help encounter/threats|help:sheet-charge.encounter/threats]].
- `+encounter/consequence <name>=<kind>` gives the consequence of a member's roll: [[+help encounter/consequences|help:sheet-charge.encounter/consequences]].
- `+encounter/return <name>` brings back a member who was taken out.
- `+encounter/keep <name>[=<n>]` writes a member's stress and condition from the encounter back to their sheet. The copy stays, so play goes on.
- `+encounter/milestone [<reason>]` gives everyone in it a milestone, on their milestones ledger. Only sheet keepers do this.
- `+encounter/end [<n>]` ends it, says which threats were overcome, and drops every copy.

When an encounter ends, nothing carries back to a sheet unless the GM kept it. Momentum and the build never carry back. Leave out the number to act on the encounter you are in here, the only one here, or the last one you started.

For example:

`+encounter/keep Alice`

Output: `[ENCOUNTER] Done: Alice's sheet keeps the stress and condition from encounter 1: 3 of 4 stress, Bruised ribs.`
