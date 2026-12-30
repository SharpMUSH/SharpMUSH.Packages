Staff use `+join` and `+summon` without asking. Whoever holds the permission `softcode.travel.staff` does; the wizard and royalty roles have it.

## In character or out of character

A room counts as what it is marked. An unmarked room counts as its zone does, then as the zone's own zone does, and last as the setting `unmarked` says.

- `+travel/here ic`, `+travel/here ooc` and `+travel/here none` mark the room you are in, or take its mark off.
- `+travel/zone ic`, `ooc` or `none` do the same for its zone.
- `+travel/places` lists what is marked.

`+ooc` and the idle sweep remember only in-character rooms, and the sweep leaves out-of-character rooms alone.

## Places for +port

- `+travel/open` puts the room you are in on the `+port` list.
- `+travel/close` takes it off.

The room's teleport lock says who has it on their list. Everyone does until you lock it. This keeps it for approved characters:

```
@lock/teleport here=role^approved
```

The list is every room set `JUMP_OK`, which is the flag these two commands set.

A room set `NO_TEL` can't be left with any of these commands.

## The idle sweep

`+config travel/sweep=yes` starts it. It makes a scheduled job of yours, which runs every minute and moves whoever has been idle in an in-character room for longer than `sweep-after`. `@job/list` shows the job, and `@job/schedule` changes how often it runs. `+travel/sweep` sweeps once, right away, and names everyone it moves. Staff are never moved, and neither is anybody in a running scene unless `sweep-scenes` is on.

Example:

`+travel/sweep`

Output: the names of those it moved, or that nobody was idle for long enough.

**See also:** [[travel|help:travel.travel]]
