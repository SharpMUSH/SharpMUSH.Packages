![Rustwater logo](logo.webp)

# Rustwater Tiles

A painted harbour quarter gone to rust: peeling tenements, a police station, a shell-scarred ministry, a gantry crane and wet cobbles. One tile set for World maps, made to go with the Precinct theme. It works under any other theme too.

![Rustwater by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rustwater**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rustwater/rustwater
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

This set is painted, not pixel art: 64 pixels to a place, with brush strokes in the land and the sea. Two places by two of `castle` make the ministry, and two by two of `crane` make the gantry crane with its containers. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rustwater.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Rustwater in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Rustwater at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Night |
| `sleet` | Sleet |
| `last-light` | Last light |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=sleet
```

Under **Light, weather and sky** on the same tab you can add gulls and old newspapers to the air over the map.

## Terrain types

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
