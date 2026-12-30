Once the party is gathered, its leader sets out with `+duty/go`.

- At a challenge everyone rolls once each round with `+duty/try <option>`. `+duty` lists the options:
  the trait each rolls, its difficulty and how many successes it still needs.
- `+duty/try improvise` is always there, so everyone can roll something. It is one step harder than
  the hardest option.
- An option that needs more successes than one round gave is rolled again: everyone rolls another round.
- Then the challenge has its outcome, and the party goes on. Steps nobody in the party has seen are
  favoured.
- At a narration, the leader goes on with `+duty/go`.
- `+duty/leave` leaves the party. The leader can roll for someone with `+duty/force <name>`, send
  someone away with `+duty/kick <name>`, or give up with `+duty/abandon`.

There is no time limit. When the leader leaves, the longest-standing member leads.

Example:

```
> +duty/try climb
[DUTY] Ana tries Climb the wall with Athletics at hard: 17 vs 15 Success
```

Output: a line to the whole party for each roll.
