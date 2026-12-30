A card keeper (the `softcode.ninefold.admin` permission, held by wizards and the Card Keeper role) keeps the cards.
The portal's Ninefold page edits cards, pictures and rule sets; giving out cards, the log and ending
games are commands.

- `+nf/grant <player>=<card>[,<count>]` gives a player cards; `+nf/revoke <player>=<card>[,<count>]`
  takes them back. Both are recorded: `+nf/log [<player>]` shows the last 20 changes.
- `+nf/collection <player>` shows a player's cards.
- `+nf/new <name>=<top> <right> <bottom> <left>` makes a card. Edges are 1 to 9 or A.
- `+nf/set <card>/<field>=<value>` changes one: `name`, `short` (the name on the board, 5 letters),
  `edges`, `tier` (1 to 5), `affinity`, `starter` (copies every new player starts with), `image` (a
  picture's address), `art` (text art, `%r` between lines) or `ascii` (the same art in ASCII, for clients
  without UTF-8; empty folds `art` to ASCII). In art, type `\\` for a backslash and `%b` for a space
  at the start of a line or after another space; the portal's editor takes art as typed.
- Art fits the art box, 32 characters by 16 lines unless the Ninefold settings change it, and is centred
  in it. A client that shows pictures shows the card's picture in the box instead.
- `+nf/delete <card>=yes` removes a card and every copy players hold.
- `+nf/games` lists the games being played; `+nf/end <game>` stops one without paying its stakes.

A card keeps its number when it is renamed, so what players hold never breaks.

Example:

`+nf/grant Ann=Night Queen`

Output: `[NINEFOLD] Done: You give Ann 1 copy of Night Queen. They have 1 now.`
