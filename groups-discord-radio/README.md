# Groups: radio on Discord

`+group/discordradio <group>=<frequency>` makes a radio frequency for a group and has the bot create a Discord channel
for it. What is said on the frequency is posted on Discord, and what a member posts there is said on the frequency by
their character. Only the group's members see the Discord channel: they see it when they join the group and stop seeing
it when they leave.

- `+group/discordradio <group>=<frequency>/<Discord channel id>` uses a Discord channel that exists.
- `+group/nodiscord <group>=<frequency>` unlinks it. Both stay.

Only admins can use these: they need both the `softcode.groups.admin` and `discord.admin` permissions. Staff can let
others in with two settings: `+config discord-channels/manage-lock` says who may change Discord channels, and
`+config groups/leader-channels` lets a group's leaders make its channels and frequencies.

A bridge between groups, Discord and radio. It needs [`groups-radio`](../groups-radio/),
[`discord-radio`](../discord-radio/) and the `groups-discord` package, which comes with SharpMUSH and has the same command
for a chat channel, `+group/discordchannel`.
