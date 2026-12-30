`+join <name>` goes to where somebody is. `+meet` is the same command.

When they are in a place on your `+port` list, or where a scene is running that you may join, you go there at once. Anywhere else they are asked first, and you are taken there when they accept.

`+join <place>` goes to a place on your `+port` list, as `+port <place>` does.

- `+join/accept <name>` says yes to a request, and `+join/decline <name>` says no. Leave the name out when only one is waiting.
- `+join/join <name>` says yes by going to them yourself, and `+join/summon <name>` says yes by bringing them to you.
- `+join/cancel` takes back what you asked.
- `/yes` and `/no` work too, and so does the start of a switch, such as `/a`.
- `+join` alone, or `+travel`, shows the requests waiting for you.

Example:

```
> +join Marisol
[TRAVEL] Done: You asked to join Marisol. They have 10 minutes to answer.
```

Output: Marisol sees your request with the two commands that answer it.

While an invite-only scene is running where they are, they are asked first, unless you were invited to it.

Your request doesn't reach somebody who is not connected, who is set `HAVEN`, or whose page lock keeps you out.

**See also:** [[summon|help:travel.summon]] · [[port|help:travel.port]] · [[ooc|help:travel.ooc]] · [[travel|help:travel.travel]]
