![Travel logo](logo.webp)

# Travel

Getting about without walking: asking to join somebody, places open to everyone, and leaving the game world and coming
back. Staff turn each part on or off.

![A request to join, its answer, and the list of places](shots/travel.webp)

*Answering a request to join, and `+port` listing the places.*

## For players

- `+join <name>` goes to somebody. In a place on your `+port` list, or where a scene you may join is running, you arrive at once; anywhere else they are asked first. `+join <place>` goes to an open place.
- `+summon <name>` asks somebody to come to you. `/accept`, `/decline` and `/cancel` do what they say. `+meet` is the same as `+join`.
- `+port` lists the places open to everyone, and `+port <place or player>` goes there. Any word of a place's name is enough. Staff also see each room's number, which `+port` takes too. `+getlost` picks one for you.
- `+ooc` goes to the out-of-character room, and `+ic` goes back to where you were. `+ooc <text>` says something out of character, as `ooc <text>` does.
- `+travel` shows whether the room is in character, where `+ic` and `+ooc` lead, and who waits for your answer.

## For staff

- Whoever has the permission `softcode.travel.staff` joins and summons without asking. The wizard and royalty roles have it.
- `+travel/here ic|ooc|none` marks a room in or out of character, `+travel/zone` its zone, and `+travel/places` lists the marks. A room with no mark counts as its zone does, and then as the setting `unmarked` says.
- `+travel/open` puts the room you are in on the `+port` list, for whoever passes its teleport lock, and `+travel/close` takes it off. The list is every room set `JUMP_OK`.
- While an invite-only scene is running in a room, `+port` and `+join` keep out players who were not invited, as `+scene/go` does.
- The idle sweep is off until `+config travel/sweep=yes`. It moves people who have been idle in character for four hours to the out-of-character room, and tells them that `+ic` takes them back. `+travel/sweep` sweeps once.
- The sweep is a scheduled job that runs every minute as the staff member who turned it on. `@job/list` and the portal's Recurring jobs page show it, `@job/schedule` changes how often it runs, and `@job/delete` removes it. #1 can't have the job made for it, so it is shown the `@job/create` command to type. If the owner's account is closed, somebody else types that command. Delete the job when you uninstall the package.

A room set `NO_TEL` can't be left with any of these commands.

## For other packages

``u(<travel>/API`PLACE,<room or character>)`` is `IC` or `OOC`.

## Add-ons

| Package | Adds |
|---|---|
| [`travel-help`](../travel-help/) | the `+help travel` topics |
| [`travel-config`](../travel-config/) | the settings in `+config travel` |
