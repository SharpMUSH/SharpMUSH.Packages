`+encounter` draws the battle screen:

- The top window has the GM, whose turn it is, and the battlefield: foes above, the party below on the right.
- The Foes window has each foe's level, rank and whether it is in crisis. Its GM sees HP and MP bars and Ultima Points instead.
- The Party window has each member's HP and MP bars, IP, status effects and turn. `>` marks whoever can act now.
- On your turn a window lists your commands. On the foes' turn the GM gets theirs.

On the battlefield a character is drawn as their `IMAGE` picture and a foe as its picture. A client that cannot show pictures gets the foe's text art, else the name. Anyone with no picture and no art is their name in brackets. Foes out of the fight leave the battlefield.

- `+foe/picture <foe>=<address>` gives a foe in the encounter a picture, an https:// address or a site path. Nothing after `=` takes it off.
- `+foe/art <foe>=<text>` gives it text art, with `%r` between lines.
- Staff set both for a bestiary entry with `+config fabula/foes/<key>/picture=<address>` and `/art=<text>`.

For example:

`+foe/picture imp b=/assets/foes/imp.png`

Output: `[SHEET] Done: Bramble Imp B has that picture on the battle screen. A client that cannot show pictures draws its name: +foe/art <foe>=<text> gives it art.`
