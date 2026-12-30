In play you keep your own resources:

- `+sheet/hp`, `/mp` and `/ip` run from 0 to your most and start full. At half your HP or less you are in crisis.
- `+sheet/fp` is your Fabula Points; a character starts with 3.
- Experience and zenit come from staff and from duties: see [[+help sheet/rewards|help:sheet-fabula.sheet/rewards]].
- `+sheet/status <effect>` puts a status effect on you or takes it off: dazed, enraged, poisoned, shaken, slow or weak. Each makes one or two attributes a die smaller, down to d6. `+sheet/status clear` takes them all off.
- `+sheet/rest` fills your HP and MP and takes off every status effect.

The resources take `+<n>`, `-<n>`, `<n>`, or `reset`: `+sheet/hp -12`, `+sheet/fp +1`.

Maximum HP is five times your Might die plus your level, maximum MP five times your Willpower die plus your level, and maximum IP 6. Each class that gives HP or MP adds 5, IP 2.

Defense is your Dexterity die now, Magic Defense your Insight die now, and Initiative 0. `+sheet/bonus <bonus>=<n> <source>` adds what a skill or a piece of equipment gives, as a ledger entry of its own:

- `def`, `mdef` and `init` add what your armour, shield and accessory give: `+sheet/bonus init=-1 Heavy boots`.
- `martial` is martial armour's Defense, which takes the place of your Dexterity die. With more than one, the largest counts.
- `hp`, `mp` and `ip` add what a skill gives to your maximum HP, MP or IP.

`+sheet/revoke <entry>` takes equipment off again. See [[+help sheet/ledger|help:sheet-fabula.sheet/ledger]].

In an encounter, HP, MP, IP and status effects are the encounter's copy: see [[+help encounter|help:sheet-fabula.encounter]].

For example:

`+sheet/status slow`

Output: `[SHEET] Done: Alice is now slow: Dexterity d8.`
