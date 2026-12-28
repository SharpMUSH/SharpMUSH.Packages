# Groups: radio

`+group/frequency <group>=<frequency>` gives a group a radio frequency that only its members can tune in to, hear and
speak on. Members are tuned in when they join the group and tuned out when they leave, and the ranks with the `moderate`
power moderate it. A bridge between the `groups` package, which comes with SharpMUSH, and [`radio`](../radio/): it fills
the groups package's slots and calls the radio's `API` attributes.

`+group/nofrequency <group>=<frequency>` takes a frequency away from the group. A frequency locked by hand with
`+radio/lock <frequency>/talk=role^group-<key>` belongs to the group in the same way.
