# Radio in Play

This package lists the [`radio`](../radio/) frequencies on the web portal's Play page, in a **Radio** section below the channels. A player uses a frequency there as they use a channel:

- Each frequency they are tuned in to is a row, with the number of lines they have not read.
- Opening one shows what was said, who is listening, and a box to talk in.
- **Browse** lists every frequency they may tune in to, with a switch to tune in or out and a bell to gag it.
- Right-clicking a row offers who is listening, gag and leave.

Everything runs the `+radio` command a player would type, so locks, titles and alteregos work the same, and a refusal is shown with its reason. A line spoken under an alterego does not say who spoke, unless the game turned on `+config radio/real-names`.

Install it with `radio`. It has no commands and no settings of its own. It needs `comm-feed` 1.6, which comes with SharpMUSH.
