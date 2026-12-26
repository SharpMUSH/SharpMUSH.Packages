![Lamplight Bay logo](logo.webp)

# Lamplight Bay Tiles

A small fishing harbour with piers, dunes and a lighthouse, and a second set for indoors: a tavern, a boat shed, a net store and a lamp room. Both sets go with the Harbor Night and Harbor Morning themes and work under any other theme too.

![Lamplight Bay by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Lamplight Bay**, then choose **Review and apply**. For the inside of a building, pick **Lamplight Bay Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-lamplight-bay/lamplight-bay
&MAP`TILES <map>=tiles-lamplight-bay/lamplight-bay-indoors
```

## Town and land

`lamplight-bay` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Paint `beach` between the town and the sea; net sheds, wrecks and beach huts stand on it. Two places by two of `castle` make the headland with the great lighthouse. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Lamplight Bay.](shots/rooms.webp)

The 2.5D view shows the same pictures standing up:

![Lamplight Bay in the 2.5D view.](shots/slant.webp)

## Indoors

`lamplight-bay-indoors` draws a building from its rooms: walls, doors, windows, and the furniture of what each room is for.

![The rooms of a building in Lamplight Bay Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=tavern
```

Besides `boat-shed`, `net-store`, `chart-room` and `lamp-room`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and net stores next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

![Lamplight Bay Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Palettes

In `night`, windows and lamps light up.

![Lamplight Bay at night.](shots/night.webp)

![Lamplight Bay Indoors at night.](shots/indoors-night.webp)

| Palette | In `lamplight-bay` | In `lamplight-bay-indoors` |
|---|---|---|
| `night` | Harbour night | Night |
| `morning` | Morning mist | Morning mist |
| `dusk` | Dusk |  |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add gulls to the air over the map.

## Terrain types

In `lamplight-bay`:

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

In `lamplight-bay-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | beach, sand, outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, chart-room |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, crew |
| `infirmary` | infirmary, clinic, hospital, surgery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway |
| `nets` | net-store, nets, chandlery |
| `boat-shed` | boathouse, boat-shed, dock, docks, harbour, harbor |
| `lamp-room` | lamp-room, lighthouse, tower |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
