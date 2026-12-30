A link leads from one step to another: `+duty/link <duty>/<from>/<port>=<to> [<settings>]`.

- A challenge leaves by `success` or `fail`, and by `crit-success`, `partial` or `crit-fail` when it
  has links there; without them those go by success or fail.
- A narration leaves by `continue`. An end leads nowhere.
- Settings: `weight=<n>` (1 to 100), `min=<n>` and `max=<n>` (how many members succeeded),
  `share=<percent>` (of the party), and `requires=<option>` (an option that must have succeeded).
  A link is used only when all of them hold.
- Several links on one port are a choice: the steps the fewest members have seen first, then by weight.
  One link is a fixed way.
- A challenge needs a link on success and one on fail with no settings, so there is always a way on.
- `+duty/unlink <duty>/<number>` removes one. `+duty/steps` numbers them.

Example:

`+duty/link harbor/wall/success=roof min=2`

Output: `[DUTY] Done: Link 3: wall on success leads to roof.`
