![Quiet Heights logo](logo.webp)

# Quiet Heights Tiles

A mountain valley of ivory halls, with a bath house, a windmill and a great tree, and a second set for indoors: a meditation hall, a shrine, a bell room and a cave. Both sets go with the Spiritual theme and work under any other theme too.

![Quiet Heights by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Quiet Heights**, then choose **Review and apply**. For the inside of a building, pick **Quiet Heights Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-quiet-heights/quiet-heights
&MAP`TILES <map>=tiles-quiet-heights/quiet-heights-indoors
```

## Town and land

`quiet-heights` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The halls belong to no real faith, so a game can give them one of its own. Two places by two of `castle` make the sanctuary, and two by two of `labyrinth` make the walking labyrinth. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Quiet Heights.](shots/rooms.webp)

### Famous places

These words draw places that suit the Spiritual theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `healer` | The healing house |
| `tea-house` | A tea house with open sides |
| `bath-house` | A bath house with steam |
| `windmill` | A windmill with turning sails |
| `camp` | Round tents for pilgrims |
| `observatory` | The star house |
| `amphitheatre` | An open-air theatre |
| `great-tree` | An old tree hung with lamps |
| `cable-car` | A cable car station |
| `herb-dome` | A glass dome for herbs |
| `granary` | A granary on stone posts |

![The famous places of Quiet Heights on a map of rooms.](shots/places.webp)

### Streets

An exit is an ordinary street. Set `alley` or `avenue` on it for a narrow or a wide one, and set the distance between rooms to 6 or 8 to leave space for more houses:

```
&ENVIRONMENT East=avenue
&MAP`SPACING <map>=6
```

Houses turn their fronts to the street beside them.

### Buildings you can enter

Rooms can stand inside the town. Give each one the terrain `inside`, and say what it is for as its landmark:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=meditation
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `quiet-heights-indoors`.

![A walled town in Quiet Heights with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Quiet Heights with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Quiet Heights in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Quiet Heights in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`quiet-heights-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Quiet Heights Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=meditation
```

Besides `meditation`, `shrine`, `pool`, `courtyard` and `weaving`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and meditation halls next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | A cable car and a low bench |
| `stable` | Goats in a pen, and bales of hay |
| `mill-room` | Millstones turned by a prayer wheel, and sacks of flour |
| `star-room` | A telescope, a model of the planets and a star chart |
| `bell-room` | Great bronze bells |
| `tea-room` | Low tables and cushions |
| `candle-hall` | Racks of candles |
| `crystal-cave` | Tall crystals |

`classroom` and `stage` work in this set too. On a painted map, two places by two of `bell-room` and `stage` make a larger picture.

![Rooms of this setting in Quiet Heights Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `stable`, `mill`, `tower`, `laboratory`, `healer`, `restaurant`, `warehouse` and `police` each draw a furnished room.

![Rooms for the places in a town in Quiet Heights.](shots/town-rooms.webp)

![Quiet Heights Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

## Palettes

In `night`, windows and lamps light up.

![Quiet Heights at night.](shots/night.webp)

![Quiet Heights Indoors at night.](shots/indoors-night.webp)

| Palette | In `quiet-heights` | In `quiet-heights-indoors` |
|---|---|---|
| `night` | Night of lamps | Night of lamps |
| `dawn` | Dawn | Dawn |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add cranes and petals to the air over the map.

## Terrain types

In `quiet-heights`:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, stream, lake, sea, ocean, pond |
| `sand` | sand, beach, shore, coast |
| `grass` | grass, plains, plain, field, grassland, meadow, pasture |
| `hills` | hills, hill, plateau, highland |
| `forest` | forest, wood, woods, lightforest, darkforest, thickforest, taiga |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland |
| `paving` | city, street, square, plaza, paving |
| `stone-garden` | park, garden, gardens, meditation |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, building |
| `shop` | shop, store, market, shops |
| `guest-house` | inn, tavern, bar, pub, hotel, hostel |
| `kiln` | smithy, forge, blacksmith, workshop, kiln |
| `chapel` | temple, church, chapel, shrine, monastery, abbey |
| `scriptorium` | library, archive, study, museum, school |
| `council` | hall, government, town-hall, court, meeting |
| `wardens` | barracks, guard, garrison, police |
| `seclusion` | prison, jail, cell, dungeon |
| `bell-tower` | tower, spire, bell-tower, belfry |
| `stable` | stable, stables |
| `sanctuary` | castle, palace, sanctuary, cathedral, fortress, keep, stronghold |
| `labyrinth` | labyrinth, ritual, stones, stone-circle, plaza-of-steps |
| `pennants` | flags, pennants, summit, overlook |
| `wayside-shrine` | wayside-shrine, waymarker, altar |
| `hermitage` | cave, cavern, tunnel, underground, hermitage, crystal |
| `ruins` | ruins, ruin |
| `resting-place` | graveyard, cemetery, graves, crypt |
| `spring` | fountain, well, statue, monument, spring |
| `landing` | harbour, harbor, port, dock, docks, pier, landing |
| `lotus` | lotus, lilies, swamp, marsh, bog, wetland |
| `lantern-boat` | boat, boats, ferry, ship |
| `lamps` | lamp, lamps |
| `herbs` | farmland, farm, crops, wheat, herbs, terraces |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `healing-house` | healer, hospital, infirmary, clinic, herbalist |
| `tea-house` | restaurant, tea-house, cafe, pavilion |
| `bath-house` | bath-house, spa, hot-spring |
| `amphitheatre` | theatre, arena, amphitheatre, stadium |
| `wind-mill` | mill, windmill, prayer-wheel |
| `pilgrim-camp` | camp, tents, yurts, campsite |
| `star-house` | observatory, laboratory, astronomy |
| `great-tree` | sacred-tree, great-tree, grove |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `cable-car` | station, terminus, cable-car |
| `herb-dome` | greenhouse, herb-dome |
| `granary` | warehouse, granary, depot |
| `town-wall` | wall, town-wall, cloister-wall, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `quiet-heights-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | garden, grass, outside, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, greenhouse, herb-dome |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `mats` | carpet, rug, mat |
| `tin` | tiles |
| `stone` | cobbles |
| `rug` | silk |
| `raked` | sand, stone-garden |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry, baths |
| `library` | library, archive, reading-room, scriptorium |
| `study` | study, office, police |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, warehouse, granary |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon, guest-house |
| `temple` | temple, chapel, church, shrine, sanctuary |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, healer |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `meditation` | meditation, dojo, prayer, ceremony |
| `pool` | pool, spring, spa |
| `stone-garden` | courtyard, atrium, conservatory |
| `loom` | loom, smithy, workshop, weaving, crafts |
| `hearth` | hearth, fireplace, smoking-room |
| `cave-floor` | cave-floor |
| `bell-room` | bell-room, belfry, bell-tower, tower |
| `tea-room` | tea-room, cafe, restaurant, tea-ceremony |
| `candle-hall` | candle-hall, memorial, votive, remembrance |
| `cave` | cave, crystal-cave, hermitage, cavern |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena, amphitheatre |
| `waiting-room` | waiting-room, station, cable-car, ticket-office |
| `stable` | stable, stables, goat-shed |
| `mill-room` | mill, windmill, prayer-wheel, mill-room |
| `star-room` | observatory, laboratory, star-room, astronomy |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
