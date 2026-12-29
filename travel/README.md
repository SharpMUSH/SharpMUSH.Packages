![Travel logo](logo.webp)

# Travel

Getting about without walking: asking to join somebody, places open to everyone, and leaving the game world and coming
back. Staff turn each part on or off.

![A request to join somebody, its answer, and the list of places](shots/travel.webp)

*Asking to join somebody, their answer, and `+port` listing the places.*

## For players

- `+join <name>` asks to go to somebody, and `+summon <name>` asks them to come. `/accept`, `/decline` and `/cancel` do what they say. `+meet` is the same as `+join`.
- `+port` lists the places open to everyone, and `+port <place or player>` goes there. `+getlost` picks one for you.
- `+ooc` goes to the out-of-character room, and `+ic` goes back to where you were.
- `+travel` shows whether the room is in character, where `+ic` and `+ooc` lead, and who waits for your answer.

## For staff

- Whoever has the permission `softcode.travel.staff` joins and summons without asking. The wizard and royalty roles have it.
- `+travel/here ic|ooc|none` marks a room in or out of character, `+travel/zone` its zone, and `+travel/places` lists the marks. A room with no mark counts as its zone does, and then as the setting `unmarked` says.
- A room is open to `+port` when it is set `JUMP_OK`, for whoever passes its teleport lock.
- The idle sweep is off until `+config travel/sweep=yes`. It moves people who have been idle in character for four hours to the out-of-character room, and tells them that `+ic` takes them back. `+travel/sweep` sweeps once.

A room set `NO_TEL` can't be left with any of these commands.

## For other packages

``u(<travel>/API`PLACE,<room or character>)`` is `IC` or `OOC`.

## Add-ons

| Package | Adds |
|---|---|
| [`travel-help`](../travel-help/) | the `+help travel` topics |
| [`travel-config`](../travel-config/) | the settings in `+config travel` |
