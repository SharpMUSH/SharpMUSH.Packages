A bridge package adds to `+duty` by filling the `duties/extensions` slot with `` EXTENSION`<NAME> ``, holding its
own object. Duties triggers these on it, each given its values by name:

- `` DO`<SWITCH> ``: a switch Duties does not have, with `%<player>`, `%<arg>` and `%<run>` (the
  player's party, or nothing).
- `` FLAG`<SWITCH>`<OPTION> ``: `+duty/<switch>/<option>`, once the switch has done its work, with the
  same values.
- `` ON`DUTIES`JOIN ``: a member joined a party, with `%<run>` and `%<member>`.
- `` ON`DUTIES`LINE ``: something happened to a party, with `%<run>` and `%<text>`, one line of
  prose: setting out, each step's text, each roll and each outcome.
- `` ON`DUTIES`FINISH ``: the party's run is over, with `%<run>` and `%<why>`.

`duties-scene` is one: `+duty/start/scene` and `+duty/scene` tie a party to a scene.

Example:

`+duty/start/scene harbor`

Output: the party is gathered and a scene is made for it.
