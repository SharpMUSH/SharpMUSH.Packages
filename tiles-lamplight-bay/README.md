![Lamplight Bay logo](logo.webp)

# Lamplight Bay Tiles

A small fishing harbour with a ferry terminal, a fish market and a fairground, and a second set for indoors: a tavern, a ship's bridge, a cafe and a whale museum. Both sets go with the Harbor Night and Harbor Morning themes and work under any other theme too.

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

### Famous places

These words draw places that suit the Harbor Night and Harbor Morning themes. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `ferry-terminal` | The ferry terminal |
| `fish-market` | The fish market under its awning |
| `cafe` | A cafe with parasols |
| `school` | The village school |
| `clinic` | The clinic |
| `radio` | A weather station with its mast |
| `fairground` | A funfair with a big wheel |
| `smock-mill` | A white windmill |
| `lifeboat-station` | The lifeboat station with its slipway |
| `harbour-office` | The harbour office with signal flags |

![The famous places of Lamplight Bay on a map of rooms.](shots/places.webp)

### Streets

An exit is an ordinary street. Set `alley` or `avenue` on it for a narrow or a wide one, and set the distance between rooms to 6 or 8 to leave space for more houses:

```
&ENVIRONMENT East=avenue
&MAP`SPACING <map>=6
```

Houses turn their fronts to the street beside them.

### Buildings you can enter

Rooms can stand inside the town. Give each one the terrain `inside`, and say what it is for as its landmark:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=tavern
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `lamplight-bay-indoors`.

![A walled town in Lamplight Bay with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Lamplight Bay with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Lamplight Bay in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Lamplight Bay in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`lamplight-bay-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Lamplight Bay Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=tavern
```

Besides `boat-shed`, `net-store`, `chart-room` and `lamp-room`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and net stores next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | The ferry ticket office and a round bench |
| `barn` | Sheep in pens, and bales of hay |
| `mill-room` | Millstones, a gear wheel and sacks of flour |
| `wheelhouse` | A ship's wheel and charts |
| `radio-room` | A radio set and a globe |
| `fish-market` | Fish on ice, crates and a scale |
| `whale-hall` | A whale skeleton and an anchor |
| `cafe` | Small tables and a coffee counter |

`classroom` and `stage` work in this set too. On a painted map, two places by two of `whale-hall` and `stage` make a larger picture.

![Rooms of this setting in Lamplight Bay Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `stable`, `mill`, `tower`, `laboratory`, `healer`, `restaurant`, `warehouse`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Lamplight Bay.](shots/town-rooms.webp)

![Lamplight Bay Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `school` | school, academy, college |
| `cafe` | restaurant, cafe, diner |
| `fish-market` | fish-market, market-hall, stalls |
| `clinic` | hospital, clinic, healer, infirmary, apothecary |
| `ferry-terminal` | station, ferry-terminal, terminus |
| `weather-station` | antenna, mast, radio, weather-station, laboratory |
| `fairground` | theatre, funfair, fairground, amusement, arena, pavilion |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `smock-mill` | mill, windmill, watermill, smock-mill |
| `lifeboat-station` | fire-station, lifeboat, lifeboat-station |
| `harbour-office` | office, offices, bank, harbour-office |
| `town-wall` | wall, town-wall, sea-wall, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `lane` (road, path, trail); `jetty` (road, path, trail); `bridge` (bridge, jetty, boardwalk); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `lamplight-bay-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | beach, sand, outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, chart-room, police, harbour-office |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, warehouse, cave, underground |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market, tearoom |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, crew, fire-station, lifeboat-station, coastguard |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, healer |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `nets` | net-store, nets, chandlery |
| `boat-shed` | boathouse, boat-shed, dock, docks, harbour, harbor |
| `lamp-room` | lamp-room, lighthouse, tower |
| `cafe` | cafe, restaurant, diner, coffee-house |
| `bridge` | bridge, wheelhouse, control, command |
| `radio-room` | radio-room, radio, wireless, weather-room, laboratory, weather-station |
| `museum` | museum, exhibit, whale-hall |
| `fish-hall` | fish-market, cannery, market-hall, factory |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena, fairground |
| `waiting-room` | waiting-room, station, ferry-terminal, ticket-office |
| `barn` | stable, stables, barn, sheep-pen |
| `mill-room` | mill, windmill, mill-room |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
