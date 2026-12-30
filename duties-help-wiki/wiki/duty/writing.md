Every player can write a duty. It stays a draft until you submit it, and a duty reviewer approves it.

- `+duty/create <id>=<title>` starts one. The id is a letter then letters, digits or `_`.
- `+duty/set <duty>/<field>=<value>` sets `title`, `description`, `start`, `repeat` (once or every),
  `min` and `max` (the party's size).
- `+duty/node <duty>/<step>=<kind>` adds a step: a `challenge`, a `narration` or an `end`. The first
  step is where it starts.
- `+duty/steps <duty>` shows every step, option, link and reward. `+duty/check <duty>` says what is
  missing.
- `+duty/submit <duty>` sends it for review. `+duty/withdraw <duty>` takes it back.
- `+duty/mine` lists your duties. `+duty/delete <duty>` deletes one never approved.

Changing an approved duty makes a new draft beside it. Players keep playing the approved one until the
new draft is approved. `+duty/discard <duty>` drops the draft.

See [[+help duty/steps|help:duties.duty/steps]], [[+help duty/links|help:duties.duty/links]] and [[+help duty/rewards|help:duties.duty/rewards]].
