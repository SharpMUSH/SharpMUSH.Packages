`+downtime` shows your downtime days and what you are crafting. Staff award the days with `+pf2e/award <players>=7 days <reason>`, and each activity spends them.

- `+downtime/income <skill>=<task level>[,<days>]`: Earn Income. One check against the task level's DC sets the pay for every day; a critical failure ends the job after a day. The task level is at most yours. A Lore works too: `+downtime/income sailing lore=2,7`.
- `+downtime/craft <item>[=<count>]`: Craft. The item is your level or lower (master Crafting from level 9, legendary from 17), common, and alchemical, magical or snare items need the matching Crafting feat. Setting up takes 2 days, 1 with the item's formula, and the materials, half the Price, are paid on a success. Consumables come in batches of up to 4, ammunition up to 10.
- After a success, `+downtime/work [<days>]` takes your level's Income Earned off the rest of the materials each day, and `+downtime/finish` pays what is left. The items join your gear. `+downtime/drop` gives the project up.
- `+downtime/learn <spell>`: Learn a Spell of your tradition, with Arcana, Religion, Occultism or Nature. A wizard's or witch's spell goes beside the ones the class gives, a cleric's or druid's joins what they prepare from, and a spontaneous caster chooses it with `+build/spell`. A failure waits for your next level.
- `+downtime/retrain feat <slot>=<feat>`, `increase <level>=<skill>`, `skill <old>=<new>` or `spell <old>=<new>`: a week of Retraining, with the same checks as `+build`. A skill increase may move to a skill it raises no higher than it raised the old one. Staff retrain a class feature choice, a month: `choice <name>=<option>`, named as the ledger names it. A choice that fails is left open for `+build/choose`.
- Uncommon items and spells need staff, who run the command for you: `+downtime/learn Wren/fireball`.
- `+pf2e/ledger days` lists the days awarded and spent.

Example:

`+downtime/income religion=1,2`

Output: `[PF2E] Wren rolls Religion: 1d20[19] + 6 = 25 vs DC 15: Critical success (roll 602)`, then `Wisdom +1, Trained +5` and `Wren earns 3 sp a day for 2 days: 6 sp. 5 days of downtime left.`

**See also:** [[pf2e/advance|help:pf2e.pf2e/advance]] · [[pf2e/alchemy|help:pf2e.pf2e/alchemy]] · [[pf2e/spells|help:pf2e.pf2e/spells]]
