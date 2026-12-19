![Sierra Nostalgia logo](logo.webp)

# Sierra Nostalgia

A dark portal theme inspired by late-1980s PC adventure games: a black and deep-blue interface, cyan borders, yellow accents, pixel lettering and an optional EGA picture treatment.

![Sierra Nostalgia on the portal home page](shots/home.webp)

*Home.*

![Sierra Nostalgia on Play](shots/play.webp)

*Play.*

## Installing

In Admin → Packages, find **Sierra Nostalgia**, review the plan and apply it. The theme is added to the theme picker; it does not change the game's default. Requires SharpMUSH 1.1.2 or later (package format 1.22).

Players can turn the image treatment off with **Image filters** in the account menu or their theme settings. Opening an image in a full-size viewer leaves the original artwork untouched.

## The picture treatment

The filter is based on the 16-color EGA palette and the two-color checkerboard technique used in early SCI adventure games. An approximation of the input color selects a precomputed pair of palette colors. A small amount of blue noise before that lookup softens abrupt transitions between pairs; the output is still restricted to those sixteen colors on opaque pixels.

Selection uses a compact luminance/orange-blue/green-magenta color index and two 256-entry lookup tables, not a per-pixel search across color pairs. An alternating two-pixel mask chooses the appropriate endpoint. The embedded SVG has thirteen filter primitives, with no JavaScript, game-specific image URLs, image-size assumptions, remote dependencies, or separately generated game artwork. The 32 × 32 threshold tile and 2 × 2 checkerboard are procedural and embedded in the stylesheet.

The theme uses the portal's `--image-filter` hook and covers ordinary inline images as well. On SharpMUSH versions where custom stylesheets are applied only to the overall page, a separately themed nested character can only receive the custom effect when the page theme also uses Sierra Nostalgia. This is a theme scoping limitation, not an image dependency.

## Verification


The same SVG filter was visually tested on portraits and room artwork in Chromium and used on a SharpMUSH 1.1.2 player beta. Browser captures confirmed that every opaque sampled artwork pixel was in the EGA palette. A local fixture also exercised the theme's image-filter switch and original-image viewer exclusion.

No softcode objects, commands, permissions, or game data are installed. This theme-only package uses the repository's manifest/files validation rather than in-game softcode command assertions.

## License

MIT. The theme and filter are original; no Sierra game assets or Blood of Dragons artwork are included.
