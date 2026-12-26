![Quiet Heights logo](logo.webp)

# Quiet Heights Tiles

A mountain valley of ivory halls with violet and gold domes, lotus ponds, raked stone gardens, a walking labyrinth and a bell tower. One tile set for World maps, made to go with the Spiritual theme. It works under any other theme too.

![Quiet Heights by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Quiet Heights**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-quiet-heights/quiet-heights
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The halls belong to no real faith, so a game can give them one of its own. Two places by two of `castle` make the sanctuary, and two by two of `labyrinth` make the walking labyrinth. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Quiet Heights.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Quiet Heights in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Quiet Heights at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Night of lamps |
| `dawn` | Dawn |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=dawn
```

Under **Light, weather and sky** on the same tab you can add cranes and petals to the air over the map.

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
