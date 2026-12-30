Players can start an approved duty only while it is on the **active roster**.

- `+duty/roster` lists the approved duties, whether each is on the roster, and its window.
- `+duty/roster <duty>=on` puts one on; `=off` takes it off.
- `+duty/window <duty>=<from>,<to>` limits it to those days, YYYY-MM-DD. `+duty/window
  <duty>=<from>,<to>,yearly` makes them days of every year, MM-DD, and a window may wrap the new year.
  Either day may be empty. `+duty/window <duty>=` clears it.

Example:

`+duty/window frost=12-01,01-06,yearly`

Output: `[DUTY] Done: From 12-01 to 01-06 every year`
