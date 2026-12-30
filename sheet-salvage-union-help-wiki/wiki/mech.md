`+mech` shows your mech: SP, EP, heat, cargo, systems and modules, and its chassis ability.

- `+mech/chassis <chassis>` builds it. `+mech/list chassis 1` shows the Tech 1 chassis.
- `+mech/install <system or module>` and `+mech/remove <system or module>` fit and take off parts, within the chassis's slots.
- `+mech/part <name>` reads a chassis, system or module. `+mech/list systems 1` and `+mech/list modules 1` list them.
- `+mech/name <pattern name>` and `+mech/quirk <text>` make it yours.

A new pilot builds from Tech 1 parts whose salvage values add up to 20 scrap or less.

Once approved, `+mech/craft <chassis, system or module>[=<scrap tech>]` gets a new part from the Union Crawler's Crafting or Trading Bay. It must be of the crawler's Tech Level or lower, and costs its Salvage Value in scrap of its Tech Level, or of the higher one given, from the crawler's hold. A new chassis replaces your mech's, and must hold its parts. Salvage from an encounter is another way: see [[+help mech/salvage|help:sheet-salvage-union.mech/salvage]].

For example:

`+mech/chassis mule`

Output: `[MECH] Done: Alice's mech is a Mule: SP 12/12, EP 4/4, Heat 0/6.`

See [[+help mech/play|help:sheet-salvage-union.mech/play]] and [[+help mech/salvage|help:sheet-salvage-union.mech/salvage]].

**See also:** [[sheet|help:sheet-salvage-union.sheet]] · [[check|help:sheet-salvage-union.check]]
