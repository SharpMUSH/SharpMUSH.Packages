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

## Maps of indoor rooms

An indoor set draws floors, walls and furniture. On a map of rooms, the type of the room chooses its floor and furniture, an exit becomes a doorway, and the set draws the walls:

```
&ENVIRONMENT here=dressing-room
```

One map can have outdoor and indoor levels. Name the set for a level on the map, here for level 1:

```
&MAP`TILES Westmarch=tiles-anime/ribbon-city
&MAP`LEVEL`1`TILES Westmarch=tiles-anime/moonlight-palace
```

On a painted map, paint `wall` round a room and leave a gap for its doorway.

## Night and effects

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Ribbon City

A pastel town by a lilac sea, with a moon clock, a palace, a Ferris wheel and shops shaped like cakes.

![Ribbon City by day.](shots/ribbon-city.webp)

At night:

![Ribbon City at night, with lit windows.](shots/ribbon-city-night.webp)

Palettes: Night, Sunset.

For the effect **In the air**: Hearts and petals, Falling stars.

Large on four places: `moon-clock`, `palace`, `wheel`, `school`.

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
| `moon-clock` | clock, clocktower, tower, spire, monument |
| `palace` | castle, palace, fort, keep, hall, manor, government |
| `wheel` | fairground, funfair, amusement, carnival, wheel |
| `shops` | shop, store, market, shops, bakery, cafe, inn, tavern, bar |
| `carousel` | carousel, park, playground |
| `fountain` | fountain, well, wishing-well |
| `school` | school, academy, library, archive, university |
| `observatory` | observatory, planetarium, laboratory |
| `moon-gate` | gate, portal, temple, church, shrine, chapel |
| `crystals` | crystal, crystals |
| `swan` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |
| `balloons` | balloon, balloons, sky, air |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Moonlight Palace

The rooms of a palace: a throne room, a ballroom, a hall of mirrors, a sweet shop and the secret base below.

![Moonlight Palace by day.](shots/moonlight-palace.webp)

At night:

![Moonlight Palace at night, with lit windows.](shots/moonlight-palace-night.webp)

Palettes: Evening, Eclipse.

For the effect **In the air**: Stars and hearts.

Large on four places: `throne`, `stairs`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `rose` | carpet |
| `lilac` | plush |
| `candy` | tiles |
| `mint` | mint-tiles |
| `night` | starlight |
| `parquet` | parquet |
| `stone` | flags |
| `throne` | throne, throne-room, castle, palace, keep, fort |
| `ballroom` | ballroom, dance, dancing, stage, concert |
| `parlour` | parlour, parlor, lounge, sitting-room, drawing-room, tea-room |
| `mirror` | mirror, transformation, portal, dressing-room, wardrobe |
| `base` | control, command, observatory, laboratory, lab, base, workshop, smithy, forge |
| `altar` | temple, shrine, chapel, church, altar, crystal |
| `sweets` | shop, store, market, cafe, bakery, inn, tavern, sweets |
| `kitchen` | kitchen, scullery, pantry |
| `bedroom` | bedroom, quarters, dormitory, dorm, nursery |
| `bath` | bath, bathroom, washroom |
| `library` | library, archive, study, school, classroom, academy, office |
| `treasury` | cellar, vault, treasury, storage |
| `prison` | prison, jail, cell, tower |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Encore Hall

The inside of a concert arena: the stage, the audience, practice rooms with mirrors, dressing rooms, a recording studio, offices and the flat where the group lives.

![Encore Hall by day.](shots/encore-hall.webp)

At night:

![Encore Hall at night, with lit windows.](shots/encore-hall-night.webp)

Palettes: Show time, Lights down.

For the effect **In the air**: Confetti.

Large on four places: `stage`, `meeting`.

| Drawn as | Terrain types |
|---|---|
| `plaza` | plaza, outside, city, town, garden, park, grass |
| `forest` | forest, wood, woods, trees |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer, backstage |
| `lino` | gallery |
| `maple` | studio-floor |
| `dark` | arena-floor |
| `soft` | carpet |
| `straw` | tatami |
| `grey` | concrete |
| `audience` | audience, crowd, seats, stands, fans |
| `stage` | stage, concert, show, arena, stadium, theatre, theater |
| `control` | control, control-room, sound-booth, lighting |
| `practice` | practice, practice-room, rehearsal, dance, dance-studio, training, gym |
| `dressing` | dressing-room, dressing, makeup, wardrobe, costume |
| `studio` | studio, recording, recording-studio, music-room, booth |
| `broadcast` | broadcast, television, tv-studio, press, interview |
| `office` | office, agency, study, work, government, reception |
| `meeting` | meeting, meeting-room, conference |
| `lounge` | lounge, green-room, break-room, common-room, canteen, cafe, waiting-room |
| `goods` | shop, store, market, goods, merchandise, souvenir |
| `tickets` | tickets, ticket-office, ticket-gate, box-office |
| `bedroom` | bedroom, dormitory, dorm, quarters |
| `kitchen` | kitchen, scullery, pantry |
| `bath` | bath, bathroom, washroom, showers |
| `storage` | cellar, vault, storage, basement, warehouse |
| `archive` | library, archive, records |
| `stairs` | stairs, staircase, stairway, lift, elevator |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Encore District

The modern Japanese city round the arena, with blocks of flats, a raised railway station, a dance school, small shops, a shrine and bright screens.

![Encore District by day.](shots/encore-district.webp)

At night:

![Encore District at night, with lit windows.](shots/encore-district-night.webp)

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
| `flats` | apartments, flats, dormitory, city-block |
| `shrine` | shrine, temple |
| `station` | station, train, train-station, subway, tram, railway |
| `practice` | dance, practice, practice-room, gym, dojo, training, barracks |
| `dome` | arena, dome, stadium, hall, castle, fort, palace, keep |
| `open-stage` | stage, concert, open-air, festival, bandstand |
| `hotel` | hotel, inn, tower, skyscraper |
| `live-house` | club, tavern, bar, pub, nightclub, live-house |
| `shops` | shop, store, market, shops, cafe |
| `studio` | studio, recording, office, school, academy, laboratory, government |
| `theatre` | theatre, theater, cinema, library, museum, opera |
| `ticket-booth` | ticket-booth, booth, kiosk, stall, gate |
| `stalls` | stalls, fair, bazaar |
| `screen` | screen, billboard, sign, statue, monument |
| `fountain` | fountain, well, park |
| `crowd` | crowd, audience, fans |
| `hall` | church, chapel, wedding |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps, banner, banners |
| `vending` | vending, vending-machine |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Tournament Lands

Bright adventure country. It has a coliseum, a ring, a dojo, a guild, a village leader's round tower, a floating island, a sailing ship, orange cliffs and a dark fortress.

![Tournament Lands by day.](shots/tournament-lands.webp)

At night:

![Tournament Lands at night, with lit windows.](shots/tournament-lands-night.webp)

Palettes: Night, Showdown at sunset, Final round.

For the effect **In the air**: Leaves, Sparks of energy.

Large on four places: `arena-ring`, `coliseum`, `fortress`, `ship`, `round-tower`.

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
| `shops` | shop, store, market, shops, smithy, forge, cafe, restaurant |
| `medic` | clinic, hospital, infirmary, camp, tent |
| `temple` | temple, shrine, church, library |
| `fortress` | fortress, lair, hideout, prison, stronghold |
| `scoreboard` | scoreboard, sign, board |
| `ship` | boat, boats, ship, harbour, harbor, dock, pier |
| `round-tower` | council, government, hall, office, town-hall, palace |
| `guild` | guild, tavern, inn, club, pub |
| `floating-isle` | floating-island, sky-island, hermitage, summit |
| `crystal` | crystal, power, energy, magic, fountain, well |
| `banner` | banner, banners, lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Fighters' Hall

The rooms of a fighting school and its arena: a dojo, a ring with stands, a guild room, a noodle kitchen, a scroll library, an infirmary and a throne room.

![Fighters' Hall by day.](shots/fighters-hall.webp)

At night:

![Fighters' Hall at night, with lit windows.](shots/fighters-hall-night.webp)

Palettes: Evening, Final battle.

For the effect **In the air**: Sparks.

Large on four places: `arena`, `throne`, `stairs`.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `mat` | mat |
| `red` | carpet |
| `slabs` | arena-floor |
| `dark` | dungeon |
| `clean` | sickroom |
| `kitchen-tiles` | tiles |
| `dojo` | dojo, training, gym, practice, barracks, guard, garrison |
| `arena` | arena, ring, tournament, duel, battle, stadium |
| `stands` | audience, crowd, stands, seats, spectators |
| `guild` | guild, guildhall, tavern, inn, bar, pub, dining, restaurant, canteen |
| `kitchen` | kitchen, scullery, noodle-shop, cafe, pantry |
| `school` | classroom, school, academy, lecture |
| `library` | library, archive, study, records |
| `shrine` | temple, shrine, chapel, church, meditation |
| `bedroom` | bedroom, quarters, dormitory, dorm, cabin |
| `infirmary` | infirmary, hospital, clinic, healing |
| `bath` | bath, bathroom, washroom, hot-spring |
| `store` | cellar, vault, storage, armoury, armory, basement |
| `shop` | shop, store, market, smithy, forge, workshop |
| `throne` | throne, throne-room, castle, fort, fortress, keep, stronghold, lair, palace |
| `prison` | prison, jail, cell, brig, dungeon-cell |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Ranger Country

Sunny country with tall grass, nests and paddocks, and the lodge, lookout and hatchery of the rangers who work there.

![Ranger Country by day.](shots/ranger-country.webp)

At night:

![Ranger Country at night, with lit windows.](shots/ranger-country-night.webp)

Palettes: Night, Late sun, Morning mist.

For the effect **In the air**: Floating seeds, Dragonflies.

Large on four places: `lodge`, `paddock`.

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
| `lodge` | lodge, castle, hall, government, fort, palace, keep, town-hall |
| `lookout` | lookout, tower, spire, watchtower, lighthouse |
| `paddock` | paddock, pen, corral, ranch |
| `hatchery` | hatchery, nursery, temple, church, shrine, chapel |
| `nests` | nest, nests, eggs |
| `burrows` | burrow, burrows, den, warren |
| `berries` | berries, orchard, berry-orchard, grove |
| `tents` | camp, tent, tents, campsite |
| `supply` | shop, store, market, shops, supply, tavern, inn, bar |
| `animal-doctor` | clinic, hospital, infirmary, animal-doctor |
| `field-station` | laboratory, library, school, academy, field-station, observatory, museum |
| `stable` | stable, stables, barn |
| `training-ring` | arena, training, training-ground, barracks, ring, practice |
| `hot-spring` | hot-spring, spring, bath, baths, fountain, well |
| `cave` | cave, cavern, grotto, mine, dungeon, prison |
| `old-stones` | ruins, ruin, monument, statue, standing-stones |
| `gate` | gate, gates, entrance |
| `signpost` | signpost, sign, notice-board |
| `tall-grass` | tall-grass, long-grass, reeds, savanna |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps, lantern |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Ranger Lodge

The rooms of the rangers' lodge: a fireside, a hatchery with incubators, pens, a clinic, a map room, a supply shop and a greenhouse.

![Ranger Lodge by day.](shots/ranger-lodge.webp)

At night:

![Ranger Lodge at night, with lit windows.](shots/ranger-lodge-night.webp)

Palettes: Evening, Sunset.

For the effect **In the air**: Dust and seeds.

| Drawn as | Terrain types |
|---|---|
| `lawn` | garden, grass, field, park, outside, plains, meadow |
| `flowers` | flowers, flowerbed, farmland, farm |
| `forest` | forest, wood, woods, trees |
| `pond` | water, pond, river, lake, sea |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer |
| `rug` | rug |
| `straw` | straw |
| `clean` | clinic-floor |
| `flags` | stone-floor |
| `earth` | planting |
| `hearth` | hearth, fireplace, inn, tavern |
| `lounge` | lounge, common-room, parlour, parlor, sitting-room, lodge, manor, government |
| `hatchery` | hatchery, nursery, nest, incubator |
| `pens` | stable, stables, pens, kennel, paddock, barn |
| `clinic` | clinic, infirmary, hospital, healing |
| `station` | control, command, map-room, study, office, library, archive, school, classroom |
| `supplies` | shop, store, market, gear, supplies, smithy, workshop, forge |
| `storage` | cellar, vault, storage, basement, warehouse |
| `greenhouse` | greenhouse, conservatory, berry-garden, planters |
| `kitchen` | kitchen, scullery, pantry, dining, canteen, mess |
| `bedroom` | bedroom, quarters, dormitory, dorm, bunkhouse, barracks |
| `bath` | bath, bathroom, washroom |
| `stairs` | stairs, staircase, stairway |
| `cage` | prison, jail, cell, cage |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).

## Data Land

A country made of data. The ground is made of small blocks, the trees are cubes, and code runs down the rivers.

![Data Land by day.](shots/data-land.webp)

At night:

![Data Land at night, with lit windows.](shots/data-land-night.webp)

Palettes: Night, Amber screen, System error.

For the effect **In the air**: Loose bits.

Large on four places: `data-core`.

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
| `data-core` | castle, palace, fort, keep, government, core, data-core, hall |
| `server-towers` | server, tower, spire, skyscraper, watchtower, lighthouse, archive, library |
| `portal` | portal, gate, gates, temple, church, shrine, chapel |
| `firewall` | firewall, fortress, barracks, stronghold, wall |
| `antenna` | antenna, laboratory, school, academy, relay, observatory |
| `shops` | shop, store, market, shops, tavern, inn, bar, cafe, smithy, forge |
| `repair` | clinic, hospital, infirmary, repair |
| `quarantine` | prison, quarantine, jail, dungeon |
| `arena` | arena, ring, training, stadium, dojo, theatre |
| `glitch` | glitch, ruins, ruin, wasteland, badlands, corrupted, swamp |
| `cubes` | cube, cubes, crystal, crystals, statue, monument |
| `fountain` | fountain, well, park |
| `data-farm` | data-farm, orchard, greenhouse |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Server Halls

The rooms inside a computer: rows of servers, a core, terminals, an archive, a gateway, a quarantine room and a repair shop.

![Server Halls by day.](shots/server-halls.webp)

At night:

![Server Halls at night, with lit windows.](shots/server-halls-night.webp)

Palettes: Low power, Virus alert.

For the effect **In the air**: Loose data.

Large on four places: `core`.

| Drawn as | Terrain types |
|---|---|
| `grid` | grid, garden, grass, field, park, outside, air, space, void |
| `floor` | hall, hallway, corridor, passage, room, inside, floor, lobby, foyer, metal |
| `bright` | bright-floor |
| `warm` | warm-floor |
| `pink` | pink-floor |
| `dark` | dark-floor |
| `servers` | server, servers, server-room, engine, machine, workshop, smithy, forge |
| `core` | core, reactor, power, temple, shrine, church, throne, castle, palace |
| `terminals` | control, command, terminal, terminals, office, study, bridge, school, classroom |
| `gateway` | portal, teleporter, gateway, lift, elevator |
| `archive` | library, archive, records, memory |
| `storage` | cellar, vault, storage, warehouse, cargo, recycle-bin |
| `quarantine` | prison, jail, cell, brig, firewall, quarantine |
| `sleep` | bedroom, quarters, dormitory, dorm, sleep-mode, inn |
| `mess` | kitchen, scullery, dining, canteen, cafe, tavern, bar |
| `repair` | infirmary, hospital, clinic, repair, bath, bathroom |
| `shop` | shop, store, market, exchange |
| `garden` | greenhouse, conservatory, flowers, planters, lounge, common-room |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch, gate |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `path` (path, road, trail, street).
