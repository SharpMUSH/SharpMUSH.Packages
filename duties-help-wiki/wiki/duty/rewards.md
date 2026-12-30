Any step can hand out rewards: `+duty/reward <duty>/<step>=<kind> [once|every] <details>`.

- `info` is something learned: the details are its text, and `+duty/info` shows it again later.
- The sheet system adds its own kinds, such as coin or items. The details are a JSON object of its
  fields, or the value of its first field.
- `once` gives it to each character only the first time; `every` each time. `once` when not given.
- `success=<percent>` gives it only when the party has succeeded at that share of the duty's
  challenges so far: `success=75` needs three of four. A duty with no challenges counts as 100.
  The notice at the end says how many the party succeeded at.
- A challenge gives its rewards to the members who succeeded. A narration or an end gives them to
  everyone there.
- `+duty/unreward <duty>/<step>/<number>` removes one.

Example:

`+duty/reward harbor/end=info every The fire was set on purpose.`

Output: `[DUTY] Done: Reward 1 on end: info, every.`

`+duty/reward harbor/end=info once success=75 The harbourmaster paid them.`

Output: `[DUTY] Done: Reward 2 on end: info, once, at 75% success or more.`
