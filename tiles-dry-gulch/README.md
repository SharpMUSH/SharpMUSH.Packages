![Dry Gulch logo](logo.webp)

# Dry Gulch Tiles

A timber town in mesa country, with a railway depot, a stamp mill, a rodeo and a fort, and a second set for indoors: a saloon, a bank, a jail and a mine. Both sets go with the Frontier theme and work under any other theme too.

![Dry Gulch by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Dry Gulch**, then choose **Review and apply**. For the inside of a building, pick **Dry Gulch Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-dry-gulch/dry-gulch
&MAP`TILES <map>=tiles-dry-gulch/dry-gulch-indoors
```

## Town and land

`dry-gulch` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

Rails are a way of their own. Paint `rail` for the line; where it crosses water it becomes a trestle. Two places by two of `castle` make the stockade, and two by two of `ranch` make the ranch house. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Dry Gulch.](shots/rooms.webp)

### Famous places

These words draw places that suit the Frontier theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `depot` | The railway depot |
| `stamp-mill` | The ore mill with its headframe |
| `opera` | The opera house |
| `school` | The red schoolhouse |
| `doctor` | The doctor's house |
| `trading-post` | A log trading post with a wagon |
| `camp` | Tents around a fire |
| `rodeo` | The rodeo ring and its stand |
| `cookhouse` | A cookhouse with a canvas awning |
| `fire-house` | The fire house with its bell tower |
| `assay-office` | The assay office, where ore is tested |

![The famous places of Dry Gulch on a map of rooms.](shots/places.webp)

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
&MAP`LANDMARK here=saloon
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `dry-gulch-indoors`.

![A walled town in Dry Gulch with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Dry Gulch with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Dry Gulch in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Dry Gulch in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`dry-gulch-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Dry Gulch Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=saloon
```

Besides `saloon`, `sheriff` and `stable`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and stables next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | A ticket window with a clock, and a bench |
| `bank` | A vault door and a teller's window |
| `telegraph` | A printing press and a telegraph key |
| `mine` | Ore carts and a shaft |
| `undertaker` | Coffins and a workbench |

`classroom`, `stage` and `armoury` work in this set too. On a painted map, two places by two of `stage` make a larger picture.

![Rooms of this setting in Dry Gulch Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `stable`, `mill`, `laboratory`, `healer`, `restaurant`, `warehouse`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Dry Gulch.](shots/town-rooms.webp)

![Dry Gulch Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

## Palettes

In `night`, windows and lamps light up.

![Dry Gulch at night.](shots/night.webp)

![Dry Gulch Indoors at night.](shots/indoors-night.webp)

| Palette | In `dry-gulch` | In `dry-gulch-indoors` |
|---|---|---|
| `night` | Night | Night |
| `high-noon` | High noon | High noon |
| `sundown` | Sundown |  |
| `sepia` |  | Old photograph |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add vultures and tumbleweeds to the air over the map.

## Terrain types

In `dry-gulch`:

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
| `jail` | prison, jail, cell, sheriff, police |
| `livery` | stable, stables, barn |
| `water-tower` | tower, spire, lighthouse, tank |
| `fort` | castle, fort, fortress, keep, stronghold, base, barracks, guard, garrison |
| `ranch` | ranch, homestead |
| `corral` | corral, cattle, pasture-land, pen |
| `pump` | windmill, well, mill, fountain |
| `mine` | cave, cavern, tunnel, mine, underground |
| `ruins` | ruins, ruin, rubble, ghost-town |
| `boot-hill` | graveyard, cemetery, graves, crypt, tomb |
| `train` | train, locomotive |
| `coach` | coach, stagecoach, wagon |
| `landing` | harbour, harbor, port, dock, docks, pier |
| `raft` | boat, ferry, raft |
| `goods` | goods, barrels, crates |
| `lamps` | lamp, lamps |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `school` | school, schoolhouse, academy |
| `doctor` | healer, doctor, hospital, clinic, apothecary, barber, undertaker |
| `opera-house` | theatre, theater, opera, dance-hall |
| `depot` | station, depot, terminus, telegraph-office |
| `stamp-mill` | factory, works, stamp-mill, headframe, industry |
| `trading-post` | outpost, trading-post, warehouse |
| `camp` | camp, campsite, tents, wagon-camp |
| `rodeo` | arena, stadium, rodeo |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `cookhouse` | restaurant, cafe, diner, cookhouse |
| `fire-house` | fire-station, fire-house |
| `assay-office` | laboratory, lab, assay-office |
| `town-wall` | wall, town-wall, palisade, stockade |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `rail` (rail, railway, tracks); `trestle` (rail, railway, tracks); `trail` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `dry-gulch-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | desert, outside, garden, grass, plains, field, park, yard |
| `corral` | maze, hedge, corral, forest |
| `well` | fountain, water, pond, well |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `straw` | straw |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, police, sheriff |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home, ranch, homestead |
| `dining` | dining, dining-room, banquet, restaurant, cookhouse |
| `cellar` | cellar, vault, basement, storage, storeroom, warehouse, trading-post |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, doctor, healer, barber |
| `stable` | stable, stables, barn, livery |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `forge` | smithy, workshop, forge, blacksmith, laboratory, assay-office, factory, mill |
| `dirt` | dirt, mine-floor |
| `bank-hall` | bank, treasury, counting-house |
| `telegraph` | telegraph, newspaper, press, post-office |
| `mine` | mine, tunnel, shaft, diggings |
| `undertaker` | undertaker, funeral-parlour, mortuary, morgue |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena, dance-hall |
| `armoury` | armoury, armory, gunsmith, weapon-room |
| `waiting-room` | waiting-room, station, depot, ticket-office |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall, courthouse |

Ways: `trail` (path, road, trail, drive); `runner` (path, road, trail, drive).
