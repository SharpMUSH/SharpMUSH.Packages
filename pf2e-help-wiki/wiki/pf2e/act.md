`+act <action> <target>` takes an action in the encounter here: its check against the target's DC, and what the result does, applied to the encounter's copies. The GM acts for anyone: `+act <who>:<action> <target>`.

- Demoralize: Intimidation against Will. Frightened 2 on a critical success, 1 on a success; either way the target is immune to your Demoralize for 10 minutes. `=unintelligible` takes -4 when it does not understand you.
- Feint: Deception against Perception. The target is off-guard to your melee attacks until the end of your turn, or of your next turn on a critical success; on a critical failure you are, until the end of your next turn.
- Trip: Athletics against Reflex. Prone, and 1d6 bludgeoning on a critical success; you fall prone on a critical failure.
- Grapple: Athletics against Fortitude. Grabbed, or restrained on a critical success, until the end of your next turn. A failure lets go of a creature you held.
- Shove, Reposition: Athletics against Fortitude, with how far it moves. Shove's critical failure leaves you prone.
- Disarm: Athletics against Reflex. A critical failure leaves you off-guard until your next turn starts.
- Escape: Athletics or Acrobatics, whichever is better, against the Athletics DC of whoever holds you; `=acrobatics` or `=athletics` chooses. Success ends grabbed and restrained.
- Tumble Through: Acrobatics against Reflex.

Attacks (Trip, Grapple, Shove, Disarm, Reposition, Escape) take the multiple attack penalty and add to it. Each action and Strike on your turn counts: past three, less slowed and stunned, more with quickened, the line warns. `+act` alone lists the actions, and an action not in the list goes to `+enc/act`. Skill and basic actions: [[+help pf2e/act/skills|help:pf2e.pf2e/act/skills]]; checks against a DC you name, in or out of an encounter: [[+help pf2e/act/checks|help:pf2e.pf2e/act/checks]].

Example:

`+act grapple rat`

Output: `[PF2E] Wren uses Grapple on Rat Swarm with Athletics: 1d20[13] + 0 = 13 vs Fortitude DC 12: Success. Rat Swarm is grabbed until the end of Wren's next turn.`

**See also:** [[pf2e/act/skills|help:pf2e.pf2e/act/skills]] · [[pf2e/enc|help:pf2e.pf2e/enc]] · [[pf2e/enc/gm|help:pf2e.pf2e/enc/gm]]
