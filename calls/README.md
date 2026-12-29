![Calls logo](logo.webp)

# Calls

`+call` is `page`, in character: what somebody says to people who are elsewhere, by phone, text message, comlink or
magic. `+text` is the same command, and the game chooses the word in front of a call. Built on `@feed`: the engine keeps
each conversation, and this package keeps who called whom.

![A call to two people, an answer, and +call/recall](shots/calls.webp)

*A call to two people, their answer, and `+call/recall`.*

- `+call <name>=<message>` calls somebody, and `+call <name> <name>=<message>` several people. Start the message with `:` or `;` to pose.
- `+call <message>` goes to the people you called last.
- `+rcall <message>`, or `+call/reply`, answers the last call you got, to everyone on it.
- `+call/recall [<names>][=<lines>]` reads a conversation back, or your newest calls.
- `+call` alone shows who the two would reach.

A call doesn't reach somebody who is offline, set `HAVEN`, or whose page lock keeps the caller out, and the caller is told.

Staff choose the word in front of a call and how many people one may reach. Conversations keep their newest 500 lines;
`@feed/set call/max_age=30d` also drops old ones.

## Add-ons

| Package | Adds |
|---|---|
| [`calls-help`](../calls-help/) | the `+help call` topics |
| [`calls-config`](../calls-config/) | the settings in `+config calls` |
| [`calls-scene`](../calls-scene/) | calls in the scene's log, when everyone on the call is in the scene |
