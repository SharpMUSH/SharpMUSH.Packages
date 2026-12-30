Experience and zenit are on your sheet's ledger. Each award and each spending is an entry with its reason, so anyone who may read your sheet sees where they came from.

- Staff give experience and zenit with `+sheet/award`, and a duty may give them as its reward. You do not set them yourself.
- `+sheet/levelup <class>` spends 10 experience on one more level in a class: see [[+help sheet/classes|help:sheet-fabula.sheet/classes]].
- `+sheet/buy <item>=<cost>` spends zenit on something you buy.
- When what you bought adds to Defense, Magic Defense or Initiative, `+sheet/bonus` puts that on the sheet too: `+sheet/bonus def=1 Bronze shield`.
- `+sheet/ledger` lists every award and purchase.

A character starts with no experience and no zenit; staff give a new character's starting zenit.

For example:

`+sheet/buy Bronze shield=150`

Output: `[SHEET] Done: Alice buys Bronze shield for 150 zenit and has 350 left. Ledger entry 9. When it adds to Defense, Magic Defense or Initiative, +sheet/bonus <key>=<n> Bronze shield puts that on the sheet.`
