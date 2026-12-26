![Black Spires logo](logo.webp)

# Black Spires Tiles

A dark modern city of black spires, gargoyles and red lamps, and a second set for indoors: a club, a chapel, a throne room and crypts. Both sets go with the Gothic Punk theme and work under any other theme too.

![Black Spires by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Black Spires**, then choose **Review and apply**. For the inside of a building, pick **Black Spires Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-black-spires/black-spires
&MAP`TILES <map>=tiles-black-spires/black-spires-indoors
```

## Town and land

`black-spires` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Streets have a broken white line, and a car can stand on them. Two places by two of `temple` make the cathedral, and two by two of `castle` make the stronghold. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Black Spires.](shots/rooms.webp)

The 2.5D view shows the same pictures standing up:

![Black Spires in the 2.5D view.](shots/slant.webp)

## Indoors

`black-spires-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Black Spires Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=club
```

Besides `club`, `throne`, `crypt`, `laboratory` and `sewer`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and club rooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Black Spires Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Black Spires at night.](shots/night.webp)

![Black Spires Indoors at night.](shots/indoors-night.webp)

| Palette | In `black-spires` | In `black-spires-indoors` |
|---|---|---|
| `night` | Night | Night |
| `red-sky` | Red sky | Red sky |
| `neon` |  | Neon |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add bats and ravens to the air over the map.

## Terrain types

In `black-spires`:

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

In `black-spires-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `boards` | planks |
| `dance` | dance-floor |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, underground, crypt, tomb, catacomb |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway |
| `club` | club, nightclub, ballroom, dance |
| `throne` | throne, court, audience |
| `laboratory` | laboratory, lab, morgue |
| `sewer` | sewer, tunnel, sewers |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
