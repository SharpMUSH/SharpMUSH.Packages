![Rustwater logo](logo.webp)

# Rustwater Tiles

A painted harbour quarter gone to rust, and a second painted set for indoors: a police station, cells, tenement flats, a bar and a boiler room. Both sets go with the Precinct theme and work under any other theme too.

![Rustwater by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rustwater**, then choose **Review and apply**. For the inside of a building, pick **Rustwater Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rustwater/rustwater
&MAP`TILES <map>=tiles-rustwater/rustwater-indoors
```

## Town and land

`rustwater` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

This set is painted, not pixel art: 64 pixels to a place, with brush strokes in the land and the sea. Two places by two of `castle` make the ministry, and two by two of `crane` make the gantry crane with its containers. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rustwater.](shots/rooms.webp)

The 2.5D view shows the same pictures standing up:

![Rustwater in the 2.5D view.](shots/slant.webp)

## Indoors

`rustwater-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Rustwater Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=police
```

Besides `police`, `interrogation`, `evidence`, `locker-room` and `boiler`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and police rooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Rustwater Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Rustwater at night.](shots/night.webp)

![Rustwater Indoors at night.](shots/indoors-night.webp)

| Palette | In `rustwater` | In `rustwater-indoors` |
|---|---|---|
| `night` | Night | Night |
| `sleet` | Sleet |  |
| `last-light` | Last light | Last light |
| `neon` |  | Neon outside |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add gulls and old newspapers to the air over the map.

## Terrain types

In `rustwater`:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, stream, lake, sea, ocean, canal |
| `mud` | sand, beach, shore, coast, mudflat, swamp, marsh |
| `grass` | grass, plains, plain, field, grassland, meadow, wasteland |
| `hills` | hills, hill, plateau, highland |
| `forest` | forest, wood, woods, lightforest, darkforest |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, quarry |
| `paving` | city, street, square, plaza, paving |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, apartments, building |
| `shop` | shop, store, market, shops, kiosk |
| `hostel` | inn, tavern, bar, pub, hotel, hostel |
| `garage` | smithy, forge, blacksmith, workshop, garage |
| `mission` | temple, church, chapel, shrine, cathedral |
| `bookshop` | library, archive, study, museum, bookshop |
| `union-hall` | hall, government, town-hall, court, union |
| `precinct` | barracks, guard, garrison, police, precinct |
| `lockup` | prison, jail, cell, dungeon |
| `mast` | tower, spire, radio, mast, lighthouse |
| `tram-shed` | stable, stables, depot, tram, warehouse |
| `underpass` | subway, underground, underpass, station |
| `ministry` | castle, palace, manor, fort, fortress, keep, stronghold, ministry |
| `crane` | crane, shipyard, containers, terminal, factory |
| `ruins` | ruins, ruin, rubble |
| `cars` | car, cars, parking |
| `dry-fountain` | fountain, well, statue, monument |
| `drain` | cave, cavern, tunnel, sewer, cellar |
| `graveyard` | graveyard, cemetery, graves, crypt |
| `pier` | harbour, harbor, port, dock, docks, pier |
| `boats` | boat, boats, ferry, ship, wreck |
| `allotment` | farmland, farm, crops, wheat, garden, park, allotment |
| `lamps` | lamp, lamps |

Ways: `road` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

In `rustwater-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `boards` | planks |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley, canteen |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, bureau |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, underground |
| `prison` | prison, jail, cell, brig, lockup |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, locker-room |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway |
| `police` | police, precinct, squad-room, watch |
| `interrogation` | interrogation, questioning |
| `evidence` | evidence, archive-room, records |
| `boiler` | boiler, boiler-room, engine-room, machinery |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
