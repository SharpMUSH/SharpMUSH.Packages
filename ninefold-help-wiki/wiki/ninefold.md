**Ninefold** is a card game for two, in the spirit of the card games tucked inside classic JRPGs. Each
player brings a hand of five cards. A card has four edges, top, right, bottom and left, each 1 to 10
(10 is shown as A).

Players take turns putting a card on an empty square of a three-by-three board. A card takes every
touching card of the other player's colour whose facing edge is lower: it turns to the player's colour.
When the board is full, each player scores the cards of their colour on the board and the one left in
their hand. The higher score wins.

- `+nf/challenge <player>` challenges someone in the room. They answer `+nf/accept` or `+nf/decline`,
  and you can take it back with `+nf/withdraw`. The player who accepts goes first.
- `+nf` or `+nf/board` shows the game: the board, the score, the rules and your hand.
- `+nf/play <card>=<square>` puts a card down. Give the card by its number in your hand or its name.
  Squares are 1 to 9, left to right from the top.
- `+nf/forfeit` gives the game up. The other player wins.

`+ninefold` is the same command as `+nf`.

Example:

`+nf/play 2=5`

Output: `[NINEFOLD] Ann plays Kiln Hound on square 5. It takes Hollow Crow.`
