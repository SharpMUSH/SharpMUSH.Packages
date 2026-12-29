# Radio in Play

This package lists the [`radio`](../radio/) frequencies on the web portal's Play page, in a **Radio** section below the channels. A player uses a frequency there as they use a channel:

- Each frequency they are tuned in to is a row, with the number of lines they have not read.
- Opening one shows what was said, who is listening, and a box to talk in. A player with a title or an alterego there sees the name they speak under above the box.
- **Browse** lists every frequency they may tune in to, with a switch to tune in or out and a bell to gag it.
- Right-clicking a row offers who is listening, gag and leave.
- **New group**, under Browse, puts several frequencies and channels in one view, each in its own colour.
- The **Hide channel and Radio messages** button in Play's settings leaves channel and radio lines out of the main output. Each line stays in its own frequency's view.

Everything runs the `+radio` command a player would type, so locks, titles and alteregos work the same, and a refusal is shown with its reason. A line spoken under an alterego does not say who spoke, unless the game turned on `+config radio/real-names`.

A player who may not tune in to any frequency, such as a guest, has no Radio section.

Install it with `radio`. It has no commands and no settings of its own. It needs `comm-feed` 1.6, which comes with SharpMUSH.
