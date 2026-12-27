![Modern Japan Tiles logo](logo.webp)

# Modern Japan Tiles

Three pixel tile sets for World maps, from the cities of Japan today: the whole city, one neighbourhood, and the rooms inside.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-modern-japan/loop-line
```

The sets come at two sizes. Loop Line is for a map of the whole city, where a neighbourhood is a few squares. Back Streets draws one neighbourhood street by street, with a room of the game for each part of a street. City Rooms is the inside of its buildings.

The sets of the land and of the streets draw the standard terrain types, such as `field`, `beach`, `city` and `tower`, so a map painted for another set can use them. Each also has types of its own, such as `ferris-wheel`, `lattice-tower` or `convenience-store`. For a standard type that one lacks, it draws the nearest it has.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=station
```

With a set of streets, rooms such as a kitchen or a hallway that lead into each other are drawn as one house. The house has a roof, which lifts for the players who walk in, and the rooms under it use the set of the rooms inside.

An exit can be a narrow alley or a wide avenue instead of a road:

```
&ENVIRONMENT north=alley
```

To put a wall round a town, give the room at its gate the landmark `gatehouse`. On a painted map, draw the wall with the terrain `wall` and its gates with `gatehouse`. A wall can run straight or at a slant, and where it crosses a river it gets a water gate; paint the river after the wall.

Where an exit leads up or down to a room on another level, every set draws stairs that go that way, also in the streets and in cellars.

In the 2.5D and 3D views, the buildings and most of the furniture are solid, so you can turn the map and see them from the side and from behind. Trees, lamps and small pieces are flat pictures that always face you.

A set of the rooms inside draws walls round the rooms, doors where the exits lead through them, and a little furniture for each kind of room, with open floor for people. Working rooms such as `hospital`, `police` and `workshop` have pieces of their own too. Name the kind as the room's terrain, or choose a ground of the set:

```
&ENVIRONMENT here=kitchen
&MAP`TILE here=arcade
```

Each set has the palette `night`, in which windows, lamps and fires light up. To add one of a set's sky effects, name it on the map:

```
&MAP`EFFECT`SKY Westmarch={"kind":"sky","sprite":"petals"}
```

## Loop Line

A modern city by the bay, with cherry trees, a railway, a red lattice tower and a snow-capped mountain behind it. It also has a stadium, an airport, a subway and a busy crossing.

![A city with a station, a red and white tower and a ferris wheel by blue water, under a snow-capped mountain.](shots/loop-line.webp)

At night:

![The city at night, with lit windows and signs.](shots/loop-line-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Cherry petals (`petals`), Gulls (`gulls`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `rice` | farmland, farm, rice, paddy |
| `crops` | garden, crops, vegetables, allotment, pasture, wheat |
| `cherry` | cherry-trees, cherry, blossom, blossoms |
| `park` | park, playground, greenhouse, fountain |
| `village` | village, hamlet, settlement |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave |
| `volcano` | great-mountain, sacred-mountain, volcano |
| `paving` | street, plaza, square, paving, city |
| `town` | town, house, home, houses, suburb, cottage |
| `flats` | apartments, flats, residential, tenement |
| `neon` | neon-street, nightlife, shopping-street, arcade |
| `offices` | downtown, offices, skyscraper, building, office, bank |
| `konbini` | convenience-store, store |
| `market` | shop, shops, market, marketplace, bazaar, bookshop, bakery |
| `gateway` | gate, arch, shopping-arch |
| `izakaya` | inn, tavern, pub, bar, restaurant, ramen-shop, noodle-bar, diner |
| `hotel` | hotel |
| `bath` | bathhouse, bath, hot-spring |
| `school` | school, academy, university |
| `hospital` | hospital, clinic, healer, pharmacy, vet |
| `police` | police, police-box, prison, jail, police-station |
| `fire` | fire-station, barracks, guard, garrison |
| `library` | library, archive, study, museum, laboratory |
| `hall` | hall, city-hall, manor, government, town-hall |
| `works` | smithy, factory, workshop, warehouse, garage, forge, mill |
| `barn` | stable, stables, barn |
| `temple` | temple, monastery, church, chapel |
| `shrine` | shrine |
| `castle` | castle, palace, fortress, fort, keep, stronghold, base |
| `tower` | lattice-tower, tower, spire, monument, lighthouse, antenna |
| `station` | station, railway-station, platform, train-station |
| `wheel` | ferris-wheel, funfair, amusement |
| `crane` | docks, dock, crane, container-port, harbor |
| `ship` | ship, ferry, harbour, port, pier |
| `fishing` | boat, boats, fishing |
| `crossing` | crossing, crosswalk, intersection, junction |
| `stadium` | stadium, ballpark, arena |
| `subway` | subway, subway-entrance, metro, underground |
| `airport` | airport, airfield, hangar, spaceport |
| `karaoke` | karaoke, nightclub, club, music-hall, theatre |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `ruins` | ruins, ruin, rubble |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs, stairs, stairway |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail, highway); `bridge` (bridge); `rail` (railway, rail, train, tracks, tram); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Back Streets

A neighbourhood of the city, street by street: small houses with tiled roofs, blocks of flats, a convenience store, a ramen shop, a school, drink machines, parked vans and cherry trees.

![Quiet streets of small houses, with drink machines, parked vans, street lamps and gardens behind low walls.](shots/side-street.webp)

At night:

![The same streets at night, with shop signs and street lamps lit.](shots/side-street-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Cherry petals (`petals`), Gulls (`gulls`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `sand` | beach, sand, shore, desert, dunes, wasteland |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `flowers` | flowers, flowerbed, wildflowers, heath, bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave, great-mountain, sacred-mountain |
| `paving` | street, plaza, square, paving, city |
| `yard` | yard, alley-corner, backyard |
| `home` | home, house, houses, cottage, residential, town, village, settlement, hamlet, suburb |
| `konbini` | convenience-store, store |
| `shop` | shop, shops, bookshop, bakery |
| `izakaya` | inn, tavern, pub, bar, restaurant |
| `ramen` | ramen-shop, noodle-bar, diner |
| `clinic` | clinic, pharmacy, vet, healer |
| `garage` | smithy, workshop, garage, forge |
| `flats` | apartments, flats, tenement |
| `neon` | neon-street, nightlife, shopping-street, arcade |
| `offices` | downtown, offices, office, skyscraper, building, bank |
| `karaoke` | karaoke, nightclub, club, music-hall, theatre |
| `hotel` | hotel |
| `school` | school, academy, university |
| `hospital` | hospital |
| `police` | police, police-box, police-station, prison, jail |
| `fire` | fire-station, barracks, guard, garrison |
| `library` | library, archive, study, museum |
| `hall` | hall, city-hall, town-hall, manor, government, palace |
| `works` | factory, warehouse, laboratory, ruins, ruin, rubble, stable, stables, crane, container-port |
| `station` | station, train-station, spaceport, platform, railway-station |
| `subway` | subway, subway-entrance, metro, underground, sewer |
| `airport` | airport, airfield, hangar |
| `stadium` | stadium, ballpark, arena |
| `tower` | tower, lattice-tower, antenna, spire, lighthouse |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `wheel` | ferris-wheel, funfair, amusement |
| `temple` | temple, monastery, church, chapel |
| `shrine` | shrine |
| `bath` | bathhouse, bath-house, hot-spring, bath |
| `gateway` | gate, arch, shopping-arch |
| `market` | market, marketplace, bazaar |
| `park` | park, playground, fountain, monument, greenhouse |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `cherry` | cherry-trees, cherry, blossom, blossoms |
| `crossing` | crossing, crosswalk, intersection, junction |
| `ship` | ship, ferry, harbour, harbor, port, dock, docks, pier |
| `fishing` | boat, boats, fishing |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat, swamp, marsh, bog |
| `patch` | allotment, kitchen-garden, backyard-garden, garden, vegetables |
| `kerbside` | kerbside, parking, bicycles, vending-machines |
| `lamps` | lamp, lantern, streetlamp |
| `snow` | snow, ice, tundra, snowfield |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps` | stairs, stairway |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## City Rooms

Flats, shops, offices, classrooms, bars and arcades of a city today, with a karaoke room, a ramen shop, a train and a station platform. Only this set has a `claw-machine`, `capsule-toys`, a `photo-booth`, a `piano`, a `sushi-bar` and a `capsule-hotel`.

![Rooms off a bright hall: a ramen shop, a classroom, an office, a karaoke room, a living room, a bathroom and a train.](shots/city-rooms.webp)

At night:

![The rooms at night, with screens and lamps lit.](shots/city-rooms-night.webp)

Palettes: Night (`night`), Sunset (`sunset`), Neon (`neon`).

Sky effects: Dust in the light (`dust`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, station, side-door |
| `boards` | boards, wooden-floor |
| `living` | parlour, parlor, lounge, sitting-room, living-room, apartment, home |
| `tiles` | tiles, tiled-floor |
| `kitchen` | kitchen, scullery, pantry |
| `carpet` | carpet, rug |
| `office` | office, study |
| `concrete` | concrete |
| `stores` | cellar, vault, basement, storeroom, storage, warehouse, mill |
| `library` | library, archive, laboratory, museum |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters, hotel |
| `bath` | bath, bathroom, washroom, bathhouse, hot-spring |
| `laundry` | laundry |
| `shop` | shop, store, convenience-store, market |
| `classroom` | classroom, school |
| `lectern` | blackboard, lecture-hall |
| `lockers` | lockers, changing-room, locker-room, fire-station |
| `bar` | bar, tavern, pub, inn, hearth |
| `arcade` | arcade, casino, game-room |
| `meeting` | meeting-room, boardroom, conference-room |
| `dining` | dining, dining-room, cafe, restaurant, ballroom, banquet |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway, escalator |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `train` | train, train-carriage, carriage, subway-car, tram |
| `platform` | platform, train-platform, subway, metro, subway-station |
| `karaoke` | karaoke, karaoke-room, nightclub, club, stage, theatre, theater |
| `ramen` | ramen-shop, ramen-bar, noodle-bar, izakaya, food-court |
| `claw-machine` | claw-machine, prize-corner, amusements |
| `capsule-toys` | capsule-toys, toy-shop, toy-room |
| `photo-booth` | photo-booth, photo-studio, studio |
| `piano` | music-room, piano, practice-room |
| `sushi-belt` | sushi-bar, sushi, conveyor-restaurant |
| `sleeping-pods` | capsule-hotel, sleeping-pods, dormitory |
| `ward` | ward, hospital, clinic, healer, sickroom, infirmary |
| `police-cell` | cell, police, prison, jail, dungeon |
| `household-altar` | temple, shrine, altar, church, chapel |
| `workbench` | workshop, garage, smithy, forge, factory, repair-shop |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.
