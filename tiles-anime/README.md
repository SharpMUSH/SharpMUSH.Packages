![Anime Tiles logo](logo.webp)

# Anime Tiles

Ten pixel tile sets for World maps in anime settings: five for outdoors and five for indoor rooms. Each goes with one of the portal's themes, and any of them can be used with any theme.

| Set | Draws | Goes with the theme |
|---|---|---|
| [Ribbon City](#ribbon-city) | outdoors | Magical Girl |
| [Moonlight Palace](#moonlight-palace) | indoor rooms | Magical Girl |
| [Encore Hall](#encore-hall) | indoor rooms | Idol |
| [Encore District](#encore-district) | outdoors | Idol |
| [Tournament Lands](#tournament-lands) | outdoors | Shonen |
| [Fighters' Hall](#fighters-hall) | indoor rooms | Shonen |
| [Ranger Country](#ranger-country) | outdoors | Wild Tamer |
| [Ranger Lodge](#ranger-lodge) | indoor rooms | Wild Tamer |
| [Data Land](#data-land) | outdoors | Data Partner |
| [Server Halls](#server-halls) | indoor rooms | Data Partner |

To use a set, open a map on the World map page, choose **Edit map**, open **Tile set and colours** on the **Map** tab, pick the set, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-anime/ribbon-city
```

The outdoor sets draw the standard types, such as `field`, `beach`, `city` and `tower`. For a standard type that a set lacks, it draws the nearest one it has. A type that only one set knows, such as `paddock`, stays an empty place in every other set.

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

## Make a whole town

On the **Make** tab, **Edit map** can make a whole town of rooms. It starts with the kind of town that suits the tile set, and every outdoor set has a picture for each special building of that kind. Ribbon City and Encore District get a modern town, Data Land a neon district, and the other two a market town.

![A town that Edit map made, drawn with Encore District.](shots/made-town.webp)

## Maps of indoor rooms

An indoor set draws floors, walls and furniture. Beds, tables, shelves, doors and windows look different in each set. On a map of rooms, the type of the room chooses its floor and furniture, an exit becomes a doorway, and the set draws the walls:

```
&ENVIRONMENT here=dressing-room
```

One map can have outdoor and indoor levels. Name the set for a level on the map, here for level 1:

```
&MAP`TILES Westmarch=tiles-anime/ribbon-city
&MAP`LEVEL`1`TILES Westmarch=tiles-anime/moonlight-palace
```

On a painted map of indoor rooms, paint `wall` round a room and leave a gap for its doorway, or paint `door` there. For the way in from outside, paint `front-door`.

## Night and effects

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Ribbon City

A pastel town by a lilac sea, with a moon clock, a palace, a Ferris wheel, shops shaped like cakes, a broadcast tower and the dark castle of the villains.

![Ribbon City by day.](shots/ribbon-city.webp)

At night:

![Ribbon City at night, with lit windows.](shots/ribbon-city-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Ribbon City.](shots/ribbon-city-more.webp)

Palettes: Night, Sunset.

For the effect **In the air**: Hearts and petals, Falling stars.

Large on four places: `moon-clock`, `palace`, `wheel`, `school`, `dark-castle`.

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
| `moon-clock` | clock, clocktower, tower, spire, monument |
| `palace` | castle, palace, fort, keep, manor |
| `wheel` | fairground, funfair, amusement, carnival, wheel, theatre, theater, cinema, arena, stadium |
| `shops` | shop, store, market, shops, bakery |
| `carousel` | carousel, park, playground |
| `fountain` | fountain, well, wishing-well, statue |
| `school` | school, academy, library, archive, university, museum |
| `observatory` | observatory, planetarium, laboratory |
| `moon-gate` | gate, portal, church, chapel |
| `crystals` | crystal, crystals |
| `swan` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |
| `balloons` | balloon, balloons, sky, air |
| `broadcast-tower` | broadcast-tower, antenna, radio, television |
| `dark-castle` | lair, dark-castle, nightmare, fortress, stronghold, prison, jail, dungeon |
| `cafe` | cafe, patisserie, restaurant, tea-room, diner, nightclub, club |
| `shrine` | shrine, temple |
| `inn` | inn, tavern, bar, pub, hotel |
| `town-hall` | town-hall, hall, government, city-hall |
| `hospital` | hospital, clinic, infirmary |
| `police` | police, police-station, barracks |
| `fire-station` | fire-station |
| `station` | station, train, train-station, railway, tram |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, rampart |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Moonlight Palace

The rooms of a palace: a throne room, a ballroom, a hall of mirrors, a sweet shop and the secret base below. It also has classrooms, a stage, a rooftop and the villains' throne room. No other indoor set here has its music box, wishing well, wand rack, moon swing, star tree or ribbon loom.

![Moonlight Palace by day.](shots/moonlight-palace.webp)

At night:

![Moonlight Palace at night, with lit windows.](shots/moonlight-palace-night.webp)

More rooms:

![More rooms drawn with Moonlight Palace.](shots/moonlight-palace-more.webp)

Palettes: Evening, Eclipse.

For the effect **In the air**: Stars and hearts.

Large on four places: `throne`, `stairs`, `lair`, `stage`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm, greenhouse, conservatory |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `rose` | carpet |
| `lilac` | plush |
| `candy` | tiles |
| `mint` | mint-tiles |
| `night` | starlight |
| `parquet` | parquet |
| `stone` | flags, cave, cavern, underground, ruins |
| `throne` | throne, throne-room, castle, palace, keep, fort, council, meeting, government |
| `ballroom` | ballroom, dance, dancing |
| `parlour` | parlour, parlor, lounge, sitting-room, drawing-room, tea-room, dining, canteen, restaurant |
| `mirror` | mirror, transformation, portal, dressing-room, wardrobe |
| `base` | control, command, observatory, laboratory, lab, base, workshop, smithy, forge, tower |
| `altar` | temple, shrine, chapel, church, altar, crystal |
| `sweets` | shop, store, market, cafe, bakery, inn, tavern, sweets |
| `kitchen` | kitchen, scullery, pantry |
| `bedroom` | bedroom, quarters, dormitory, dorm, nursery, infirmary, hospital, clinic |
| `bath` | bath, bathroom, washroom |
| `library` | library, archive, study, office |
| `treasury` | cellar, vault, treasury, storage |
| `prison` | prison, jail, cell |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `classroom` | classroom, school, academy, lecture |
| `shadow` | shadow-floor |
| `lair` | lair, dark-throne, nightmare, fortress, dungeon |
| `stage` | stage, concert, theatre, show |
| `terrace` | terrace |
| `rooftop` | rooftop, roof, balcony |
| `music-box` | music-box, jewel-box |
| `star-well` | wishing-well, star-well |
| `wand-rack` | wand-room, wand-rack, armoury, armory |
| `moon-swing` | moon-swing, swing |
| `star-tree` | star-tree, wish-tree |
| `ribbon-loom` | ribbon-loom, weaving, sewing-room |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Encore Hall

The inside of a concert arena: the stage, the audience, practice rooms with mirrors, dressing rooms, a recording studio, offices and the flat where the group lives. It also has a theatre, a fan meeting, karaoke rooms and a press room. No other indoor set here has its claw machine, dance machine, confetti cannon, light sticks, stage lift or photo booth.

![Encore Hall by day.](shots/encore-hall.webp)

At night:

![Encore Hall at night, with lit windows.](shots/encore-hall-night.webp)

More rooms:

![More rooms drawn with Encore Hall.](shots/encore-hall-more.webp)

Palettes: Show time, Lights down.

For the effect **In the air**: Confetti.

Large on four places: `stage`, `meeting`, `theatre`.

| Drawn as | Terrain types |
|---|---|
| `plaza` | plaza, outside, city, town, garden, park, grass, beach, sand, desert, wasteland |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer, backstage |
| `lino` | gallery |
| `maple` | studio-floor |
| `dark` | arena-floor |
| `soft` | carpet |
| `straw` | tatami |
| `grey` | concrete, cave, cavern, underground, ruins |
| `audience` | audience, crowd, seats, stands, fans |
| `stage` | stage, concert, show, arena, stadium |
| `control` | control, control-room, sound-booth, lighting |
| `practice` | practice, practice-room, rehearsal, dance, dance-studio, training, gym |
| `dressing` | dressing-room, dressing, makeup, wardrobe, costume |
| `studio` | studio, recording, recording-studio, music-room, booth |
| `broadcast` | broadcast, television, tv-studio |
| `office` | office, agency, study, work, government, reception |
| `meeting` | meeting, meeting-room, conference |
| `lounge` | lounge, green-room, break-room, common-room, canteen, cafe, waiting-room, dining, restaurant, inn, tavern, bar, pub |
| `goods` | shop, store, market, goods, merchandise, souvenir |
| `tickets` | tickets, ticket-office, ticket-gate, box-office |
| `bedroom` | bedroom, dormitory, dorm, quarters |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom, showers |
| `storage` | cellar, vault, storage, basement, warehouse, workshop, smithy, forge, factory, garage |
| `archive` | library, archive, records |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs, lift, elevator |
| `steps-down` | stairs-down, downstairs |
| `fans` | fan-meeting, handshake, autograph, signing |
| `karaoke` | karaoke, arcade, party, nightclub, club |
| `classroom` | classroom, school, academy, lecture |
| `theatre` | theatre, theater, opera |
| `press` | press, press-room, interview, conference-room |
| `claw-machine` | claw-machine, prize-machine, game-corner |
| `dance-machine` | dance-machine, dance-game |
| `confetti-cannon` | confetti, confetti-cannon, stage-effects |
| `light-sticks` | light-sticks, light-stick-stand |
| `stage-lift` | stage-lift, under-stage |
| `photo-booth` | photo-booth, photo-corner |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Encore District

The modern Japanese city round the arena, with blocks of flats, a raised railway station, a dance school, small shops, a shrine and bright screens. The group's agency, a television station, a karaoke house and a big street crossing are there too.

![Encore District by day.](shots/encore-district.webp)

At night:

![Encore District at night, with lit windows.](shots/encore-district-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Encore District.](shots/encore-district-more.webp)

Palettes: Night, Evening before the show, Last song.

For the effect **In the air**: Confetti.

Large on four places: `station`, `dome`, `open-stage`.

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
| `houses` | town, village, settlement, home, house, houses, cottage, residential |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `flats` | apartments, flats, dormitory, city-block |
| `shrine` | shrine, temple |
| `station` | station, train, train-station, subway, tram, railway |
| `practice` | dance, practice, practice-room, gym, dojo, training, barracks |
| `dome` | arena, dome, stadium, castle, fort, palace, keep |
| `open-stage` | stage, concert, open-air, festival, bandstand |
| `hotel` | hotel, inn, tower |
| `live-house` | club, tavern, bar, pub, nightclub, live-house |
| `shops` | shop, store, market, shops, cafe |
| `studio` | studio, recording, laboratory |
| `theatre` | theatre, theater, cinema, library, museum, opera |
| `ticket-booth` | ticket-booth, booth, kiosk, stall, gate |
| `stalls` | stalls, fair, bazaar |
| `screen` | screen, billboard, sign, statue, monument |
| `fountain` | fountain, well, park |
| `crowd` | crowd, audience, fans |
| `wedding-hall` | church, chapel, wedding, wedding-hall |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps, banner, banners |
| `vending` | vending, vending-machine |
| `broadcaster` | broadcast, broadcast-tower, antenna, television, radio |
| `agency` | agency, office, skyscraper |
| `corner-store` | corner-store, convenience-store, corner-shop |
| `karaoke` | karaoke, arcade, games |
| `crossing` | crossing, crosswalk, zebra-crossing |
| `town-hall` | town-hall, hall, government, city-hall |
| `school` | school, academy, university, college |
| `hospital` | hospital, clinic, infirmary |
| `police` | police, police-station, prison, jail |
| `fire-station` | fire-station |
| `restaurant` | restaurant, diner |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, barrier, fence |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Tournament Lands

Bright adventure country. It has a coliseum, a ring, a dojo, a guild, a village leader's round tower, a floating island, a sailing ship, orange cliffs and a dark fortress. It also has a hot-spring bathhouse, a noodle stand, a dungeon gate and a giant tree.

![Tournament Lands by day.](shots/tournament-lands.webp)

At night:

![Tournament Lands at night, with lit windows.](shots/tournament-lands-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Tournament Lands.](shots/tournament-lands-more.webp)

Palettes: Night, Showdown at sunset, Final round.

For the effect **In the air**: Leaves, Sparks of energy.

Large on four places: `arena-ring`, `coliseum`, `fortress`, `ship`, `round-tower`, `great-tree`.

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
| `arena-ring` | arena, ring, battle, battlefield, duel |
| `coliseum` | coliseum, stadium, castle, fort, keep |
| `dojo` | dojo, school, academy, training, barracks, gym |
| `tower` | tower, spire, watchtower, trial |
| `waterfall` | waterfall, falls |
| `training-posts` | training-ground, drill, practice |
| `pillars` | canyon, mesa, pillars, badlands, wasteland |
| `crater` | crater, ruins, ruin |
| `split-rock` | boulder, split-rock, landmark, statue, monument |
| `gate` | gate, entrance, portal |
| `shops` | shop, store, market, shops, cafe |
| `medic` | clinic, hospital, infirmary, camp, tent |
| `temple` | temple, shrine, church, library |
| `fortress` | fortress, lair, hideout, prison, stronghold |
| `scoreboard` | scoreboard, sign, board |
| `ship` | boat, boats, ship, harbour, harbor, dock, pier |
| `round-tower` | council, government, hall, office, town-hall, palace |
| `guild` | guild, tavern, inn, club |
| `floating-isle` | floating-island, sky-island, hermitage, summit |
| `crystal` | crystal, power, energy, magic, fountain, well |
| `banner` | banner, banners, lamp, lamps |
| `noodle-stand` | noodle-stand, restaurant, diner, pub, stall |
| `bathhouse` | bathhouse, hot-spring, bath, baths |
| `dungeon-gate` | dungeon, cave, cavern, mine, underground |
| `great-tree` | great-tree, giant-tree, ancient-tree, sacred-tree |
| `smithy` | smithy, forge, blacksmith, workshop |
| `stable` | stable, stables |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, palisade, stockade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Fighters' Hall

The rooms of a fighting school and its arena: a dojo, a ring with stands, a guild room, a noodle kitchen, a scroll library, an infirmary and a throne room. It also has a council room, a treasure room and a ship's cabin. No other indoor set here has its gong, split boulder, strength tower, tournament board, giant gourd or aura ring.

![Fighters' Hall by day.](shots/fighters-hall.webp)

At night:

![Fighters' Hall at night, with lit windows.](shots/fighters-hall-night.webp)

More rooms:

![More rooms drawn with Fighters' Hall.](shots/fighters-hall-more.webp)

Palettes: Evening, Final battle.

For the effect **In the air**: Sparks.

Large on four places: `arena`, `throne`, `stairs`, `council`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm, greenhouse, conservatory |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `mat` | mat |
| `red` | carpet |
| `slabs` | arena-floor |
| `dark` | dungeon, cave, cavern, underground, ruins |
| `clean` | sickroom |
| `kitchen-tiles` | tiles |
| `dojo` | dojo, training, gym, practice, barracks, guard, garrison |
| `arena` | arena, ring, tournament, duel, battle, stadium, stage, theatre |
| `stands` | audience, crowd, stands, seats, spectators |
| `guild` | guild, guildhall, tavern, inn, bar, pub, dining, restaurant, canteen, lounge, parlour, parlor, common-room, sitting-room |
| `kitchen` | kitchen, scullery, noodle-shop, cafe, pantry |
| `school` | classroom, school, academy, lecture |
| `library` | library, archive, study, records |
| `shrine` | temple, shrine, chapel, church, meditation |
| `bedroom` | bedroom, quarters, dormitory, dorm |
| `infirmary` | infirmary, hospital, clinic, healing |
| `bath` | bath, bathroom, washroom, hot-spring |
| `store` | cellar, storage, armoury, armory, basement |
| `shop` | shop, store, market, smithy, forge, workshop |
| `throne` | throne, throne-room, castle, fort, fortress, keep, stronghold, lair, palace |
| `prison` | prison, jail, cell, brig, dungeon-cell |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `deck` | deck |
| `cabin` | cabin, ship, ship-cabin, below-deck |
| `council` | council, council-chamber, war-room, meeting, government, office |
| `treasure` | vault, treasury, treasure, treasure-room |
| `gong` | gong, gong-hall, challenge |
| `trial-boulder` | trial-boulder, trial, boulder |
| `strength-tower` | strength-test, strength-tower |
| `bracket` | bracket, fight-card, sign-up |
| `giant-gourd` | giant-gourd, master, hermit |
| `aura-ring` | aura-ring, aura-chamber, power-chamber |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Ranger Country

Sunny country with tall grass, nests and paddocks, and the lodge, lookout and hatchery of the rangers who work there. Its towns have a match hall, a fossil museum, wind turbines and a ferry.

![Ranger Country by day.](shots/ranger-country.webp)

At night:

![Ranger Country at night, with lit windows.](shots/ranger-country-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Ranger Country.](shots/ranger-country-more.webp)

Palettes: Night, Late sun, Morning mist.

For the effect **In the air**: Floating seeds, Dragonflies.

Large on four places: `lodge`, `paddock`, `match-hall`.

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
| `lodge` | lodge, castle, hall, government, fort, palace, keep, town-hall |
| `lookout` | lookout, tower, spire, watchtower, lighthouse |
| `paddock` | paddock, pen, corral, ranch |
| `hatchery` | hatchery, nursery |
| `nests` | nest, nests, eggs |
| `burrows` | burrow, burrows, den, warren |
| `berries` | berries, orchard, berry-orchard, grove |
| `tents` | camp, tent, tents, campsite |
| `supply` | shop, store, market, shops, supply |
| `animal-doctor` | clinic, hospital, infirmary, animal-doctor |
| `field-station` | laboratory, library, school, academy, field-station, observatory |
| `stable` | stable, stables, barn |
| `training-ring` | training, training-ground, barracks, ring, practice |
| `hot-spring` | hot-spring, spring, bath, baths, fountain, well |
| `cave` | cave, cavern, grotto, mine, dungeon, prison |
| `old-stones` | ruins, ruin, monument, statue, standing-stones |
| `gate` | gate, gates, entrance |
| `signpost` | signpost, sign, notice-board |
| `tall-grass` | tall-grass, long-grass, reeds, savanna |
| `boat` | boat, boats, ship |
| `lamp` | lamp, lamps, lantern |
| `match-hall` | arena, match-hall, stadium, coliseum, tournament |
| `ferry` | ferry, harbour, harbor, dock, pier |
| `museum` | museum, fossils |
| `wind-power` | power-station, wind-power, windmill, mill, factory, energy |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | smithy, forge, blacksmith, workshop |
| `temple` | temple, church, chapel, shrine |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, palisade, stockade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Ranger Lodge

The rooms of the rangers' lodge: a fireside, a hatchery with incubators, pens, a clinic, a map room, a supply shop and a greenhouse. It also has a match court, a laboratory, a fossil hall and classrooms. No other indoor set here has its canoes, fishing rods, weather station, climbing wall, cooking pot or track casts.

![Ranger Lodge by day.](shots/ranger-lodge.webp)

At night:

![Ranger Lodge at night, with lit windows.](shots/ranger-lodge-night.webp)

More rooms:

![More rooms drawn with Ranger Lodge.](shots/ranger-lodge-more.webp)

Palettes: Evening, Sunset.

For the effect **In the air**: Dust and seeds.

Large on four places: `court`, `museum`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow, beach, sand, desert, wasteland |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `rug` | rug |
| `straw` | straw |
| `clean` | clinic-floor |
| `flags` | stone-floor, cave, cavern, underground, ruins |
| `earth` | planting |
| `hearth` | hearth, fireplace, inn, tavern, cafe, restaurant, bar, pub |
| `lounge` | lounge, common-room, parlour, parlor, sitting-room, lodge, manor, government, castle |
| `hatchery` | hatchery, nursery, nest, incubator |
| `pens` | stable, stables, pens, kennel, paddock, barn |
| `clinic` | clinic, infirmary, hospital, healing |
| `station` | control, command, map-room, study, office, library, archive |
| `supplies` | shop, store, market, gear, supplies, smithy, workshop, forge |
| `storage` | cellar, vault, storage, basement, warehouse |
| `greenhouse` | greenhouse, conservatory, berry-garden, planters |
| `kitchen` | kitchen, scullery, pantry, dining, canteen, mess |
| `bedroom` | bedroom, quarters, dormitory, dorm, bunkhouse, barracks |
| `bath` | bath, bathroom, washroom |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `cage` | prison, jail, cell, cage |
| `turf` | turf |
| `court` | arena, court, match-court, training, duel, stadium |
| `laboratory` | laboratory, lab, science |
| `museum` | museum, fossils, exhibition, gallery-hall |
| `classroom` | classroom, school, academy, lecture |
| `canoes` | canoes, boat-room, boathouse |
| `rods` | fishing-rods, tackle-room, fishing |
| `weather` | weather-station, weather |
| `climbing` | climbing-wall, climbing |
| `cauldron` | campfire, camp-kitchen, stew |
| `track-casts` | tracks, track-room, field-study |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Data Land

A country made of data. The ground is made of small blocks, the trees are cubes, and code runs down the rivers. It has a works, an archive, a train station and a dark server where a virus lives.

![Data Land by day.](shots/data-land.webp)

At night:

![Data Land at night, with lit windows.](shots/data-land-night.webp)

A walled town made of rooms and exits:

![A walled town drawn with Data Land.](shots/data-land-more.webp)

Palettes: Night, Amber screen, System error.

For the effect **In the air**: Loose bits.

Large on four places: `data-core`, `dark-server`.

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
| `data-core` | castle, palace, fort, keep, government, core, data-core, hall |
| `server-towers` | server, tower, spire, skyscraper, watchtower, lighthouse, bunker |
| `portal` | portal, gate, gates, temple, church, shrine, chapel |
| `antenna` | antenna, laboratory, school, academy, relay, observatory |
| `shops` | shop, store, market, shops, tavern, inn, bar |
| `repair` | clinic, hospital, infirmary, repair |
| `quarantine` | prison, quarantine, jail, dungeon |
| `arena` | arena, ring, training, stadium, dojo, theatre |
| `glitch` | glitch, ruins, ruin, wasteland, badlands, corrupted, swamp |
| `cubes` | cube, cubes, crystal, crystals, statue, monument |
| `fountain` | fountain, well, park |
| `data-farm` | data-farm, orchard, greenhouse |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |
| `works` | factory, works, workshop, smithy, forge, foundry |
| `archive` | archive, library, museum, memory |
| `dark-server` | lair, dark-server, fortress, stronghold |
| `data-train` | station, train, train-station, railway, tram |
| `office` | office, offices, bank |
| `nightclub` | nightclub, club, casino |
| `restaurant` | restaurant, diner, cafe |
| `garage` | garage |
| `police` | police, police-station, barracks, fire-station |
| `graveyard` | graveyard, cemetery, graves |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `town-wall` | wall, town-wall, firewall, barrier |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Server Halls

The rooms inside a computer: rows of servers, a core, terminals, an archive, a gateway, a quarantine room and a repair shop. It also has a home, a duelling floor, classrooms and the virus's throne room. No other indoor set here has its loading ring, giant pointer, tape reels, data fall, giant keys or shield.

![Server Halls by day.](shots/server-halls.webp)

At night:

![Server Halls at night, with lit windows.](shots/server-halls-night.webp)

More rooms:

![More rooms drawn with Server Halls.](shots/server-halls-more.webp)

Palettes: Low power, Virus alert.

For the effect **In the air**: Loose data.

Large on four places: `core`, `pit`, `lair`.

| Drawn as | Terrain types |
|---|---|
| `grid` | grid, garden, grass, field, park, outside, air, space, void, beach, sand, desert, wasteland, water, pond, river, lake, sea |
| `floor` | hall, side-door, hallway, corridor, passage, room, inside, floor, lobby, foyer, metal |
| `bright` | bright-floor |
| `warm` | warm-floor |
| `pink` | pink-floor |
| `dark` | dark-floor, cave, cavern, underground, ruins |
| `servers` | server, servers, server-room, engine, machine, workshop, smithy, forge |
| `core` | core, reactor, power, temple, shrine, church, throne, castle, palace |
| `terminals` | control, command, terminal, terminals, office, bridge |
| `gateway` | portal, teleporter, gateway, lift, elevator |
| `archive` | library, archive, records, memory |
| `storage` | cellar, vault, storage, warehouse, cargo, recycle-bin |
| `quarantine` | prison, jail, cell, brig, firewall, quarantine |
| `sleep` | bedroom, quarters, dormitory, dorm, sleep-mode, inn |
| `mess` | kitchen, scullery, dining, canteen, cafe, tavern, bar, nightclub, club, pub, restaurant |
| `repair` | infirmary, hospital, clinic, repair, bath, bathroom |
| `shop` | shop, store, market, exchange |
| `garden` | greenhouse, conservatory, flowers, planters, common-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `home` | home, house, study, lounge, living-room |
| `pit` | arena, ring, duel, training, stadium |
| `void` | void-floor |
| `lair` | lair, dark-server, virus, nightmare |
| `classroom` | classroom, school, academy, lecture |
| `loading-ring` | loading, waiting-room, buffer |
| `pointer` | pointer, welcome, front-desk |
| `tape-reels` | tape-room, tapes, backups |
| `data-fall` | data-stream, data-fall |
| `key-seats` | keys, key-seats, chat-room |
| `shield` | antivirus, shield, guard-post |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).
