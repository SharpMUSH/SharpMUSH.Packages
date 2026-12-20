![Materia Epic logo](logo.webp)

# Materia Epic

A theme package: one dark portal theme after late-1990s console role-playing game menus.

![Materia Epic on the portal home page](shots/home.webp)

*Home.*

![Materia Epic on Play](shots/play.webp)

*Play.*

| Theme | Mode | Look |
|---|---|---|
| Materia Epic | dark | Blue menu windows lit from their four corners in a turned silver rim, a pointing-hand cursor that nudges at the current line, orb meters, and light flowing up a green current through a night of dark towers, with wisps rising off it and glowing orbs drifting past |

The theme uses the portal's own style choices for the window fill (`material: gradient`), the rim (`frame: bevel`),
the cursor (`selection: hand`) and the meters (`meters: orbs`), and the cursor's nudge (`motion: nudge`) from
[Wayfinder Styles](../theme-style-wayfinder/), which must be installed first; any other theme can take those too. Its stylesheet (`materia-epic.css`) adds the background: the night (`images/reactor-night.svg`: far skylines, a lit district, the reactor tower; the current rises from somewhere below), orbs that drift
up and down (`images/orbs.svg`), three steady streams of light rising from the current's source and wiggling as
they climb (`images/stream.svg`: a few dotted paths whose dots CSS carries up them while the paths wiggle; still as `images/stream-still.svg`), passing behind the towers (`images/skyline-cut.svg`),
wisps rising off it and a glow that slowly breathes at its foot. The background stands still under reduced motion and the portal's Reduce motion
setting. The stylesheet also turns the sidebars, page titles and filled buttons into windows, puts a hard drop shadow under menu text, sets card titles in label cyan and draws
separators as a silver bar.

## Installing

Install **Wayfinder Styles** first: until it is installed, Materia Epic's review is blocked. Then, in Admin → Packages,
find **Materia Epic**, review and apply. The theme appears in every character's theme menu without
a reload, and in Admin → Themes with a **Package** tag. To make it the game's dark default, choose it there.

Needs SharpMUSH 1.2.4 or later (package format 1.22, and the five style choices above) and Wayfinder Styles.

## Changing it

The installed theme is read-only. **Duplicate** it in Admin → Themes to make the game's own copy, and change that.
For a cursor that holds still, set the copy's Motion to Calm.
The window colours are the theme's `surface-2` (top left), `surface` (top right), `surface-3` (lower left) and
`rail-bg` (lower right).

## Licence

MIT, art included. The window fill, rim and separator colours follow materia-ui (MIT, Bruce Blay); the art, the
pointing hand and the orbs are original to SharpMUSH.
