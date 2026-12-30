A character with a weird mode may make any stunt a mega-stunt, with more than one benefit.

- `+sheet/stunt <slot>=<text>` writes the stunt first.
- `+mode/mega <slot>=<benefits>` gives it that many benefits, 1 to 10: `+mode/mega 2=3`. Leave the number out to make it a plain stunt again.
- `+mode/weakness <slot>=<number>` counts the weaknesses and costs you chose for it; each takes one benefit off the bill.
- `+mode/reserve` adds up what everyone in the room puts into the GM's fate point reserve.

Your stunt slots cover one benefit each. Every benefit beyond them, less your chosen weaknesses, adds a fate point to the GM's reserve while you are in the scene.

For example:

`+mode/mega 1=2`

Output: `[SCIENCE] Done: Stunt 1 on Bob's sheet is a mega-stunt with 2 benefits. Their stunts add nothing to the GM's fate point reserve.`
