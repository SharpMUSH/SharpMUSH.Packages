- `+mech/sp`, `/ep` and `/heat` take `+<n>`, `-<n>`, `<n>` or `reset`: `+mech/sp -3`. Reaching the Heat Capacity makes a heat check.
- `+mech/vent` shuts the mech down for an hour and takes its heat to 0.
- `+mech/use <system or module>` spends one of its uses; downtime brings them back.
- `+mech/scrap <tech>=+<n>` loads scrap into the cargo, one slot each; `-<n>` unloads it.

At 0 SP, roll `+check/table critical damage`.

For example:

`+mech/scrap 1=+3`

Output: `[MECH] Done: Alice's mech carries 3 Tech 1 scrap: 3 of 16 cargo slots.`
