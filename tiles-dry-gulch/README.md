![Dry Gulch logo](logo.webp)

# Dry Gulch Tiles

A timber town in mesa country, with a railway, a fort and mines, and a second set for indoors: a saloon, a jail, a general store and stables. Both sets go with the Frontier theme and work under any other theme too.

![Dry Gulch by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Dry Gulch**, then choose **Review and apply**. For the inside of a building, pick **Dry Gulch Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-dry-gulch/dry-gulch
&MAP`TILES <map>=tiles-dry-gulch/dry-gulch-indoors
```

## Town and land

`dry-gulch` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Rails are a way of their own. Paint `rail` for the line; where it crosses water it becomes a trestle. Two places by two of `castle` make the stockade, and two by two of `ranch` make the ranch house. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Dry Gulch.](shots/rooms.webp)

The 2.5D view shows the same pictures standing up:

![Dry Gulch in the 2.5D view.](shots/slant.webp)

## Indoors

`dry-gulch-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Dry Gulch Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=saloon
```

Besides `saloon`, `sheriff` and `stable`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and stables next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Dry Gulch Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Dry Gulch at night.](shots/night.webp)

![Dry Gulch Indoors at night.](shots/indoors-night.webp)

| Palette | In `dry-gulch` | In `dry-gulch-indoors` |
|---|---|---|
| `night` | Night | Night |
| `high-noon` | High noon | High noon |
| `sundown` | Sundown |  |
| `sepia` |  | Old photograph |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add vultures and tumbleweeds to the air over the map.

## Terrain types

In `dry-gulch`:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, stream, lake, sea, ocean, pond |
| `sand` | beach, shore, coast |
| `desert` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `grass` | grass, plains, plain, field, grassland, meadow, pasture |
| `hills` | hills, hill, plateau, highland |
| `forest` | forest, wood, woods, lightforest, darkforest, thickforest, taiga |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland |
| `paving` | city, street, square, plaza, paving |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, mesa, canyon |
| `crops` | farmland, farm, crops, wheat |
| `village` | village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, building |
| `shop` | shop, store, market, shops |
| `saloon` | inn, tavern, bar, pub, hotel, saloon |
| `smithy` | smithy, forge, blacksmith, workshop |
| `chapel` | temple, church, chapel, shrine |
| `bank-house` | hall, palace, manor, government, bank, courthouse |
| `newspaper` | library, archive, study, telegraph |
| `jail` | prison, jail, cell, sheriff |
| `livery` | stable, stables, barn |
| `water-tower` | tower, spire, lighthouse, tank |
| `fort` | castle, fort, fortress, keep, stronghold, base, barracks, guard, garrison |
| `ranch` | ranch, homestead |
| `corral` | corral, cattle, pasture-land, pen |
| `pump` | windmill, well, mill, fountain |
| `mine` | cave, cavern, tunnel, mine, underground |
| `ruins` | ruins, ruin, rubble, ghost-town |
| `boot-hill` | graveyard, cemetery, graves, crypt, tomb |
| `train` | train, station, depot |
| `coach` | coach, stagecoach, wagon |
| `landing` | harbour, harbor, port, dock, docks, pier |
| `raft` | boat, ferry, raft |
| `goods` | goods, barrels, crates |
| `lamps` | lamp, lamps |

Ways: `rail` (rail, railway, tracks); `trestle` (rail, railway, tracks); `trail` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

In `dry-gulch-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | desert, outside, garden, grass, plains, field, park, yard |
| `corral` | maze, hedge, corral, forest |
| `well` | fountain, water, pond, well |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `straw` | straw |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, police, sheriff |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, bank |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `stable` | stable, stables, barn, livery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway |
| `forge` | smithy, workshop, forge, blacksmith |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `trail` (path, road, trail, drive); `runner` (path, road, trail, drive).
