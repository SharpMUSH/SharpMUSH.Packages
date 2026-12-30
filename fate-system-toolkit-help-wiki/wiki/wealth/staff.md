Sheet keepers give Wealth and take entries back. Every change is an entry on the character's ledger, with who made it, when and why; nothing is taken off it.

- `+wealth/gain <name>=<parcel> <why>` gives a parcel worth 1 to 10. It clears the checked boxes worth the most it covers: a parcel of 3 clears box 3, or boxes 1 and 2, but never box 4.
- `+wealth/void <name>/<entry>=<reason>` takes an entry back. The boxes are worked out again without it.

For example:

`+wealth/gain Pat=3 The dragon's hoard`

Output: `[WEALTH] Done: Pat gets a parcel of 3 Wealth, entry 3: it clears boxes 1 and 2. 1[ ] 2[ ] 3[ ]`
