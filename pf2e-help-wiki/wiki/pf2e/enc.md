`+enc` runs a fight in the room. The encounter keeps its own copy of everyone in it: hit points, conditions, dying and the consumables used never touch a sheet, and the encounter stays as it is, across days, until whoever runs it ends it. The GM's commands are in [[+help pf2e/enc/build|help:pf2e.pf2e/enc/build]] and [[+help pf2e/enc/gm|help:pf2e.pf2e/enc/gm]].

## Taking part

- `+enc/join` puts your character in.
- `+enc` shows the order, hit points, conditions and the threat. A creature shows only how hurt it looks.
- `+enc/init <your name>=<skill>` rolls your initiative with a skill. Otherwise it is Perception, or Stealth when Avoiding Notice, with +1 when a Scout is with you.
- `+enc/look` shows your statistics as the encounter has them, conditions counted; `+enc/look <who>` another character's.

## On your turn

- `+enc/strike <target>[=<Strike>]`: a Strike against the target's AC, with the multiple attack penalty. A hit deals damage, doubled on a critical hit, and weaknesses, resistances and immunities count the way Foundry applies them: each damage type on its own, with exceptions such as physical except silver, resistance doubled against non-magical damage, the weapon's material and runes, holy and unholy, and vitality and void that only harm some creatures. Damage dice and changes from feats and effects count too, such as deadly and fatal dice, precision damage against an off-guard target, or a die size raised. The line shows the formula that was rolled, such as `2*(1d10+4)+2d10 piercing, 2d10 bleed`.
- `+enc/check <who>=<statistic> [vs <DC>]`: a check or save with your conditions.
- A note that follows a Strike, a save or `+act` may link an effect, such as Sympathetic Strike's. The encounter puts the ones it can on whoever they are for, with the outcome you rolled: Sympathetic Strike, Exemplary Finisher, Distracting Feint, Panache and Revel in Retribution's temporary Hit Points. For any other, the line ends with the GM's `+enc/effect` for it, as it asks a choice or a condition the encounter does not test. After `+enc/check` every one is offered that way.
- `+enc/toggle [<who>:]<name>[=<choice>]`: a toggle in the encounter's copy, as [[+help pf2e/toggle|help:pf2e.pf2e/toggle]] has it.
- `+enc/save <who>=<save> vs <DC> [<damage>]`: a save for everyone named, such as a spell's targets. Name several with commas, or `foes`, `characters` or `everyone`. With damage it is a basic save from one roll: none on a critical success, half on a success, double on a critical failure.
- `+enc/use <item>`: drinks, eats or uses a consumable from the encounter's copy, or an item you made today. A healing item heals, and a mutagen or elixir gives its effect. An oil or talisman goes on the item you name: `+enc/use oil of potency on longsword`. `+enc/act` takes `on <item>` the same way.
- Bombs and versatile vials are Strikes: `+enc/strike <target>=<bomb>` throws one and uses it up. A hit adds the splash and persistent damage; a failure still splashes the target.
- `+cast <spell>=<targets>` casts from the encounter's copy of your day: [[+help pf2e/spells|help:pf2e.pf2e/spells]].
- `+act <action> <target>`: an action such as Trip, Grapple or Demoralize, rolled against the target's DC with its outcome applied: [[+help pf2e/act|help:pf2e.pf2e/act]].
- `+enc/act <action>`: an action that brings an effect, such as Rage or a stance. `+enc/act` on its own lists yours. `+enc/effect <your name>=-<effect>` ends one early.
- `+enc/raise [<who>]`: Raise a Shield on your turn, or as a reaction with Reactive Shield. The shield you hold adds its bonus to your AC until your next turn starts. A creature with a shield raises it the same way. A broken or destroyed shield cannot be raised.
- `+enc/react [<who>:]<target>[=<Strike>]`: Reactive Strike, a Strike as your reaction, with the class feature, the feat or a creature's ability. It takes no multiple attack penalty and adds none. One reaction a round: Aid spends it too.
- `+enc/block`: Shield Block, the reaction to damage just dealt to you while your shield is raised, with the Shield Block feat, the Shield spell or a creature's Shield Block. The shield's Hardness takes that much of the damage and the shield takes the rest, up to its Hit Points; you take all but what the Hardness took. A shield at its Broken Threshold or below is broken, at 0 Hit Points destroyed. Quick Shield Block gives a second block each round. The Shield spell ends when it blocks, and cannot be cast again for 10 minutes.
- `+enc/delay` waits until after the next in line, and `+enc/next` ends your turn.

Example:

`+enc/save foes=reflex vs 21 6d6 fire`

Output:

```
[PF2E] Basic Reflex save against DC 21, 6d6[1, 3, 6, 5, 6, 1] = 22 fire:
Forest Troll: 1d20[8] + 11 = 19, failure, full damage 22, with weakness to fire +10: 32. Forest Troll takes 32 damage.
Elite Goblin Warrior #2: 1d20[16] + 9 = 25, success, half damage 11. Elite Goblin Warrior #2 takes 11 damage.
```

Damage to a dying character raises dying by 1, or 2 on a critical hit; at dying 4 they die (5 with Diehard). The recovery check at the start of their turn is a flat check against 10 plus dying (9 with Toughness). Healing wakes them, wounded 1 more. A Hero Point avoids death: [[+help pf2e/hero|help:pf2e.pf2e/hero]].

**See also:** [[pf2e/act|help:pf2e.pf2e/act]] · [[pf2e/enc/build|help:pf2e.pf2e/enc/build]] · [[pf2e/enc/gm|help:pf2e.pf2e/enc/gm]] · [[pf2e/recall|help:pf2e.pf2e/recall]]
