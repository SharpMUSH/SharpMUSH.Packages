Every player starts with the game's starter set of cards. Staff can give out more, and some games let
the winner take cards from the loser.

- `+nf/cards` lists your cards: their edges, tier and affinity, how many you have and which are in your
  hand of five. Lists give the edges top/right/bottom/left: `7/3/2/5` is 7 on top, 3 on the right, 2 on
  the bottom and 5 on the left.
- `+nf/card <card>` shows one card as a card: its name and tier on top, its picture in the middle (or its
  text art where pictures are not shown) with an edge on each side, its affinity at the bottom right,
  and how many you own under it.
- `+nf/deck` shows your hand of five. `+nf/deck <card>, <card>, ...` chooses it; name a card twice to
  take two copies. Places you leave empty, or cards you no longer have, are filled in with your
  strongest cards.

The portal page **Ninefold** shows your cards and lets you choose your hand there too.

Example:

`+nf/deck Kiln Hound, Reed Dancer, Brass Beetle`

Output: `[NINEFOLD] Done: Your hand is Kiln Hound, Reed Dancer, Brass Beetle, Pebble Golem and Cinder Newt.`
