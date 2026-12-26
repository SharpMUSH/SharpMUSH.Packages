![Lamplight Bay logo](logo.webp)

# Lamplight Bay Tiles

A small fishing harbour: painted board houses, shops with striped awnings, piers, boats, sand dunes and a striped lighthouse. One tile set for World maps, made to go with the Harbor Night and Harbor Morning themes. It works under any other theme too.

![Lamplight Bay by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Lamplight Bay**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-lamplight-bay/lamplight-bay
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Paint `beach` between the town and the sea; net sheds, wrecks and beach huts stand on it. Two places by two of `castle` make the headland with the great lighthouse. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Lamplight Bay.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Lamplight Bay in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Lamplight Bay at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Harbour night |
| `morning` | Morning mist |
| `dusk` | Dusk |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=morning
```

Under **Light, weather and sky** on the same tab you can add gulls to the air over the map.

## Terrain types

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
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, building |
| `shop` | shop, store, market, shops, chandlery |
| `inn` | inn, tavern, bar, pub, hotel |
| `boatyard` | smithy, forge, blacksmith, workshop, boatyard, shipyard |
| `chapel` | temple, church, chapel, shrine, cathedral |
| `library` | library, archive, study, museum |
| `town-hall` | hall, government, town-hall, court |
| `coastguard` | barracks, guard, garrison, police, coastguard |
| `lockup` | prison, jail, cell, dungeon |
| `barn` | stable, stables, barn |
| `cannery` | factory, cannery, warehouse, storehouse |
| `net-shed` | net-shed, shed, boathouse |
| `lighthouse` | tower, spire, lighthouse |
| `head-light` | castle, palace, manor, fort, fortress, keep, stronghold, headland, great-lighthouse |
| `beach-things` | beach-hut, picnic, camp |
| `sea-cave` | cave, cavern, tunnel, underground, cellar |
| `wreck` | ruins, ruin, wreck, shipwreck |
| `graveyard` | graveyard, cemetery, graves, crypt |
| `fountain` | fountain, well, statue, monument |
| `pier` | harbour, harbor, port, dock, docks, pier |
| `boats` | boat, boats, ferry, ship |
| `lamps` | lamp, lamps |
| `crops` | farmland, farm, crops, wheat, garden, allotment |

Ways: `lane` (road, path, trail); `jetty` (road, path, trail); `bridge` (bridge, jetty, boardwalk).
