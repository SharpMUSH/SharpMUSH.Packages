# Groups: radio

`+group/frequency <group>=<frequency>` gives a group a radio frequency that only its members can tune in to, hear and
speak on. Members are tuned in when they join the group. They are tuned out when they leave, unless they may still listen
for another reason, such as `+radio/memadd`. Members with the `moderate` permission moderate it. A bridge between the `groups` package, which comes with SharpMUSH, and [`radio`](../radio/): it fills
the groups package's slots and calls the radio's `API` attributes.

`+group/allow <group>/<player>=<frequency>` lets one player who is not in the group tune in to its frequency, and
`+group/disallow` takes that away. Both need the `moderate` permission.

`+group/nofrequency <group>=<frequency>` takes a frequency away from the group. A frequency locked by hand with
`+radio/lock <frequency>/talk=role^group-<key>` belongs to the group in the same way.
