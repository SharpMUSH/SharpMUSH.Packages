![Rosemere logo](logo.webp)

# Rosemere Tiles

A lakeside town of pastel houses and rose gardens, with a manor, a ballroom, gazebos, swans and a white bridge. One tile set for World maps, made to go with the Romance theme. It works under any other theme too.

![Rosemere by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rosemere**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rosemere/rosemere
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The garden is a ground of its own, with flower beds and rose arbours. Farmland is lavender. Two places by two of `manor` make the great house, and two by two of `ballroom` make the ballroom. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rosemere.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Rosemere in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Rosemere at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Evening |
| `sunset` | Sunset |
| `moonlight` | Moonlight |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=sunset
```

Under **Light, weather and sky** on the same tab you can add butterflies and doves to the air over the map.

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
| `garden` | park, garden, gardens, rose-garden |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, building |
| `shop` | shop, store, market, shops, florist, tearoom |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | smithy, forge, blacksmith, workshop |
| `chapel` | temple, church, chapel, shrine, cathedral |
| `library` | library, archive, study, museum |
| `town-hall` | hall, government, town-hall, court |
| `theatre` | theatre, opera, music-hall |
| `gatehouse` | barracks, guard, garrison, police |
| `lockup` | prison, jail, cell, dungeon |
| `rose-tower` | tower, spire |
| `stable` | stable, stables, mews |
| `manor` | castle, palace, manor, fort, fortress, keep, stronghold, villa, estate |
| `ballroom` | ballroom, dance-hall, gala |
| `gazebo` | gazebo, pavilion, bandstand |
| `maze` | maze, hedge-maze, labyrinth |
| `folly` | ruins, ruin, folly |
| `graveyard` | graveyard, cemetery, graves, crypt |
| `grotto` | cave, cavern, tunnel, underground, grotto |
| `fountain` | fountain, well, statue, monument |
| `carriage` | carriage, cab, coach |
| `landing` | harbour, harbor, port, dock, docks, pier, landing |
| `swans` | swans, swan |
| `rowing-boat` | boat, boats, ferry, ship |
| `lamps` | lamp, lamps |
| `lavender` | farmland, farm, crops, wheat, lavender |

Ways: `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).
