This game keeps your Salvage Union pilot, mech and Union Crawler for you. `+help sheet`, `+help mech`, `+help check`, `+help crawler` and `+help encounter` explain each command in full.

## Your pilot

- `+sheet/chargen` lists the steps of making a pilot and their mech, and which are done.
- `+sheet/class <class>`, `+sheet/learn <ability>` and `+sheet/take <equipment>` build your pilot; `+sheet/callsign`, `/background`, `/motto`, `/keepsake` and `/appearance` write the details.
- `+sheet` shows your sheet; `+sheet/hp` and `+sheet/ap` keep count in play, and `+sheet/use <equipment>` spends a use.
- `+sheet/learn` after approval spends the Training Points staff award; `+sheet/training` lists each award and spend, and `+sheet/ledger` every entry that built your sheet. Staff can take an entry back.
- After a week of downtime, staff run `+sheet/downtime`: HP, AP, re-rolls and uses come back, and you may take one piece of equipment from the Armoury.

## Your mech

- `+mech/chassis <chassis>` and `+mech/install <system or module>` build it; a new pilot builds from Tech 1 parts within 20 scrap, chassis included.
- Once approved, `+mech/craft <part>` gets a new chassis, system or module from the Union Crawler for its Salvage Value in scrap.
- `+mech` shows it; `+mech/sp`, `/ep` and `/heat` keep count, `+mech/use` spends a use, and `+mech/vent` cools it.

## Rolling

- `+check [<ability, system or module>]` rolls the die on the Core Mechanic table, spending AP or EP.
- `+check/push` re-rolls for 2 Heat, then makes the Heat Check; `+check/reroll background` and `/reroll keepsake` use a re-roll, and `+check/motto <pilot>` lets another pilot re-roll.
- `+check/table <table>` rolls on a table.

## The Union Crawler

`+crawler` shows the crawler the pilots share: its type, Tech Level, bays, scrap in the hold and upkeep. `+crawler/unload` moves your mech's scrap into the hold, `+crawler/trade` trades it at the Trading Bay, and `+crawler/ledger` lists every change to it.

## Encounters

A fight, a salvage run or another scene can be an encounter with its own copy of each member's sheet. `+encounter/start [<title>]` starts one and makes you its GM; `+encounter/join` takes a copy of your sheet into it. While you are in the room where it runs, your HP, AP, mech, re-rolls and uses are that copy, so an encounter that runs for days changes neither your sheet nor another scene. When it ends, only what the GM kept with `+encounter/keep` is on your sheet.

Your active encounter is the one your commands use when you leave out the number. Starting or joining an encounter makes it active, and `+encounter/use <n>` picks another. To use a different one for a single command, put its number and a slash first, such as `+encounter 3` or `+encounter/hit 3/raider=2`; your active encounter does not change. `+encounter/list` shows the numbers.

The GM adds the Core Book's NPCs, vehicles, drones, Bio-Titans and enemy mechs with `+encounter/npc` (`+encounter/bestiary` lists them) and rolls their actions on the NPC Action table with `+encounter/act`, which takes a hit's damage from your copy. `+encounter/initiative` starts each round of Group Initiative and `+encounter/turn` marks your turn; `+encounter/hit` damages an NPC.

`+encounter/salvage` salvages what you wreck: a vehicle or drone breaks down into scrap, a mech rolls on the Mech Salvage table. Kept salvage puts scrap in the crawler's hold and parts on your mech's salvage, damaged until downtime repairs them in the Mech Bay; `+mech/install` fits them and `+mech/breakdown` turns them into scrap.

## Duties

Automated Duties roll on your own sheet, never on an encounter's copy.

---

*Salvage Union rules text from the Salvage Union (Unofficial) Foundry VTT system. Salvage Union is copyrighted by Leyline Press. See [[Salvage Union License Notice|help:salvage_union_license_notice]].*
