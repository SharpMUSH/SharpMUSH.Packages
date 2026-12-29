# Travel: +config settings

A bridge between [`travel`](../travel/) and `plus-config`: staff see and change the Travel settings with `+config travel`. The
values live on `travel`, so removing this package leaves them as they are.

| Setting | Default | What it does |
|---|---|---|
| `request-age` | 10 minutes | How long a request to join or summon stands |
| `approved` | no | Only approved characters use `+join` and `+summon`. Until then `+port` and `+getlost` lead to out-of-character rooms alone |
| `port` | yes | `+port` and `+getlost` |
| `port-from` | anywhere | Where `+port` and `+getlost` work from: `anywhere`, or only `ooc` places |
| `unmarked` | ic | What a room counts as when staff have not marked it: `ic` or `ooc` |
| `ooc-room` | none | The room `+ooc` goes to |
| `sweep` | no | Move idle characters out of in-character rooms |
| `sweep-after` | 4 hours | How long someone is idle before the sweep moves them |
| `sweep-scenes` | no | Whether the sweep also moves people out of a running scene |
