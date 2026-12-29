# Tabletop: d20 sheet

Plays the [`sheet-d20`](../sheet-d20/) sheet on a tabletop, the games with tokens on the World map that come with
SharpMUSH (the `tabletop` package). A bridge between the two.

- **Hit points and conditions.** A character's token shows the hit points on their sheet, or on their copy in an
  encounter once they are in one. Any other token is the foe of the encounter with the same name: call it `Goblin 1`,
  as `+foe` does. Point at a condition to read the rounds it has left.
- **Menus.** Right-click a token to change its hit points or give it one of the fourteen conditions of the d20 rules. In
  an encounter these are `+foe/damage`, `+sheet/heal`, `+encounter/condition` and so on, so the encounter and the tabletop
  always say the same. The commands name the token's encounter, as in `+foe/damage 3/Goblin 1=5`, so they change the right
  one whichever encounter is active for you. Without an encounter, the tabletop keeps the conditions itself.
- **Turns.** `+tabletop/turns` puts tokens in the encounter's initiative order. A token outside the encounter rolls
  1d20 plus Dexterity, or 1d20 without a sheet. After that `+tabletop/next` and `+encounter/next` pass the same turn:
  whichever is used, the other follows, and conditions count down once. Tokens outside the encounter take their turns in
  between, and when the only combatant's turn comes back, a new round begins in the encounter.
- **Buttons.** In an encounter, a character's token has **Attack (Strength)** and **Attack (Dexterity)**, which roll
  `+check` against its target's armor class. A foe's token has **Attack**, which rolls `+foe/attack`.
  Players have buttons on their own token, and whoever runs the encounter on the foes'.

A stage goes with the encounter its storyteller runs. If they run several, it is their active one, the one
`+encounter/use` says, or else the last one they started. So two storytellers of one tabletop can run two encounters, each
on a stage of their own, and play in each other's. Looking at another one, as with `+encounter 5`, changes nothing here.

`` DATA`ATTACKS `` on **Tabletop D20 Rules** lists the traits characters attack with, `str dex` at first.
`` DATA`CONDITIONS `` lists the conditions of the menu, as JSON.

A bar or a condition set by hand with `+tabletop/bar` or `+tabletop/condition` shows in place of the sheet's one of the same
name.
