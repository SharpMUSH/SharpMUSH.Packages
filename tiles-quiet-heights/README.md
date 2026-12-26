![Quiet Heights logo](logo.webp)

# Quiet Heights Tiles

A mountain valley of ivory halls and lotus ponds, and a second set for indoors: a meditation hall, a shrine, a bath and a weaving room. Both sets go with the Spiritual theme and work under any other theme too.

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

The 2.5D view shows the same pictures standing up:

![Quiet Heights in the 2.5D view.](shots/slant.webp)

## Indoors

`quiet-heights-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Quiet Heights Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=meditation
```

Besides `meditation`, `shrine`, `pool`, `courtyard` and `weaving`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and meditation halls next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Quiet Heights Indoors in the 2.5D view.](shots/indoors-slant.webp)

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

Ways: `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

In `quiet-heights-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | garden, grass, outside, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `mats` | carpet, rug, mat |
| `tin` | tiles |
| `stone` | cobbles |
| `rug` | silk |
| `raked` | sand, stone-garden |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry, baths |
| `library` | library, archive, reading-room, scriptorium |
| `study` | study, office |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine, sanctuary |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `stairs` | stairs, staircase, stairway |
| `meditation` | meditation, dojo, prayer, ceremony |
| `pool` | pool, spring, spa |
| `stone-garden` | courtyard, atrium, conservatory |
| `loom` | loom, smithy, workshop, weaving, crafts |
| `hearth` | hearth, fireplace, smoking-room |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
