Your sheet is built from a ledger: each class, ability, piece of equipment, detail, chassis and part is an entry, with who made it and when. Training Points have a ledger of their own.

- `+sheet/ledger [<name>]` lists the build entries, oldest first. One taken back is shown dimmed, with the entry that took it back.
- `+sheet/training [<name>]` lists each Training Point award and spend, numbered T1, T2 and on. A spend shows the build entry it paid for.
- Before approval, choosing again rewrites your choice, and `+sheet/unlearn`, `/drop` and `+mech/remove` remove the entry.
- After approval every change is a new entry, so the ledger keeps the whole history.

Staff take an entry back with `+sheet/revoke <name>/<n>` or `+sheet/revoke <name>/T<n>`, or the whole build with `+sheet/clear <name>`. Taking back an ability you paid for gives its TP back. A clear keeps your Training Points.

For example:

`+sheet/ledger`

Output: a table of the entries, such as `1  Class: Engineer  Alice  2026-11-01`.
