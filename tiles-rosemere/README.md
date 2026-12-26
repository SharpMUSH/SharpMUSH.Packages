![Rosemere logo](logo.webp)

# Rosemere Tiles

A lakeside town of pastel houses and rose gardens, and a second set for indoors: a ballroom, a conservatory, a tea room and a dressing room. Both sets go with the Romance theme and work under any other theme too.

![Rosemere by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rosemere**, then choose **Review and apply**. For the inside of a building, pick **Rosemere Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rosemere/rosemere
&MAP`TILES <map>=tiles-rosemere/rosemere-indoors
```

## Town and land

`rosemere` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The garden is a ground of its own, with flower beds and rose arbours. Farmland is lavender. Two places by two of `manor` make the great house, and two by two of `ballroom` make the ballroom. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rosemere.](shots/rooms.webp)

The 2.5D view shows the same pictures standing up:

![Rosemere in the 2.5D view.](shots/slant.webp)

## Indoors

`rosemere-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Rosemere Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=ballroom
```

Besides `ballroom`, `conservatory`, `tea-room` and `dressing`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and ballrooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Rosemere Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Rosemere at night.](shots/night.webp)

![Rosemere Indoors at night.](shots/indoors-night.webp)

| Palette | In `rosemere` | In `rosemere-indoors` |
|---|---|---|
| `night` | Evening | Candlelight |
| `sunset` | Sunset | Sunset |
| `moonlight` | Moonlight | Moonlight |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add butterflies and doves to the air over the map.

## Terrain types

In `rosemere`:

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

In `rosemere-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | garden, grass, outside, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `marble` | marble |
| `glass-tiles` | terrace |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway |
| `ballroom` | ballroom, music, music-room, dance |
| `tea-room` | tea-room, cafe, bakery |
| `dressing` | dressing, dressing-room, boudoir, tailor |
| `glasshouse` | conservatory, greenhouse, winter-garden, florist |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
