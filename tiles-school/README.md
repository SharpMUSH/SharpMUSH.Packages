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

## Streets, town walls and buildings

An exit's `ENVIRONMENT` chooses the street it is drawn as on an outdoor map: `alley` for a narrow one, `avenue` for a wide one.

```
&ENVIRONMENT east=avenue
```

Each outdoor set has a town wall with towers and gates in its own style. On a painted map, paint `wall`, in straight or diagonal lines; a road that crosses the wall gets a gate. A river up to three places wide gets a water gate: paint the river after the wall. On a map of rooms, a room with the landmark `gatehouse` puts a wall round the whole town:

```
&MAP`LANDMARK here=gatehouse
```

Rooms with the terrain `inside` that exits join become one building with a roof. The roof opens when the player goes in, and the indoor set of the same theme draws the rooms. A landmark says what each room is:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=library
```

## In 3D

When you turn a map in 3D, buildings and large furniture are solid, with sides and a back. Trees, lamps, other slim things and a few buildings with pointed towers always face you.

## Stairs and floors

A room with an exit to another level gets stairs up or down in the style of the set. On a compass map, an exit named `up` leads to the level above:

```
@dig Attic=Up;u,Down;d
```

The new room also has to be on the map, as any other room does. An upper floor hides only what is under its own rooms. Everywhere else, the map shows the floor below.

## Hills and cliffs

High ground has cliffs in the set's own stone, and a road up to it slopes through a gap in them. On a painted map, the **Land** tab of **Edit map** paints heights. In the game, this sets the height of all places from 13,3 to 18,6:

```
@world/paint/height Westmarch/13,3:18,6=2
```

A river that comes to a cliff falls down it. A road over a valley at least 2 lower than the road runs on a high bridge.

![A hill with a road up to it, drawn with Rose Academy.](shots/hills.webp)

## Make a whole town

On the **Make** tab, **Edit map** can make a whole town of rooms. It starts with the kind of town that suits the tile set, and every outdoor set has a picture for each special building of that kind. These three sets get a modern town, with a town hall, a school, a hospital, a police station, a fire station, a restaurant and a station.

![A town that Edit map made, drawn with Seaside School.](shots/made-town.webp)

## Maps of indoor rooms

An indoor set draws floors, walls and furniture. Beds, tables, shelves, doors and windows look different in each set. On a map of rooms, the type of the room chooses its floor and furniture, an exit becomes a doorway, and the set draws the walls:

```
&ENVIRONMENT here=classroom
```

One map can have outdoor and indoor levels. Name the set for a level on the map, here for level 1:

```
&MAP`TILES Westmarch=tiles-school/rose-academy
&MAP`LEVEL`1`TILES Westmarch=tiles-school/rose-halls
```

On a painted map of indoor rooms, paint `wall` round a room and leave a gap for its doorway, or paint `door` there. For the way in from outside, paint `front-door`.

## Night and effects

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Rose Academy

A boarding school in cream stone with sea-green roofs, among rose beds, a hedge maze and blossom trees. The town beside it has a clock tower, an opera house, a dress shop, a manor and a station.

![Rose Academy by day.](shots/rose-academy.webp)

At night:

![Rose Academy at night, with lit windows.](shots/rose-academy-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Rose Academy.](shots/rose-academy-more.webp)

Palettes: Night, After school, Manga page.

For the effect **In the air**: Petals, Butterflies.

Large on four places: `academy`, `clock-tower`, `theatre`, `manor`.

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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `academy` | school, academy, university, palace, castle, fort, keep |
| `dormitory` | dormitory, dorm, bedroom, quarters, inn, hotel |
| `chapel` | temple, church, shrine, chapel, cathedral |
| `greenhouse` | greenhouse, conservatory, orangery |
| `library` | library, archive, study, museum |
| `music-hall` | music-hall, ballroom, concert |
| `tea-house` | shop, store, market, shops, cafe, tavern, bar, bakery, restaurant, diner, nightclub, club |
| `tea-terrace` | terrace, tea, picnic |
| `gazebo` | gazebo, pavilion, park, bandstand |
| `rose-garden` | rose-garden, roses, orchard, grove |
| `maze` | maze, labyrinth |
| `fountain` | fountain, well, statue |
| `gate` | gate, gates, entrance |
| `stable` | stable, stables, smithy, forge, workshop, garage, factory |
| `rowboat` | boat, boats, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |
| `clock-tower` | tower, clocktower, clock-tower, clock, spire |
| `theatre` | theatre, theater, opera, stage, arena |
| `dress-shop` | dress-shop, boutique, tailor |
| `manor` | manor, mansion, villa, estate |
| `station` | station, train, train-station, railway |
| `town-hall` | town-hall, hall, government, city-hall |
| `hospital` | hospital, clinic, infirmary |
| `police` | police, police-station, prison, jail, barracks |
| `fire-station` | fire-station |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, rampart |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Rose Halls

The rooms of the boarding school: classrooms, a ballroom with a grand piano, a music room, a tea room, a library, an art room, a chapel and bedrooms. It also has a student council room, a dining hall, a stage and a dressing room. No other indoor set here has its fencing foils, gramophone, doll house, portrait, tea trolley or bird cage.

![Rose Halls by day.](shots/rose-halls.webp)

At night:

![Rose Halls at night, with lit windows.](shots/rose-halls-night.webp)

More rooms:

![More rooms drawn with Rose Halls.](shots/rose-halls-more.webp)

Palettes: Evening, Autumn term.

For the effect **In the air**: Rose petals.

Large on four places: `ballroom`, `stairs`, `council`, `stage`, `dining`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer, gallery |
| `oak` | classroom-floor |
| `parquet` | parquet |
| `rose` | carpet |
| `green` | green-carpet |
| `tiles` | tiles |
| `flags` | stone-floor, cave, cavern, underground, ruins |
| `classroom` | classroom, school, academy, lecture, lesson |
| `ballroom` | ballroom, dance, dancing, throne, castle, palace, fort, keep |
| `music` | music, music-room, concert |
| `salon` | lounge, parlour, parlor, tea-room, salon, cafe, common-room, inn, tavern |
| `library` | library, archive, study, records, tower, laboratory |
| `art` | art, art-room, studio, workshop, smithy, forge |
| `chapel` | temple, chapel, church, shrine |
| `bedroom` | bedroom, dormitory, dorm, quarters |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom |
| `infirmary` | infirmary, hospital, clinic |
| `office` | office, headmistress, government, control, command |
| `greenhouse` | greenhouse, conservatory, rose-house |
| `cellar` | cellar, vault, storage, basement |
| `prison` | prison, jail, cell, detention |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `council` | council, student-council, meeting, council-room |
| `dressing` | dressing-room, wardrobe, boutique, dress-shop, shop, store |
| `stage` | stage, theatre, theater, backstage, opera |
| `dining` | dining, dining-room, dining-hall, banquet, canteen |
| `foils` | fencing, fencing-hall, duel, salle, barracks, armoury, armory, training, gym, practice, arena |
| `gramophone` | gramophone, record-room |
| `doll-house` | doll-house, playroom, nursery |
| `portrait` | portrait, portrait-hall, founder |
| `tea-trolley` | tea-trolley, cake-trolley |
| `bird-cage` | bird-cage, birdcage, winter-garden |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Seaside School

A small town on a warm coast. The school has a pool and a sports field, and the beach has huts, parasols and a lighthouse. A shrine, a small railway station, a public bath and a corner shop are in the town.

![Seaside School by day.](shots/seaside-school.webp)

At night:

![Seaside School at night, with lit windows.](shots/seaside-school-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Seaside School.](shots/seaside-school-more.webp)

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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `school` | school, academy, university, castle, fort, palace, keep |
| `gym-hall` | gym, gymnasium, sports-hall, barracks, training |
| `pool` | pool, swimming-pool |
| `lighthouse` | lighthouse, tower, spire, watchtower |
| `beach-huts` | beach-hut, beach-huts, resort |
| `parasols` | parasol, parasols, sunbathing |
| `lifeguard` | lifeguard, lookout |
| `shops` | shop, store, market, shops, bakery, post-office |
| `cafe` | cafe, tavern, inn, bar, restaurant, diner, hotel |
| `kiosk` | kiosk, stall, ice-cream, booth |
| `bus` | bus, car, cars, vehicle |
| `bus-stop` | bus-stop, stop |
| `playground` | playground, park, swings |
| `sports-field` | playing-field, sports-field, arena, stadium, track |
| `clinic` | clinic, hospital, infirmary, surgery |
| `library` | library, museum, archive |
| `chapel` | church, chapel |
| `allotment` | allotment, orchard, greenhouse, vegetable-garden |
| `fountain` | fountain, well, statue, monument |
| `boats` | boat, boats, ship, harbour, harbor, dock |
| `pier` | pier, jetty |
| `lamp` | lamp, lamps |
| `hill-shrine` | shrine, hill-shrine, temple |
| `railway` | station, train, train-station, railway, tram |
| `bathhouse` | bathhouse, public-bath, bath, baths, hot-spring |
| `stalls` | festival, stalls, fair, bazaar |
| `corner-store` | corner-store, convenience-store, corner-shop |
| `town-hall` | town-hall, hall, government, city-hall, theatre, theater, cinema |
| `police` | police, police-station, prison, jail |
| `fire-station` | fire-station |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, rampart |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Seaside Rooms

The rooms of a small-town school, with classrooms, shoe lockers, a gym, a science room, a pool, a student council room and a rooftop. It also draws homes, a corner shop and a public bath. No other indoor set here has its surfboards, electric fan, shaved-ice stall, fish tank, bicycle or broom cupboard.

![Seaside Rooms by day.](shots/seaside-rooms.webp)

At night:

![Seaside Rooms at night, with lit windows.](shots/seaside-rooms-night.webp)

More rooms:

![More rooms drawn with Seaside Rooms.](shots/seaside-rooms-more.webp)

Palettes: Evening, After school.

For the effect **In the air**: Chalk dust.

Large on four places: `pool`, `bathhouse`, `council`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, schoolyard, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm, greenhouse, conservatory |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `class` | classroom-floor |
| `lino` | lino |
| `straw` | tatami |
| `gymfloor` | gym-floor |
| `grey` | stone-floor, cave, cavern, underground, ruins |
| `blue` | pool-tiles |
| `classroom` | classroom, school, academy, lesson |
| `entry` | shoe-lockers, entry, genkan, cloakroom |
| `science` | science, science-room, laboratory, lab, workshop, smithy, forge |
| `gym` | gym, training, practice, barracks, stadium, sports, stage, theatre, theater, arena |
| `club` | club, club-room, office, study, government, art, music |
| `infirmary` | infirmary, hospital, clinic, nurse |
| `canteen` | canteen, cafeteria, dining, dining-room, cafe, restaurant, inn, tavern |
| `living` | lounge, parlour, parlor, living-room, home, house, common-room |
| `bedroom` | bedroom, quarters, dormitory, dorm |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom |
| `shop` | shop, store, market, bakery |
| `library` | library, archive, records |
| `shrine` | temple, shrine, chapel, church |
| `storage` | cellar, vault, storage, warehouse, basement |
| `pool` | pool, swimming, swimming-pool |
| `prison` | prison, jail, cell, detention |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `stones` | bath-tiles |
| `bathhouse` | bathhouse, public-bath, baths, hot-spring |
| `corner-store` | convenience-store, corner-store, corner-shop, supermarket |
| `roof` | roof-floor |
| `rooftop` | rooftop, roof, terrace, balcony |
| `council` | council, student-council, meeting, council-room |
| `surfboards` | surfboards, surf-club, beach-hut |
| `fan` | electric-fan, summer-room |
| `shaved-ice` | shaved-ice, beach-stall, festival-stall |
| `fish-tank` | aquarium, fish-tank |
| `bicycle` | bicycle, bicycle-shed, bike-shed |
| `brooms` | broom-cupboard, cleaning, janitor |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Sports Park

A stadium, pitches, courts, a running track and a pool on striped mown grass. It also has a dojo, a velodrome, a climbing wall, a training inn and a school.

![Sports Park by day.](shots/sports-park.webp)

At night:

![Sports Park at night, with lit windows.](shots/sports-park-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Sports Park.](shots/sports-park-more.webp)

Palettes: Night, Evening match, Winter games.

For the effect **In the air**: Streamers.

Large on four places: `stadium`, `ball-park`, `pitch`, `track`, `pool`, `velodrome`.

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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `stadium` | stadium, arena, coliseum, castle, fort, palace, keep |
| `ball-park` | baseball, ball-park, diamond |
| `pitch` | football, soccer, pitch, playing-field, field-of-play |
| `track` | track, running-track, athletics |
| `courts` | basketball, court, courts |
| `tennis` | tennis, tennis-court |
| `pool` | pool, swimming-pool, bath, baths |
| `ice-rink` | ice-rink, rink, ice, skating |
| `skate-park` | skate-park, playground, ramp |
| `gym` | gym, gymnasium, sports-hall, training |
| `clubhouse` | clubhouse, tavern, bar, nightclub, club |
| `stands` | stands, bleachers, crowd, audience |
| `scoreboard` | scoreboard, sign, board |
| `floodlight` | floodlight, floodlights, tower, spire, watchtower |
| `shops` | shop, store, market, shops, cafe |
| `gates` | gate, gates, entrance, ticket-booth, turnstile |
| `trophy` | trophy, statue, monument |
| `fountain` | fountain, well |
| `clinic` | clinic, hospital, physio, infirmary |
| `chapel` | temple, church, shrine, chapel |
| `parking` | parking, car, cars, garage |
| `rowers` | boat, boats, ship, harbour, harbor, dock, pier, rowing |
| `lamp` | lamp, lamps |
| `dojo` | dojo, martial-arts, barracks |
| `training-inn` | training-inn, training-camp, inn, hotel, dormitory, camp |
| `velodrome` | velodrome, cycling, cycling-track |
| `climbing-wall` | climbing, climbing-wall |
| `school` | school, academy, library, university, museum |
| `town-hall` | town-hall, hall, government, city-hall |
| `police` | police, police-station, prison, jail |
| `fire-station` | fire-station |
| `restaurant` | restaurant, diner |
| `station` | station, train, train-station, railway, tram |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, barrier, fence |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Sports Hall

The rooms of a sports hall: a basketball court, stands, a pool, a weights room, a gymnastics room, a dojo, locker rooms, a trophy room and a snack bar. It also has a boxing ring, table tennis, a tactics room and a press room. No other indoor set here has its podium, archery target, starting blocks, drinks stand, games flame or hurdles.

![Sports Hall by day.](shots/sports-hall.webp)

At night:

![Sports Hall at night, with lit windows.](shots/sports-hall-night.webp)

More rooms:

![More rooms drawn with Sports Hall.](shots/sports-hall-more.webp)

Palettes: Evening, Cup final.

For the effect **In the air**: Streamers.

Large on four places: `basketball`, `pool`, `boxing`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, pitch, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm, greenhouse, conservatory |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `court` | court-floor |
| `blue` | blue-court |
| `rubber` | rubber |
| `tiles` | tiles |
| `tatami` | mat |
| `carpet` | carpet |
| `grey` | stone-floor, cave, cavern, underground, ruins |
| `basketball` | gym, basketball, court, hall-of-sport, stadium, arena, coliseum, theatre |
| `volleyball` | volleyball, badminton, tennis |
| `weights` | weights, weight-room, training, practice, fitness, barracks |
| `pool` | pool, swimming, swimming-pool |
| `dojo` | dojo, judo, martial-arts, temple, shrine, chapel, church, meditation |
| `gymnastics` | gymnastics, dance, dancing, cheer, stage |
| `lockers` | locker-room, lockers, changing-room, dressing-room, wardrobe |
| `showers` | bath, bathroom, washroom, showers |
| `physio` | infirmary, hospital, clinic, physio, first-aid |
| `stands` | audience, crowd, seats, stands, spectators |
| `trophies` | trophy-room, trophies, museum, hall-of-fame |
| `office` | office, coach, study, government, library, archive |
| `canteen` | canteen, cafe, snack-bar, restaurant, dining, inn, tavern, shop, store, market, lounge |
| `kitchen` | kitchen, scullery, pantry |
| `bedroom` | bedroom, quarters, dormitory, dorm |
| `storage` | cellar, vault, storage, equipment, warehouse, smithy, workshop |
| `prison` | prison, jail, cell |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `boxing` | boxing, boxing-ring, ring, duel |
| `table-tennis` | table-tennis, games-room, ping-pong |
| `tactics` | tactics, tactics-room, meeting, meeting-room, briefing |
| `press` | press, press-room, interview, broadcast |
| `classroom` | classroom, school, academy, lecture |
| `podium` | podium, medals, prize-giving |
| `archery` | archery, archery-range, target |
| `starting-blocks` | starting-blocks, running-track, sprint |
| `drinks` | drinks, drinks-stand, water-station |
| `games-flame` | games-flame, torch, opening-ceremony |
| `hurdles` | hurdles, athletics |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).
