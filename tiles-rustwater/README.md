![Rustwater logo](logo.webp)

# Rustwater Tiles

A painted harbour quarter gone to rust, with a cinema, a clinic and a scrapyard, and a second set for indoors: a police station, a morgue, a dance floor and a wrecked flat. Both sets go with the Precinct theme and work under any other theme too.

![Rustwater by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rustwater**, then choose **Review and apply**. For the inside of a building, pick **Rustwater Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rustwater/rustwater
&MAP`TILES <map>=tiles-rustwater/rustwater-indoors
```

## Town and land

`rustwater` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

This set is painted, not pixel art: 64 pixels to a place, with brush strokes in the land and the sea. Two places by two of `castle` make the ministry, and two by two of `crane` make the gantry crane with its containers. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rustwater.](shots/rooms.webp)

### Famous places

These words draw places that suit the Precinct theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `cinema` | An old cinema |
| `clinic` | The clinic |
| `canteen` | The workers' canteen |
| `nightclub` | A chapel turned nightclub |
| `school` | The school |
| `works` | The power works |
| `scrapyard` | A scrapyard |
| `slum` | Tin shacks |
| `fire-station` | The fire station |
| `office-block` | An office block of concrete |
| `boxing-hall` | A boxing hall |

![The famous places of Rustwater on a map of rooms.](shots/places.webp)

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
&MAP`LANDMARK here=police
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `rustwater-indoors`.

![A walled town in Rustwater with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Rustwater with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Rustwater in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Rustwater in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`rustwater-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Rustwater Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=police
```

Besides `police`, `interrogation`, `evidence`, `locker-room` and `boiler`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and police rooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | A departure board, a ticket machine and seats |
| `gym` | A boxing ring, a punching bag and weights |
| `wrecked` | A torn mattress and rubble |
| `canteen` | Counters and trays |
| `dance-floor` | Speakers and coloured lights |
| `morgue` | Tables and cold drawers |
| `control` | Consoles and screens |
| `cargo` | A container and crates |
| `union` | A banner, a lectern and chairs |

`classroom`, `stage` and `armoury` work in this set too. On a painted map, two places by two of `cargo` and `stage` make a larger picture.

![Rooms of this setting in Rustwater Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `tower`, `healer`, `restaurant`, `warehouse`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Rustwater.](shots/town-rooms.webp)

![Rustwater Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

## Palettes

In `night`, windows and lamps light up.

![Rustwater at night.](shots/night.webp)

![Rustwater Indoors at night.](shots/indoors-night.webp)

| Palette | In `rustwater` | In `rustwater-indoors` |
|---|---|---|
| `night` | Night | Night |
| `sleet` | Sleet |  |
| `last-light` | Last light | Last light |
| `neon` |  | Neon outside |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add gulls and old newspapers to the air over the map.

## Terrain types

In `rustwater`:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, stream, lake, sea, ocean, canal |
| `mud` | sand, beach, shore, coast, mudflat, swamp, marsh |
| `grass` | grass, plains, plain, field, grassland, meadow, wasteland |
| `hills` | hills, hill, plateau, highland |
| `forest` | forest, wood, woods, lightforest, darkforest |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, quarry |
| `paving` | city, street, square, plaza, paving |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, apartments, building |
| `shop` | shop, store, market, shops, kiosk |
| `hostel` | inn, tavern, bar, pub, hotel, hostel |
| `garage` | smithy, forge, blacksmith, workshop, garage |
| `mission` | temple, church, chapel, shrine, cathedral |
| `bookshop` | library, archive, study, museum, bookshop |
| `union-hall` | hall, government, town-hall, court, union |
| `precinct` | barracks, guard, garrison, police, precinct |
| `lockup` | prison, jail, cell, dungeon |
| `mast` | tower, spire, radio, mast, lighthouse |
| `tram-shed` | stable, stables, depot, tram, warehouse |
| `underpass` | subway, underground, underpass, station |
| `ministry` | castle, palace, manor, fort, fortress, keep, stronghold, ministry |
| `crane` | crane, shipyard, containers, terminal |
| `ruins` | ruins, ruin, rubble |
| `cars` | car, cars, parking |
| `dry-fountain` | fountain, well, statue, monument |
| `drain` | cave, cavern, tunnel, sewer, cellar |
| `graveyard` | graveyard, cemetery, graves, crypt |
| `pier` | harbour, harbor, port, dock, docks, pier |
| `boats` | boat, boats, ferry, ship, wreck |
| `allotment` | farmland, farm, crops, wheat, garden, park, allotment |
| `lamps` | lamp, lamps |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `clinic` | hospital, clinic, healer, infirmary, morgue |
| `canteen` | restaurant, cafe, diner, canteen |
| `cinema` | theatre, theater, cinema, opera |
| `works` | factory, works, power-station, tannery, industry |
| `school` | school, university, academy |
| `scrapyard` | scrapyard, junkyard, scrap |
| `chapel-club` | nightclub, club, disco, dance-hall |
| `shacks` | slum, shanty, shacks, fishing-village, camp |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `fire-station` | fire-station |
| `office-block` | office, offices, bank, office-block |
| `boxing-hall` | arena, stadium, boxing-hall, gym |
| `town-wall` | wall, town-wall, barricade, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `rustwater-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `boards` | planks |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, bureau |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home, apartments |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, underground |
| `prison` | prison, jail, cell, brig, lockup |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, locker-room, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, healer |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `police` | police, precinct, squad-room, watch |
| `interrogation` | interrogation, questioning |
| `evidence` | evidence, archive-room, records |
| `boiler` | boiler, boiler-room, engine-room, machinery, factory, works, power-station |
| `wrecked` | wrecked, ruin, squat, abandoned, slum, shanty, shacks |
| `cafeteria` | cafeteria, canteen, restaurant, mess, diner |
| `dance-floor` | nightclub, club, dance-floor, disco |
| `morgue` | morgue, mortuary, autopsy, laboratory |
| `control` | control, radio-room, command, studio, tower, mast, radio |
| `cargo` | cargo, container, warehouse, freight, storage-bay, crane, terminal |
| `union` | union, meeting, assembly, party-office |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse |
| `armoury` | armoury, armory, gunsmith, weapon-room |
| `waiting-room` | waiting-room, station, bus-station, ticket-office |
| `gym` | gym, boxing-hall, arena, boxing-ring |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
