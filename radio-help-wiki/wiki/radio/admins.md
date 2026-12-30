A frequency's admins run it. A radio admin, the `radio-admin` role, runs every frequency and creates new ones.

- `+radio/create <name>[=<category>]` creates a frequency, with you as its first admin. A name is up to 30 letters, digits, spaces, dots and dashes, or as many as the `name-length` setting allows. Radio admins may, and whoever else the `create-lock` setting lets.
- `+radio/rename <frequency>=<name>`, `+radio/category <frequency>=<category>` and `+radio/desc <frequency>=<text>` change how it is listed. Renaming keeps everything said on it.
- `+radio/delete <frequency>` deletes it, with everything said on it, once you confirm by typing its name after `=`.
- `+radio/modadd`, `+radio/modrem`, `+radio/admadd` and `+radio/admrem <frequency>=<player>` change who moderates and runs it.

## Colour

`+radio/options <frequency>/color=<colour>` gives a frequency its colour: a theme colour such as `info`, `primary` or `success`, a colour such as `+red` or `#ff8800`, or ansi() codes such as `hg`. Everyone sees its name in that colour, except a player who chose another with `+radio/color`. Leave the part after `=` empty to put back the game's own colour.

## Locks

`+radio/lock <frequency>/talk=<lock>` decides who else may tune in and speak; with no talk lock, everyone but guests may. A talk lock does not let guests in: put a guest on the members list, or let guests on the radio with `+config radio/guests=yes`. `/moderate` and `/admin` decide who else moderates and runs it; by default the wizard role and radio admins do, and radio moderators moderate. Being on a list always passes its lock. `+radio/unlock <frequency>/talk` puts back the default. Any lock works, such as `role^police` or `perm^softcode.radio.admin`.

## What it keeps

`+radio/options <frequency>/keep=<lines>` sets how many lines a frequency keeps for recall, 500 unless set. `/age=30d` drops lines older than that, and `/length=<characters>` refuses longer messages. Leave the part after `=` empty to put back the default.

**See also:** [[radio|help:radio.radio]] · [[radio/moderators|help:radio.radio/moderators]]
