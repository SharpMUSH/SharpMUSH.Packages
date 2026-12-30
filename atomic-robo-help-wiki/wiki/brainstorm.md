A brainstorm is the group working out what is going on, three facts and then a hypothesis.

- `+brainstorm/start <question>` begins one in the room: `+brainstorm/start Why are the ants giant?`
- `+brainstorm/join <aspect>` takes part, compelling one of your aspects for a fate point.
- `+brainstorm <skill>` rolls once a round. The first fact is against Good (+3), each after it against the last winning total.
- `+brainstorm/next` closes the round (whoever started it). `+brainstorm/fact <fact>` is how the winner states what they found.
- `+brainstorm` shows where it stands; `+brainstorm/stop` ends it.

A win is 1 victory, 2 with three shifts or more; a tie between winners is 1 between them, and a lone tie 1 at a cost. With 3 victories or more after the third fact, everyone rolls once more and the highest names the hypothesis with `+brainstorm/hypothesis <aspect>`: it is true, with a free invocation at 4 victories and two at 6. Fewer than 3 and it stays a mystery.

For example:

`+brainstorm/start Why are the ants giant?`

Output: `[SCIENCE] Alice starts a brainstorm: Why are the ants giant? Everyone taking part compels one of their aspects to join: +brainstorm/join <aspect>.`

**See also:** [[invent|help:atomic-robo.invent]]
