NPCs don't roll. A threat is a clock the members fill to overcome it, with the risk and effect of acting against it. A danger clock is filled by complications.

- `+encounter/threat <threat>` brings in a copy of a threat from `+threat`. A second copy is numbered: `Dockside thugs 2`.
- `+encounter/threat <name>=<segments> <risk> <effect>` makes one for this encounter alone: `+encounter/threat Crane=4 low great`.
- `+encounter/danger <name>=<segments>` starts a danger clock: `+encounter/danger Alarm=4`.
- `+encounter/tick <name>[=<n>]` fills segments by hand, or empties some with a number below 0.
- `+encounter/dismiss <name>` takes one out.
- `+check <action>=vs <threat>` rolls against a threat with its risk and effect, unless you name others before `vs`. A success or a partial success ticks it 1, 2 or 3 for a limited, standard or great effect, and a critical one more. A full clock is overcome.

Each encounter keeps its own copy, so changing a threat in `+threat` changes no encounter. The GM sees each threat's description and moves in `+encounter`.

For example:

`+check shoot=vs dockside thugs 2`

Output: `[SHEET] Bob rolls Shoot (moderate risk, standard effect): 2d6kl1[5, (6)] = 5: a partial success, consequence 2. +1 momentum (3). (roll 39) +2 on Dockside thugs 2 [##....] 2/6 (moderate risk, standard effect).`
