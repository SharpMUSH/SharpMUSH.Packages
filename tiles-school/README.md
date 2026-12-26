![School Life Tiles logo](logo.webp)

# School Life Tiles

Six pixel tile sets for World maps of school life: three for outdoors and three for indoor rooms. Each goes with one of the portal's themes, and any of them can be used with any theme.

| Set | Draws | Goes with the theme |
|---|---|---|
| [Rose Academy](#rose-academy) | outdoors | Shojo |
| [Rose Halls](#rose-halls) | indoor rooms | Shojo |
| [Seaside School](#seaside-school) | outdoors | Slice of Life |
| [Seaside Rooms](#seaside-rooms) | indoor rooms | Slice of Life |
| [Sports Park](#sports-park) | outdoors | Sports |
| [Sports Hall](#sports-hall) | indoor rooms | Sports |

To use a set, open a map on the World map page, choose **Edit map**, open **Tile set and colours** on the **Map** tab, pick the set, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-school/rose-academy
```

The outdoor sets draw the standard types, such as `field`, `beach`, `city` and `tower`. For a standard type that a set lacks, it draws the nearest one it has. A type that only one set knows, such as `lifeguard`, stays an empty place in every other set.

Some buildings and some furniture are large. Paint the same type on four places that form a square, and the set draws one large picture there. On a single place it draws a small one.

Paint `road` over water on an outdoor map, and it becomes a bridge there. To choose where a bridge stands, paint `bridge`.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=school
```

## Maps of indoor rooms

An indoor set draws floors, walls and furniture. On a map of rooms, the type of the room chooses its floor and furniture, an exit becomes a doorway, and the set draws the walls:

```
&ENVIRONMENT here=classroom
```

One map can have outdoor and indoor levels. Name the set for a level on the map, here for level 1:

```
&MAP`TILES Westmarch=tiles-school/rose-academy
&MAP`LEVEL`1`TILES Westmarch=tiles-school/rose-halls
```

On a painted map, paint `wall` round a room and leave a gap for its doorway.

## Night and effects

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Rose Academy

A boarding school in cream stone with sea-green roofs, among rose beds, a hedge maze and blossom trees.

![Rose Academy by day.](shots/rose-academy.webp)

At night:

![Rose Academy at night, with lit windows.](shots/rose-academy-night.webp)

Palettes: Night, After school, Manga page.

For the effect **In the air**: Petals, Butterflies.

Large on four places: `academy`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `academy` | school, academy, university, hall, palace, manor, government, castle, fort, keep |
| `dormitory` | dormitory, dorm, bedroom, quarters, inn, hotel |
| `chapel` | temple, church, shrine, chapel, cathedral |
| `greenhouse` | greenhouse, conservatory, orangery |
| `library` | library, archive, study, museum |
| `music-hall` | theatre, theater, music-hall, ballroom, concert, opera |
| `tea-house` | shop, store, market, shops, cafe, tavern, bar, bakery |
| `tea-terrace` | terrace, tea, picnic |
| `gazebo` | gazebo, pavilion, park, bandstand |
| `rose-garden` | rose-garden, roses, orchard, grove |
| `maze` | maze, labyrinth |
| `fountain` | fountain, well, statue |
| `gate` | gate, gates, entrance |
| `stable` | stable, stables |
| `rowboat` | boat, boats, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Rose Halls

The rooms of the boarding school: classrooms, a ballroom with a grand piano, a music room, a tea room, a library, an art room, a chapel and bedrooms.

![Rose Halls by day.](shots/rose-halls.webp)

At night:

![Rose Halls at night, with lit windows.](shots/rose-halls-night.webp)

Palettes: Evening, Autumn term.

For the effect **In the air**: Rose petals.

Large on four places: `ballroom`, `stairs`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer, gallery |
| `oak` | classroom-floor |
| `parquet` | parquet |
| `rose` | carpet |
| `green` | green-carpet |
| `tiles` | tiles |
| `flags` | stone-floor |
| `classroom` | classroom, school, academy, lecture, lesson |
| `ballroom` | ballroom, dance, dancing, stage, throne, castle, palace, fort, keep |
| `music` | music, music-room, concert, theatre, theater |
| `salon` | lounge, parlour, parlor, tea-room, salon, cafe, common-room, dining, dining-room, inn, tavern |
| `library` | library, archive, study, records |
| `art` | art, art-room, studio, workshop, smithy, forge |
| `chapel` | temple, chapel, church, shrine |
| `bedroom` | bedroom, dormitory, dorm, quarters |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom |
| `infirmary` | infirmary, hospital, clinic |
| `office` | office, headmistress, government, council |
| `greenhouse` | greenhouse, conservatory, rose-house |
| `cellar` | cellar, vault, storage, basement |
| `prison` | prison, jail, cell, detention |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Seaside School

A small town on a warm coast. The school has a pool and a sports field, and the beach has huts, parasols and a lighthouse.

![Seaside School by day.](shots/seaside-school.webp)

At night:

![Seaside School at night, with lit windows.](shots/seaside-school-night.webp)

Palettes: Night, Summer evening, Rainy day.

For the effect **In the air**: Gulls.

Large on four places: `school`, `pool`, `sports-field`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `school` | school, academy, university, government, castle, fort, palace, keep |
| `gym-hall` | gym, gymnasium, sports-hall, barracks, training, hall |
| `pool` | pool, swimming-pool, bath, baths |
| `lighthouse` | lighthouse, tower, spire, watchtower |
| `beach-huts` | beach-hut, beach-huts, resort |
| `parasols` | parasol, parasols, sunbathing |
| `lifeguard` | lifeguard, lookout |
| `shops` | shop, store, market, shops, bakery, post-office |
| `cafe` | cafe, tavern, inn, bar, restaurant, diner, hotel |
| `kiosk` | kiosk, stall, ice-cream, booth |
| `bus` | bus, car, cars, vehicle |
| `bus-stop` | bus-stop, station, stop |
| `playground` | playground, park, swings |
| `sports-field` | playing-field, sports-field, arena, stadium, track |
| `clinic` | clinic, hospital, infirmary, surgery |
| `library` | library, museum, archive, theatre, prison |
| `chapel` | temple, church, shrine, chapel |
| `allotment` | allotment, orchard, greenhouse, vegetable-garden |
| `fountain` | fountain, well, statue, monument |
| `boats` | boat, boats, ship, harbour, harbor, dock |
| `pier` | pier, jetty |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Seaside Rooms

The rooms of a small-town school, with classrooms, shoe lockers, a gym, a science room and a pool, and those of the homes and the corner shop near it.

![Seaside Rooms by day.](shots/seaside-rooms.webp)

At night:

![Seaside Rooms at night, with lit windows.](shots/seaside-rooms-night.webp)

Palettes: Evening, After school.

For the effect **In the air**: Chalk dust.

Large on four places: `pool`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, schoolyard |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `class` | classroom-floor |
| `lino` | lino |
| `straw` | tatami |
| `gymfloor` | gym-floor |
| `grey` | stone-floor |
| `blue` | pool-tiles |
| `classroom` | classroom, school, academy, lesson |
| `entry` | shoe-lockers, entry, genkan, cloakroom |
| `science` | science, science-room, laboratory, lab, workshop, smithy, forge |
| `gym` | gym, training, practice, barracks, stadium, sports |
| `club` | club, club-room, council, office, study, government, art, music |
| `infirmary` | infirmary, hospital, clinic, nurse |
| `canteen` | canteen, cafeteria, dining, dining-room, cafe, restaurant, inn, tavern |
| `living` | lounge, parlour, parlor, living-room, home, house, common-room |
| `bedroom` | bedroom, quarters, dormitory, dorm |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom |
| `shop` | shop, store, market, corner-shop, bakery |
| `library` | library, archive, records |
| `shrine` | temple, shrine, chapel, church |
| `storage` | cellar, vault, storage, warehouse, basement |
| `pool` | pool, swimming, swimming-pool |
| `prison` | prison, jail, cell, detention |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Sports Park

A stadium, pitches, courts, a running track and a pool on striped mown grass.

![Sports Park by day.](shots/sports-park.webp)

At night:

![Sports Park at night, with lit windows.](shots/sports-park-night.webp)

Palettes: Night, Evening match, Winter games.

For the effect **In the air**: Streamers.

Large on four places: `stadium`, `ball-park`, `pitch`, `track`, `pool`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `stadium` | stadium, arena, coliseum, castle, fort, palace, keep |
| `ball-park` | baseball, ball-park, diamond |
| `pitch` | football, soccer, pitch, playing-field, field-of-play |
| `track` | track, running-track, athletics |
| `courts` | basketball, court, courts |
| `tennis` | tennis, tennis-court |
| `pool` | pool, swimming-pool, bath, baths |
| `ice-rink` | ice-rink, rink, ice, skating |
| `skate-park` | skate-park, playground, ramp |
| `gym` | gym, gymnasium, sports-hall, training, dojo, barracks, hall |
| `clubhouse` | clubhouse, tavern, inn, bar, hotel, library, school, academy |
| `stands` | stands, bleachers, crowd, audience |
| `scoreboard` | scoreboard, sign, board |
| `floodlight` | floodlight, floodlights, tower, spire, watchtower |
| `shops` | shop, store, market, shops, cafe, diner |
| `gates` | gate, gates, entrance, ticket-booth, turnstile |
| `trophy` | trophy, statue, monument, museum |
| `fountain` | fountain, well |
| `clinic` | clinic, hospital, physio, infirmary |
| `chapel` | temple, church, shrine, chapel |
| `parking` | parking, car, cars, garage |
| `rowers` | boat, boats, ship, harbour, harbor, dock, pier, rowing |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Sports Hall

The rooms of a sports hall: a basketball court, stands, a pool, a weights room, a gymnastics room, a dojo, locker rooms, a trophy room and a snack bar.

![Sports Hall by day.](shots/sports-hall.webp)

At night:

![Sports Hall at night, with lit windows.](shots/sports-hall-night.webp)

Palettes: Evening, Cup final.

For the effect **In the air**: Streamers.

Large on four places: `basketball`, `pool`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, pitch |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `court` | court-floor |
| `blue` | blue-court |
| `rubber` | rubber |
| `tiles` | tiles |
| `tatami` | mat |
| `carpet` | carpet |
| `grey` | stone-floor |
| `basketball` | gym, basketball, court, hall-of-sport, stadium, arena, coliseum |
| `volleyball` | volleyball, badminton, tennis, table-tennis, games-room |
| `weights` | weights, weight-room, training, practice, fitness, barracks |
| `pool` | pool, swimming, swimming-pool |
| `dojo` | dojo, judo, martial-arts, boxing, duel |
| `gymnastics` | gymnastics, dance, dancing, cheer, stage |
| `lockers` | locker-room, lockers, changing-room, dressing-room, wardrobe |
| `showers` | bath, bathroom, washroom, showers |
| `physio` | infirmary, hospital, clinic, physio, first-aid |
| `stands` | audience, crowd, seats, stands, spectators |
| `trophies` | trophy-room, trophies, museum, hall-of-fame, temple, shrine, chapel, church |
| `office` | office, coach, study, meeting, government, school, classroom, academy, library, archive |
| `canteen` | canteen, cafe, snack-bar, restaurant, dining, inn, tavern, shop, store, market, lounge |
| `kitchen` | kitchen, scullery, pantry |
| `bedroom` | bedroom, quarters, dormitory, dorm |
| `storage` | cellar, vault, storage, equipment, warehouse, smithy, workshop |
| `prison` | prison, jail, cell |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).
