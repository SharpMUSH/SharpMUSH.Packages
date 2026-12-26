![Dry Gulch logo](logo.webp)

# Dry Gulch Tiles

A timber town in mesa country: false-front shops, a saloon, a fort, ranches, mines and a railway under a wide sky. One tile set for World maps, made to go with the Frontier theme. It works under any other theme too.

![Dry Gulch by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Dry Gulch**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-dry-gulch/dry-gulch
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Rails are a way of their own. Paint `rail` for the line; where it crosses water it becomes a trestle. Two places by two of `castle` make the stockade, and two by two of `ranch` make the ranch house. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Dry Gulch.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Dry Gulch in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Dry Gulch at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Night |
| `high-noon` | High noon |
| `sundown` | Sundown |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=high-noon
```

Under **Light, weather and sky** on the same tab you can add vultures and tumbleweeds to the air over the map.

## Terrain types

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
