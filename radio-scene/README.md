# Radio in scenes

`+radio/log <frequency>` puts what a player hears on a frequency into the scene they are in, so radio traffic
shows up in the scene's log beside the poses. Logging follows the player from scene to scene until
`+radio/stoplog <frequency>`. A bridge between [`radio`](../radio/) and the `scene` package: it
taps the radio's feed and adds the `/log` switch through the radio's switch slot, and it adds a `+help` topic to
each.
