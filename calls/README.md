![Calls logo](logo.webp)

# Calls

`+call` is `page`, in character: what a character says to people who are somewhere else, by phone, text message, comlink
or magic.

![A call to two people, their answers and a reply](shots/calls.webp)

*A call to two people, their answers and a reply.*

- `+call <name>=<message>` calls somebody, and `+call <name> <name>=<message>` several people. `+text` is the same command.
- `+call <message>` goes to the people you called last.
- `+rcall <message>` answers the last call you got, to everyone on it.
- `+call/recall` shows your last 10 calls again, and `+call/recall <lines>` as many as you ask for.
- `+call` alone shows who `+call` and `+rcall` would reach.

Start a message with `:` or `;` to pose.

A call doesn't reach somebody who is offline, set `HAVEN`, or whose page lock keeps the caller out, and the caller is told.

Staff can change the word at the start of a call, such as `TEXT` or `COMLINK`. The game keeps the newest 500 lines of each
conversation, and staff who hold the `feed.admin` permission can read them.

## Add-ons

| Package | Adds |
|---|---|
| [`calls-help`](../calls-help/) | the `+help call` topics |
| [`calls-config`](../calls-config/) | the word at the start of a call, in `+config calls` |
| [`calls-scene`](../calls-scene/) | calls in the scene's log, when everyone on the call has joined the scene |
