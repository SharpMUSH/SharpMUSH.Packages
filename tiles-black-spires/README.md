![Black Spires logo](logo.webp)

# Black Spires Tiles

A dark modern city of black spires, with a hospital, a theatre and an elevated railway, and a second set for indoors: a club, a crypt, a museum and a metro platform. Both sets go with the Gothic Punk theme and work under any other theme too.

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

### Famous places

These words draw places that suit the Gothic Punk theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `hospital` | The city hospital |
| `university` | The old university |
| `theatre` | A theatre with a lit canopy |
| `diner` | An all-night diner |
| `station` | An elevated railway station |
| `factory` | The ironworks |
| `fight-pit` | A ring of stone for fights |
| `fire-hall` | A fire station with a tall tower |
| `signal-mast` | A radio mast |

![The famous places of Black Spires on a map of rooms.](shots/places.webp)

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
&MAP`LANDMARK here=club
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `black-spires-indoors`.

![A walled town in Black Spires with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Black Spires with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Black Spires in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Black Spires in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`black-spires-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Black Spires Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=club
```

Besides `club`, `throne`, `crypt`, `laboratory` and `sewer`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and club rooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `clock-room` | The wheels, weights and dial of a tower clock |
| `haven` | A coffin, a curtained alcove and red chairs |
| `art-gallery` | Paintings and statues |
| `metro` | A platform with a map and ticket gates |
| `garage` | Motorbikes and tools |

`classroom`, `stage` and `armoury` work in this set too. On a painted map, two places by two of `metro` and `stage` make a larger picture.

![Rooms of this setting in Black Spires Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `tower`, `healer`, `restaurant`, `warehouse`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Black Spires.](shots/town-rooms.webp)

![Black Spires Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `hospital` | hospital, clinic, infirmary, morgue, healer |
| `university` | school, university, academy, college |
| `theatre` | theatre, theater, cinema, opera |
| `diner` | restaurant, diner, cafe |
| `elevated` | station, terminus, train, tram |
| `factory` | factory, warehouse, works, industry, foundry, depot |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `fight-pit` | arena, stadium, fight-pit |
| `fire-hall` | fire-station, fire-hall |
| `signal-mast` | antenna, mast, dish, signal-mast |
| `town-wall` | wall, town-wall, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `black-spires-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `boards` | planks |
| `dance` | dance-floor |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, police |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home, apartments, penthouse-flat |
| `dining` | dining, dining-room, banquet, restaurant, diner, cafe |
| `cellar` | cellar, vault, basement, storage, storeroom, underground, crypt, tomb, catacomb |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, healer |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `club` | club, nightclub, ballroom, dance |
| `throne` | throne, court, audience, castle, palace |
| `laboratory` | laboratory, lab, morgue |
| `sewer` | sewer, tunnel, sewers |
| `haven` | haven, lair, sanctum, tomb-chamber |
| `museum` | museum, art-gallery, exhibit, penthouse |
| `platform` | platform, subway, metro, underground-station, station, train, tram |
| `garage` | garage, warehouse, loading-bay, storage-bay, factory |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena |
| `armoury` | armoury, armory, gunsmith, weapon-room |
| `clock-room` | clock-room, clock, tower, belfry |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
