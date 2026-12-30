`+config travel` lists the settings, and `+config travel/<setting>=<value>` changes one.

- `request-age`: how long a request to join or summon stands.
- `approved`: only approved characters use `+join` and `+summon`. Until then `+port` and `+getlost` lead to out-of-character rooms alone.
- `port`: `+port` and `+getlost`, on or off.
- `port-from`: where those two work from, `anywhere` or only `ooc` rooms.
- `unmarked`: what a room with no mark counts as, `ic` or `ooc`.
- `ooc-room`: where `+ooc` goes, and where the idle sweep sends people. While it is empty, the sweep sends them home.
- `sweep`, `sweep-after` and `sweep-scenes`: the idle sweep, how long is idle, and whether it empties running scenes.

Example:

`+config travel/ooc-room=OOC Lounge`

Output: `+ooc` goes to the OOC Lounge from then on.

**See also:** [[travel|help:travel.travel]] · [[config|help:plus-config.config]]
