Each class has three trees of three abilities, learned in order. The Salvager learns from every class's trees, up to 12; the others up to 10.

- `+sheet/trees [<class>]` shows a class's trees, with what you have learned marked.
- `+sheet/ability <ability>` reads one.
- `+sheet/learn <ability>` learns one; `+sheet/unlearn <ability>` forgets the last of a tree.

Once approved, learning costs training points (TP): 1 for a core ability, 2 for an Advanced or Hybrid one, 3 for a Legendary one. Forgetting costs 1. Staff award TP with `+sheet/tp <name>=+<n> <reason>`, and `+sheet/training` lists each award and spend.

With 6 core abilities and all three of one tree, you may advance down the tree it leads to: your class's Advanced tree, or a Hybrid Class, which opens two more core trees. Only one. With all three of that tree, one Legendary ability.

For example:

`+sheet/learn jury rig`

Output: `[SHEET] Done: Alice learns Jury Rig.`
