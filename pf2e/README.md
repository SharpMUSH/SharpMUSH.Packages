![Pathfinder 2e rules logo](logo.webp)

# Pathfinder 2e rules

Pathfinder Second Edition in softcode, with the rules of Player Core, Player Core 2, GM Core and Monster Core read
the way Foundry VTT's pf2e system reads them. Players build a character one choice at a time and play it with
checks, Strikes and spells; GMs run fights from the bestiary, hand out treasure and award experience. Every
character sheet is a ledger: each choice is an entry, and nothing is overwritten.

![Ashe's level 1 dwarf fighter: defences, skills, strikes, gear and feats](shots/sheet.webp)

*A level 1 dwarf fighter made with `+build`, shown with `+sheet`.*

![Ashe strikes a goblin warrior twice, then the encounter with its threat and initiative](shots/encounter.webp)

*`+enc/strike` in an encounter built with `+enc/add Goblin Warrior=2`.*

## For players

- `+build` makes your character, one step at a time, each step naming the command that fills it: ancestry,
  heritage, background, class, attribute boosts, skills, feats and starting gear. `+build/level` and
  `+build/upgrade` spend the experience and money staff award.
- `+sheet` shows the sheet, `+check <statistic>` rolls against it, and `+toggle` turns situational feats on and
  off. `+hero` spends Hero Points.
- Casters use `+spells`, `+prepare` and `+cast`; `+rest` begins a new day. `+alchemy` makes items from a formula
  book, `+familiar` and `+companion` look after familiars and animal companions, and `+deity` lists the game's
  deities.
- `+downtime` spends downtime days on Earn Income, Crafting, Learn a Spell and Retraining. `+loot` is the treasure,
  stash or shop in a room, and `+identify` works out a magic item.
- `+explore`, `+challenge` and `+recall` cover exploration, skill challenges and Recall Knowledge, and `+dc` gives
  the DC for a task of a level.

## For GMs and staff

- `+enc` runs a fight: `+enc/start`, `+enc/add` for creatures from the bestiary (elite and weak too), hazards and
  players, `+enc/init`, `+enc/next`, `+enc/strike` and the rest. Each character plays from a copy of their sheet,
  and the GM keeps the results with `+enc/keep`. `+enc/award` gives the encounter's experience.
- `+pf2e/award <players>=<amount> <unit> <reason>` gives experience, money or downtime days, written to the
  player's ledger of it with the reason. `+pf2e/ledger` reads the ledgers.
- `+pf2e/time` keeps the world clock that immunities and durations run on.
- `+config pf2e/variants=<rules>` turns on GM Core's variant rules: free archetype, Automatic Bonus Progression,
  gradual boosts, stamina and proficiency without level.
- The permission `softcode.pf2e.staff` sees and changes any character's sheet; wizards and royalty hold it.

## The rules content

The ancestries, classes, feats, spells, equipment, creatures and the rest are Foundry's own data, read from the
[`pf2e-feed`](../pf2e-feed/) folder of this repository. After installing, a staff member runs `+pf2e/update` once
to read it in; the game needs to reach GitHub for that. Run it again to pick up a newer feed. The feed holds only
ORC-licensed material; see [`pf2e-feed/NOTICE.md`](../pf2e-feed/NOTICE.md).

## Add-ons

| Package | Adds |
|---|---|
| [`pf2e-help`](../pf2e-help/) | the `+help pf2e` topics |
| [`pf2e-config`](../pf2e-config/) | the settings in `+config pf2e` |
| [`pf2e-portal`](../pf2e-portal/) and [`pf2e-app`](../pf2e-app/) | the sheet as a page in the portal |
| [`duties-pf2e`](../duties-pf2e/) | a Duties roll provider called `pf2e` |
| [`pf2e-remaster`](../pf2e-remaster/) | the rules as more than four thousand wiki pages |

Not published, endorsed or approved by Paizo. Pathfinder is a trademark of Paizo Inc.
