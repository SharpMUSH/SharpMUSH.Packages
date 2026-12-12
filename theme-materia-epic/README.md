# Materia Epic

A theme package: one dark portal theme after late-1990s console role-playing game menus.

| Theme | Mode | Look |
|---|---|---|
| Materia Epic | dark | Blue menu windows lit from their four corners in a turned silver rim, a pointing-hand cursor on the current line, orb meters, and a green current rising through a night of dark towers with glowing orbs drifting past |

The theme uses the portal's own style choices for the window fill (`material: gradient`), the rim (`frame: bevel`),
the cursor (`selection: hand`) and the meters (`meters: orbs`); any other theme can take those too. Its stylesheet
(`materia-epic.css`) adds the background picture (`images/reactor-night.svg`), turns the sidebars, page titles and
filled buttons into windows, puts a hard drop shadow under menu text, sets card titles in label cyan and draws
separators as a silver bar.

## Installing

Admin → Packages, find **Materia Epic**, review and apply. The theme appears in every character's theme menu without
a reload, and in Admin → Themes with a **Package** tag. To make it the game's dark default, choose it there.

Needs SharpMUSH 1.2.1 or later (package format 1.22, and the four style choices above).

## Changing it

The installed theme is read-only. **Duplicate** it in Admin → Themes to make the game's own copy, and change that.
The window colours are the theme's `surface-2` (top left), `surface` (top right), `surface-3` (lower left) and
`rail-bg` (lower right).

## Licence

MIT, art included. The window fill, rim and separator colours follow materia-ui (MIT, Bruce Blay); the art, the
pointing hand and the orbs are original to SharpMUSH.
