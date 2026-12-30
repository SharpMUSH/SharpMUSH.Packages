Building an encounter. `+enc/start` begins one in the room, and you run it; staff can run any.

- `+enc/bestiary <name, trait or hazard>[=<levels>]` lists the creatures and hazards in the game's books with their levels. Once characters have joined, it adds the XP each is worth against them and their budget. `=5` is one level, `=2-4` a range.
- `+enc/add <creature>[=<count>][ elite or weak]` adds up to 12 at a time. Elite gives +2 to AC, attacks, damage, saves, Perception and skills, more Hit Points by level, and a level more for XP; weak the opposite. `+enc/add Elite Goblin Warrior` works too. `+enc/add <player>/familiar` and `+enc/add <player>/companion` add a character's familiar or animal companion ([[+help pf2e/familiar|help:pf2e.pf2e/familiar]], [[+help pf2e/companion|help:pf2e.pf2e/companion]]).
- `+enc/add <hazard>` adds a hazard. A complex hazard rolls Stealth for initiative and takes turns; a simple hazard stays out of the turn order. Hardness comes off damage to either.
- `+enc/add <player>` adds a character, and `+enc/remove <who>` takes anyone out. When the one removed was acting, the next turn starts.
- `+enc` shows the threat, from GM Core's XP budget: each creature's and hazard's XP by its level against the characters' highest, against the budget for that many characters.

Example:

`+enc/bestiary troll`

Output:

```
Level  Name             Kind       XP
    5  Forest Troll     creature   30
   10  Troll Warleader  creature  160
For 3 characters at level 6: trivial 30, low 40, moderate 60, severe 90, and extreme 120 XP. The encounter has 54 XP.
```

**See also:** [[pf2e/enc/gm|help:pf2e.pf2e/enc/gm]] · [[pf2e/enc|help:pf2e.pf2e/enc]]
