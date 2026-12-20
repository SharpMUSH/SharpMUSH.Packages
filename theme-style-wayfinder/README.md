# Wayfinder Styles

A theme style package: four choices for the theme editor's style settings, for any theme the game makes.

| Setting | Choice | What it does |
|---|---|---|
| Selection | Star | A four-pointed star in the accent beside the current menu line |
| Motion | Nudge | Cards rise, and the current line's marker nudges back and forth toward it, as a pointer does |
| Motion | Pulse | Cards rise, and the current line's marker swells and settles slowly |
| Motion | Glide | Cards and menu lines glide in from the left as a page opens; nothing loops |

Each choice is a stylesheet (`star.css`, `nudge.css`, `pulse.css`, `glide.css`) that applies only while a theme picks it. The star
is a picture (`images/star.svg`) the marker is cut from, so it takes each theme's accent. Nudge, Pulse and Glide stop when a
player turns on Reduce motion, as every theme's motion does. The art is original to this package.

## Installing

Admin → Packages, find **Wayfinder Styles**, review and apply. In Admin → Themes, the Selection and Motion menus then
offer the new choices, marked with the package. Pick one in a theme of the game's own and save; a built-in theme
can't be changed, so **Duplicate** it first.

A new version of the package replaces its choices. Uninstalling removes them, and a theme that used one shows the
setting's default: Standard for Selection, Calm for Motion. The review screen names those themes first.

A theme package can use these choices too, once this package is installed; it names `theme-style-wayfinder` under
`depends`.

Needs SharpMUSH 1.2.4 or later (package format 1.32).
