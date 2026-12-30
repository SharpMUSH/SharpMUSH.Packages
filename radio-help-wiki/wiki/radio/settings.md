Staff change how the radio works with `+config radio`, which lists its settings. `+config radio/<setting>=<value>` changes one, and `+config/reset radio/<setting>` puts back its default.

- `color`: the colour of the name of a frequency that has none of its own, for a listener who chose none. `info` unless set.
- `create-lock`: who may create a frequency besides radio admins, as a lock such as `role^approved`. Nobody unless set, and never a guest.
- `guests`: whether guests may use the radio as players do. Off unless set.
- `real-names`: whether every listener sees the speaker's own name beside an alterego, as in `Nightowl (Mira)`. Off unless set. It counts for lines already said too, so a recall shows who spoke them.
- `recall`: how many lines `+radio/recall` shows when no number is given, 50 unless set.
- `recall-max`: the most lines a player may ask `+radio/recall` for, 500 unless set.
- `name-length`, `title-length` and `alterego-length`: the longest frequency name, title and alterego, in characters.

**See also:** [[radio|help:radio.radio]] · [[radio/admins|help:radio.radio/admins]] · [[config|help:plus-config.config]]
