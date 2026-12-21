# Motion Pack

Three motions any theme can pick in the theme editor's Motion setting.

| Choice | What it does |
|---|---|
| Nudge | Cards rise, and the current line's cursor nudges back and forth toward it, as a pointer does |
| Pulse | Cards rise, and the current line's cursor swells and settles slowly |
| Glide | Cards and menu lines glide in from the left as a page opens; nothing loops |

Each choice is a stylesheet (`nudge.css`, `pulse.css`, `glide.css`) that applies only while a theme picks it. All three
stop when a player turns on Reduce motion, as every theme's motion does. Nudge suits a pointing cursor, such as the
hand or one from [Cursor Pack](../cursor-pack/); Pulse suits the star.

## Installing

Admin → Packages, find **Motion Pack**, review and apply. In Admin → Themes, the Motion menu then offers the three
choices under **Motion Pack**, after the built-in ones. Pick one in a theme of the game's own and save; a built-in theme can't be changed,
so **Duplicate** it first.

A new version of the package replaces its choices. Uninstalling removes them, and a theme that used one shows Calm.
The uninstall prompt names those themes.

A theme saves a choice with the package in front: `motion-pack/nudge`, `motion-pack/pulse` or `motion-pack/glide`.
A theme package can use these choices too, once this package is installed; it names `motion-pack` under `depends`.
[Materia Epic](../theme-materia-epic/) does, for its cursor's nudge.

Needs SharpMUSH 1.2.4 or later (package format 1.32).
