![Gaslight Row logo](logo.webp)

# Gaslight Row Tiles

A foggy city of brick terraces and gas lamps, with a park, a theatre, seance rooms, an observatory and a ring of standing stones. One tile set for World maps, made to go with the Gaslight Occult theme. It works under any other theme too.

![Gaslight Row by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Gaslight Row**, then choose **Review and apply**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-gaslight-row/gaslight-row
```

It draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The park is a ground of its own, with flower beds, lamps and a bandstand. Two places by two make the large picture of `theatre`, of `castle` (a mansion behind railings) and of `stones` (the ring). One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Gaslight Row.](shots/rooms.webp)

The 3D view shows the same pictures standing up:

![Gaslight Row in the 2.5D view.](shots/slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Gaslight Row at night.](shots/night.webp)

| Palette | Name |
|---|---|
| `night` | Night |
| `fog` | Yellow fog |
| `ectoplasm` | Ectoplasm |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=fog
```

Under **Light, weather and sky** on the same tab you can add moths and spirits to the air over the map.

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
| `park` | park, garden, gardens, square-garden |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, apartments, building |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | smithy, forge, blacksmith, workshop |
| `seance` | seance, medium, fortune-teller, occult |
| `museum` | library, archive, study, museum |
| `town-hall` | hall, government, town-hall, court |
| `constabulary` | barracks, guard, garrison, police |
| `gaol` | prison, jail, cell, asylum |
| `observatory` | tower, spire, observatory, lighthouse |
| `church` | temple, church, chapel, shrine, cathedral, abbey |
| `mews` | stable, stables |
| `underground` | cave, cavern, tunnel, underground, sewer, subway |
| `theatre` | theatre, opera, music-hall |
| `mansion` | castle, palace, manor, fort, fortress, keep, stronghold, base, estate, lodge |
| `stones` | stones, stone-circle, henge, ritual, crystal, crystals |
| `graveyard` | graveyard, cemetery, graves, barrow |
| `vault` | crypt, tomb, catacomb, mausoleum, dungeon |
| `ruins` | ruins, ruin, rubble |
| `glasshouse` | greenhouse, glasshouse, conservatory |
| `bandstand` | bandstand, pavilion |
| `fountain` | fountain, well, statue, monument |
| `cab` | cab, carriage, coach |
| `wharf` | harbour, harbor, port, dock, docks, pier |
| `barge` | boat, ferry, ship |
| `lamps` | lamp, lamps |
| `crops` | farmland, farm, crops, wheat, allotment |

Ways: `street` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).
