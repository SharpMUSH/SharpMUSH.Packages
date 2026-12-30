The GM of an encounter, its starter or a sheet keeper, runs it:

- A sheet keeper brings a character in with `+encounter/add <name>[=<n>]`, with a copy of their HP, MP, IP and status effects. Everyone else joins with `+encounter/join`.
- `+encounter/remove <name>[=<n>]` takes them out; their copy goes.
- `+sheet/hp <name>=-<n>`, and `/mp`, `/ip`, `/status` and `/rest`, change a member's copy while that encounter is the one they use.
- `+encounter/keep <name>[=<n>]` writes a member's copy onto their sheet. They stay in.
- `+encounter/end [<n>]` ends it. Every copy goes, and the sheets keep only what was kept.

For example:

`+encounter/keep Alice`

Output: `[SHEET] Alice's sheet keeps what Goblin ambush (#3) left: HP 41 of 56, MP 51 of 51, IP 6 of 6 and slow.`
