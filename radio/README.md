![Radio logo](logo.webp)

# Radio

Frequencies players tune in to and speak on from anywhere on the grid, with recall of what was said, titles and
alter egos, moderators and admins, and locks of their own. Built on `@feed`: the engine keeps each frequency's
lines and listeners, and this package keeps the names, lists and rules.

![Lines on Harbor Watch, the frequency list, and a recall of Harbor Watch](shots/radio.webp)

*Talking on a frequency, `+radio` listing the frequencies, and `+radio/recall`.*

## For players

- `+radio` lists the frequencies you can tune in to; `+radio/join <frequency>` and `+radio/leave <frequency>`
  tune in and out.
- `+radio <frequency>=<message>` speaks, and `.<frequency> <message>` is the short form. Start the message with
  `:` or `;` to pose. A frequency's name only needs enough letters to tell it from the others you are on.
  In the short form, leave out the spaces in its name: `.HarborWatch hello`.
- `+radio/alias <frequency>=<name>` gives a frequency a short name of your own: after `+radio/alias Harbor Watch=hw`,
  `.hw hello` speaks on Harbor Watch.
- `+radio/recall <frequency>[=<lines>]` shows what was said last and when, 50 lines unless you ask for another number.
- `+radio/gag`, `+radio/title`, `+radio/alterego` and `+radio/color` set how a frequency looks and sounds to you,
  and the name you speak under there.

## For the people who run it

- Radio admins create frequencies with `+radio/create`. `+config radio/create-lock=role^approved` lets every approved
  player do it too. Whoever creates one is its first admin.
- A frequency's admins run it: `/rename`, `/category`, `/desc`, `/delete`, and who moderates and
  runs it with `/modadd`, `/modrem`, `/admadd` and `/admrem`.
- Moderators keep order: `+radio/restrict <frequency>=<player>/<duration>` stops someone speaking, and
  `/memadd` puts a player on a frequency's members list.
- `+radio/options <frequency>/color=<colour>` gives a frequency its colour. A player who chose one with
  `+radio/color` keeps theirs.
- `+radio/lock <frequency>/talk=<lock>` decides who else may tune in and speak; members always may. `/moderate`
  and `/admin` locks decide who else moderates and runs it.
- `+radio/options <frequency>/keep=<lines>` sets how many lines it keeps for recall (500 unless set), `/age` drops
  older lines, and `/length` refuses longer messages.
- Guests may not use the radio, unless they are on a frequency's members list or `+config radio/guests=yes` lets them
  use it as players do. Closing it again takes out every guest who is not on a list.
- Each line starts with the frequency's name as `=<Harbor Watch>=`, where a channel's is `<Public>`.
  `+config radio/frame=<*\%0*>` writes it as `<*Harbor Watch*>` instead: `%0` is where the name goes, typed `\%0` in a command.
- `+config radio/real-names=yes` shows the speaker's own name beside an alterego, as in `Nightowl (Mira)`.

Two roles come with it: **Radio Admin** (`radio-admin`) creates frequencies and runs every one, and **Radio
Moderator** (`radio-moderator`) moderates every one. Wizards can do both.

## Add-ons

| Package | Adds |
|---|---|
| [`radio-help`](../radio-help/) | the `+help radio` topics |
| [`radio-config`](../radio-config/) | the settings in `+config radio` |
| [`groups-radio`](../groups-radio/) | `+group/frequency`, which gives a group from the `groups` package a frequency of its own |
| [`radio-play`](../radio-play/) | the frequencies in the web portal's Play page, beside the channels |
| [`radio-scene`](../radio-scene/) | `+radio/log`, which puts what a player hears on a frequency into the scene they are in |
