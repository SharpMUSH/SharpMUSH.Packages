# Cursor Pack

Nine cursors for the current menu line, any theme can pick in the theme editor's Current line setting. Each is drawn
in the theme's accent beside the line, which steps in to make room for it.

| Choice | What it is |
|---|---|
| Star | A four-pointed star |
| Dart | A notched arrowhead |
| Chevrons | Two chevrons leading into the line |
| Gem | A cut diamond whose facets show the line behind |
| Play | A rounded triangle, like a play button |
| Blade | A short sword, its point at the line |
| Quill | A feather quill, its nib at the line |
| Wand | A wand with a sparkling star at its tip |
| Moon | A crescent moon |

Each choice is a stylesheet (`star.css`, `dart.css`, ...) that applies only while a theme picks it, and a picture in
`images/` the cursor is cut from, so it takes each theme's accent. To make a cursor move, pick a motion for it too,
such as Nudge or Pulse from [Motion Pack](../motion-pack/). The drawings are original to this package.

## Installing

Admin → Packages, find **Cursor Pack**, review and apply. In Admin → Themes, the Current line menu then offers the
nine cursors under **Cursor Pack**, after the built-in ones. Pick one in a theme of the game's own and save; a built-in theme can't be
changed, so **Duplicate** it first.

A theme saves a cursor with the package in front, such as `cursor-pack/star`, so another pack's star never clashes
with this one. A theme package that uses one names `cursor-pack` under `depends`.

A new version of the package replaces its choices. Uninstalling removes them, and a theme that used one shows
Standard. The uninstall prompt names those themes.

A theme package can use these cursors too, once this package is installed; it names `cursor-pack` under `depends`.

Needs SharpMUSH 1.2.4 or later (package format 1.32).
