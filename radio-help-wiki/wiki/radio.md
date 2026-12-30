The radio is a set of **frequencies**. Tune in to one and you hear everything said on it, wherever you are, and you can speak on it yourself.

- `+radio` lists the frequencies you can tune in to, a screen at a time: `+radio/2` is the second page.
- `+radio/join <frequency>` tunes in, and `+radio/leave <frequency>` tunes out. `/on` and `/off` do the same.
- `+radio <frequency>=<message>` speaks. Start the message with `:` to pose or `;` to pose without a space.
- `+radio/recall <frequency>[=<lines>]` shows what was said last and when, 50 lines unless you ask for another number. A long recall comes a screen at a time, the newest first: `+radio/recall/2 <frequency>` shows the lines before.
- `+radio/who <frequency>` names the players listening to it.
- `+radio/examine <frequency>` shows a frequency, who is listening, and your settings on it.

You only have to type enough of a frequency's name to tell it from the others you are tuned in to: `+radio pol=Unit 4, respond.`

## Short aliases

`.<frequency> <message>` speaks on a frequency you are tuned in to, the way `+<channel>` does on a channel. Type its name without the spaces, or enough of the start of it to tell it from your other frequencies: on Wild and Police, `.wild`, `.wi` and `.w` all mean Wild.

`+radio/alias <frequency>=<name>` gives a frequency a short name of your own: one word of letters, digits, dots and dashes. After `+radio/alias Harbor Watch=hw`, `.hw` means Harbor Watch, and so does `hw` in every other `+radio` command you type. Only you can use it. `+radio/alias` lists the short names you have, and `+radio/alias Harbor Watch=` takes that one away. A short name can't already mean another of your frequencies. `/shortname` does the same as `/alias`.

Your own short name wins, then a name typed in full: `.ops` is Ops even when you are on Opsec too. A start that fits more than one sends nothing and says which it could be: `'.op' could be Ops or Opsec.`

Example:

`.w :waves.`

Output: `<Wild> Grave waves.`

## Your settings

- `+radio/gag <frequency>` stops what you hear on it until you `+radio/ungag` it or disconnect. `+radio/gag all` gags every frequency.
- `+radio/title <frequency>=<title>` puts a title before your name on that frequency.
- `+radio/alterego <frequency>=<name>` speaks under another name there, such as a callsign. What you said keeps that name in the recall. On a game that shows real names, listeners see `Nightowl (Mira)`, and the command says so.
- `+radio/color <frequency>=<colour>` shows that frequency's name in a colour of your choosing, in place of the one its admins gave it: a theme colour such as `info`, `primary` or `success`, which follows your `@theme`, a colour such as `+red` or `#ff8800`, or ansi() codes such as `hg`. See `help tone()` and `help ansi()`.

Leave the part after `=` empty to clear a setting.

**See also:** [[radio/moderators|help:radio.radio/moderators]] · [[radio/admins|help:radio.radio/admins]]
