`+cast <spell>[ at <rank>][ with <n> actions][ as <form>][ on <item>][ from <staff>][=<targets>]`

- A spell attack rolls against each target's AC with your multiple attack penalty; a save is rolled for each target against your spell DC, with the damage of a basic save.
- The damage is rolled once for every target, with what your feats and effects add to spell damage, such as a status bonus to damage.
- Heal and Harm heal allies and harm foes. Name targets with commas, or `foes`, `characters` or `everyone`.
- A spell that brings an effect, such as Animal Form, Mystic Armor or Bless, gives it to an ally you name, or you. Name the form when there are several: `+cast animal form as ape`. A spell on a weapon, armor or shield, such as Runic Weapon or Precious Metals, goes on the target's item you name, or on the only one that fits: `+cast precious metals as silver on longsword=Amiri`. A battle form gives its Strikes, AC, skills and Speed until it ends. A spell whose effect depends on the target's save or the spell attack roll, such as Leaden Steps or Tangle Vine, gives each target the effect for its own result; the conditions an effect brings, such as encumbered, come and go with it. A spell that brings no effect gives the target the conditions its text names for the result: Fear makes a target that fails frightened 2. A spell that counteracts names what: `+cast dispel magic on leaden steps=<target>` rolls the counteract check against that effect, affliction or condition and ends it when the check beats its rank. A condition no effect grants takes the DC of what caused it: `+cast clear mind on frightened vs 20=<target>`.
- `+cast breathe fire from staff of fire=<targets>` casts from the staff you hold a spell on its list and your tradition's, at its rank on the list, spending that many charges (a cantrip none). A staff has charges equal to your highest spell rank each day. A spontaneous caster adds `with a slot` to spend one charge and a slot of the spell's rank.
- A sustained spell's effect lasts until the end of your next turn. `+act sustain` (one action, once a turn, not on the turn you cast) keeps each of yours going to the end of your next turn; one not sustained ends.
- Outside an encounter `+cast` spends from your sheet's day and heals the characters you name.

Example:

`+cast force barrage with 3 actions=Goblin Warrior`

Output:

```
[PF2E] Ezren casts Force Barrage (rank 1, 3 actions; 1 more prepared at rank 1) on Goblin Warrior.
Damage 3d4[3, 1, 2] + 3 = 9 force.
Goblin Warrior takes 9 damage and is down.
```

**See also:** [[pf2e/spells|help:pf2e.pf2e/spells]] · [[pf2e/enc|help:pf2e.pf2e/enc]]
