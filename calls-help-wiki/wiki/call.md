A call is what your character says to people who are somewhere else, by phone, text message, comlink or magic. It works like `page`, in character. For talk between players, use `page`.

- `+call <name>=<message>` calls one person. `+text` is the same command.
- `+call <name> <name>=<message>` calls several. Put quotes around a name with spaces in it.
- `+call <message>` goes to the people you called last. Write `+call =<message>` when the message has an `=` in it.
- `+rcall <message>` answers the last call you got. It goes to the caller and to everyone else on that call.
- `+call/recall` shows your last 10 calls again, and `+call/recall <lines>` as many as you ask for.
- `+call` alone shows who `+call` and `+rcall` would reach.

Start the message with `:` to pose, or with `;` to pose without a space.

Example:

```
> +call Marisol Tobias=The gate is open.
CALL (to Marisol and Tobias) Ann says, "The gate is open."
```

Output: you and everyone on the call see the same line.

A call doesn't reach someone who is not connected, who is set `HAVEN`, or whose page lock keeps you out. You are told who missed it.

The game keeps calls so that you can recall them. The people on a call can read it again, and so can staff who hold the `feed.admin` permission.
