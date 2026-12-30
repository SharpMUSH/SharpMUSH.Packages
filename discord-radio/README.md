# Radio on Discord

`+discord/channel <frequency>=<Discord channel id>` joins a radio frequency to a Discord channel, and
`+discord/channel <frequency>=new` has the bot create the Discord channel. What is said on the frequency is posted on
Discord, and what a player posts there is said on the frequency by their character.

Only players who may tune in to the frequency see its Discord channel, once their Discord account is linked to their game
account. A bridge between [`radio`](../radio/) and the `discord-channels` package, which comes with SharpMUSH: it makes
frequencies something `+discord/channel` can link, through that package's `sources` slot.

[`groups-discord-radio`](../groups-discord-radio/) adds `+group/discordradio <group>=<frequency>`, which makes a group's
own frequency and its Discord channel in one step.
