`+check <action>` is an action roll: one six-sided die per dot, reading the highest, where the room sees it. An action with no dots rolls two dice and reads the lower, and can't be a critical.

- `+check <action>=<risk> <effect>` names the risk, low, moderate or high, and the effect, limited, standard or great: `+check shoot=high great`. Leave them out for moderate and standard. A difficulty word, trivial, easy, standard, hard or extreme, picks a risk too, and adds or takes the dice the game sets for it (extreme takes 1 by default).
- Two 6s are a critical success, a 6 a full success, 4 or 5 a partial success (you do it, with a consequence), 1 to 3 a bad outcome with a consequence. The consequence rating is 1 at low risk, 2 at moderate, 3 at high.
- A roll gains momentum: 1 on a partial success, 2 on a full success, 3 on a critical. A roll that spent momentum gains none.

See [[+help check/boost|help:sheet-charge.check/boost]] to add dice, and [[+help check/other|help:sheet-charge.check/other]] for determination and fortune rolls.

For example:

`+check muscle=high`

Output: `[SHEET] Alice rolls Muscle (high risk, standard effect): 2d6kh1[(3), 6] = 6: a full success. +2 momentum (4). (roll 42)`

**See also:** [[sheet|help:sheet-charge.sheet]] · [[encounter|help:sheet-charge.encounter]] · [[clock|help:sheet-charge.clock]]
