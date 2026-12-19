# Radio: +config settings

A bridge between [`radio`](../radio/) and `plus-config`: staff see and change the Radio settings with
`+config radio`. The values live on `radio`: without this package, settings nobody changed keep their
defaults, and removing it leaves changed values as they are.

| Setting | Default | What it does |
|---|---|---|
| `color` | info | The colour of a frequency's name, for players who set none |
| `recall` | 50 | Lines `+radio/recall` shows when no number is given |
| `recall-max` | 500 | The most lines one recall shows |
| `name-length` | 30 | The longest frequency name |
| `title-length` | 40 | The longest `+radio/title` |
| `alterego-length` | 30 | The longest `+radio/alterego` |
