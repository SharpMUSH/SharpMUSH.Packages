![Black Spires logo](logo.webp)

# Black Spires Tiles

A dark modern city of black spires, gargoyles, tenements and red lamps, with old graveyards and bare woods around it. One tile set for World maps, made to go with the Gothic Punk theme. It works under any other theme too.

![Black Spires by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Black Spires**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-black-spires/black-spires
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Streets have a broken white line, and a car can stand on them. Two places by two of `temple` make the cathedral, and two by two of `castle` make the stronghold. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Black Spires.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Black Spires in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Black Spires at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Night |
| `red-sky` | Red sky |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=red-sky
```

Under **Light, weather and sky** on the same tab you can add bats and ravens to the air over the map.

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
| `village` | town, village, settlement, hamlet, slum |
| `house` | home, house, houses, cottage, residential, apartments, building |
| `tower-block` | downtown, office, offices, skyscraper |
| `shop` | shop, store, market, shops |
| `club` | inn, tavern, bar, pub, hotel, club, nightclub |
| `garage` | smithy, forge, blacksmith, workshop, garage |
| `library` | library, archive, study, museum |
| `city-hall` | hall, government, town-hall, court |
| `station` | barracks, guard, garrison, police, precinct |
| `prison` | prison, jail, cell, asylum |
| `clock` | tower, spire, clock, lighthouse |
| `subway` | cave, cavern, tunnel, underground, sewer, subway, metro |
| `cathedral` | temple, church, chapel, shrine, cathedral, abbey |
| `stronghold` | castle, palace, manor, fort, fortress, keep, stronghold, base, estate |
| `graveyard` | graveyard, cemetery, graves, barrow |
| `crypt` | crypt, tomb, catacomb, mausoleum, dungeon |
| `ruins` | ruins, ruin, rubble |
| `fountain` | fountain, well |
| `statue` | statue, monument |
| `car-park` | parking, car-park, cars, traffic |
| `wharf` | harbour, harbor, port, dock, docks, pier |
| `barge` | boat, ferry, ship |
| `lamps` | lamp, lamps |
| `dead-wood` | dead-forest, haunted, blight |
| `marsh` | swamp, marsh, mire, bog, fen |

Ways: `road` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).
