# Radio: +config settings

A bridge between [`radio`](../radio/) and `plus-config`: staff see and change the Radio settings with
`+config radio`. The values live on `radio`: without this package, settings nobody changed keep their
defaults, and removing it leaves changed values as they are.

| Setting | Default | What it does |
|---|---|---|
| `color` | info | The colour of the name of a frequency that has none of its own, for players who chose none |
| `real-names` | no | Shows the speaker's own name beside an alterego, `Nightowl (Mira)`, to every listener and in recalls |
| `recall` | 50 | Lines `+radio/recall` shows when no number is given |
| `recall-max` | 500 | The most lines one recall shows |
| `name-length` | 30 | The longest frequency name |
| `title-length` | 40 | The longest `+radio/title` |
| `alterego-length` | 30 | The longest `+radio/alterego` |
