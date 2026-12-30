Your level is your class levels added up. A new character shares 5 levels among their classes, up to 10 in one, and at most 3 classes may be below level 10 at once.

- `+sheet/class <class>=<levels>` sets a class's level while you fill in your sheet; 0 takes it off.
- `+sheet/benefit <class>=hp` or `=mp` picks what a class adds 5 to, for the classes that let you choose: Dancer, Floralist, Invoker, Ace of Cards and Necromancer. You pick once; after approval staff change it.
- `+sheet/skill <class>:<skill>=<level>` writes down a skill. Each level in a class is one skill level to spend on its skills. 0 takes a skill off.
- `+sheet/skill heroic:<skill>=1` writes down a heroic skill, one for each class at level 10.
- `+sheet/levelup <class>` spends 10 experience on one more level in a class, once you are approved.
- `+sheet/raise <attribute>` makes an attribute one die larger, once at level 20 and once at 40.
- `+sheet/bonus hp=<n>`, and `mp` and `ip`, adds what your skills give to your maximum HP, MP or IP.

The classes are those of the Core Rulebook, the High, Techno and Natural Fantasy Atlases and the two bonus classes. The skills' rules are in those books; the sheet keeps their names and levels.

For example:

`+sheet/skill guardian:Fortress=2`

Output: `[SHEET] Done: Fortress is skill level 2 in Guardian on Alice's sheet.`
