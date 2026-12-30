A step's fields are set with `+duty/set <duty>/<step>/<field>=<value>`:

- `label`: its name in the box title. `text`: what the party reads. `seen`: what someone who has been
  there before reads instead.
- On a challenge: `combine`, how the members' results make the party's: `majority` (the default),
  `best` or `worst`; and an outcome text per result: `crit-success`, `success`, `partial`, `fail` and
  `crit-fail`.
- On an end: `result`, `success` or `fail`. Reaching a successful end finishes the duty.

A challenge's options are added with `+duty/option <duty>/<step>/<option>=<trait> <difficulty>
[<successes> [<failures>]] [trained]`. The difficulty is trivial, easy, standard, hard or extreme.
An option succeeds after that many successes and is lost after that many failures; both are 1 when not
given. `trained` lets only those trained in the trait roll it. Every challenge needs an option anyone
can roll: an untrained one on a trait the sheet system lets everyone use. `+duty/unoption` removes one.

Example:

```
> +duty/option harbor/wall/climb=athletics hard 2
[DUTY] Done: wall/climb rolls athletics at hard.
```

Output: one line naming the trait and difficulty.
