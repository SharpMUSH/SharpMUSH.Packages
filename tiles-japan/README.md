![Japan Tiles logo](logo.webp)

# Japan Tiles

Eight tile sets for World maps, from the myth and cities of Japan: four of the land and its towns, and four of the rooms inside. Six are pixel art. Ink Scroll and Paper Rooms are painted in black ink with a brush.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-japan/night-parade
```

The sets of the land draw the standard terrain types, such as `field`, `beach`, `city` and `tower`, so a map painted for another set can use them. Each also has types of its own, such as `spider-lilies`, `gate-path` or `ferris-wheel`. For a standard type that one lacks, it draws the nearest it has.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=shrine
```

A set of the rooms inside draws walls round the rooms, doors where the exits lead through them, and a little furniture for each kind of room, with open floor for people. Name the kind as the room's terrain, or choose a ground of the set:

```
&ENVIRONMENT here=kitchen
&MAP`TILE here=bath
```

Each set has the palette `night`, in which windows, lamps and fires light up. To add one of a set's sky effects, name it on the map:

```
&MAP`EFFECT`SKY Westmarch={"kind":"sky","sprite":"wisps"}
```

## Night Parade

A dark country of spirits. Blue flames float over the graves, red spider lilies grow in the fields, and a black castle stands above a crooked town.

![A dark land with a town by a lake, a black castle, red lilies and graves with blue flames.](shots/night-parade.webp)

At night:

![The same land at night, with lit windows and lanterns.](shots/night-parade-night.webp)

Palettes: Night (`night`), Red moon (`blood-moon`).

Sky effects: Spirit wisps (`wisps`), Drifting lanterns (`lanterns`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `marsh` | swamp, marsh, bog, mire, fen |
| `rice` | farmland, farm, rice, paddy |
| `crops` | garden, crops, vegetables, pasture, wheat |
| `lilies` | spider-lilies, red-lilies |
| `bamboo` | bamboo, jungle, rainforest |
| `village` | village, hamlet, settlement |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `flames` | spirit-flames, ghosts, spirits, haunted, wisps |
| `statues` | statues, statue, monument, roadside-shrine |
| `ruins` | ruins, ruin, ruined-temple, rubble |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | street, plaza, square, paving, city |
| `festival` | festival, night-market, fair |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `keep` | dark-keep, castle, palace, fortress, fort, keep, stronghold, base |
| `shrine` | shrine, temple, church, monastery, chapel |
| `gate` | gate, arch, gatehouse |
| `inn` | inn, tavern, pub, hotel, teahouse, bar |
| `bath` | bathhouse, bath, hot-spring, hall, manor, town-hall, government |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `barracks` | barracks, guard, garrison |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `tower` | tower, pagoda, spire, lighthouse |
| `ghost-ship` | ghost-ship, ship, harbour, port, dock, docks, pier |
| `raft` | boat, boats, raft |

Ways: `road` (road, path, trail); `bridge` (bridge). A road that crosses water becomes a bridge.

## Lantern Inn

An old inn at night, of dark timber, with lanterns that burn blue. It has round wooden baths, straw mats, folding screens and a small shrine.

![The dark rooms of an inn, with steaming baths, low tables, bookshelves and umbrellas along the hall.](shots/lantern-inn.webp)

At night:

![The inn with its blue lanterns lit.](shots/lantern-inn-night.webp)

Palettes: Late night (`night`), Red moon (`red-moon`).

Sky effects: Blue flames (`wisps`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `raked` | courtyard, gravel, sand |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Thousand Gates

A shrine mountain in autumn. Rows of red gates climb between maples to the great shrine, past hot springs, tea fields and a garden of raked gravel. Each place painted `gates` has one gate; paint `steps` between them to set the gates further apart.

![A row of red gates that climbs from a town to a shrine among red and orange trees.](shots/thousand-gates.webp)

At night:

![The shrine town at night, with stone lanterns lit.](shots/thousand-gates-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Maple leaves (`leaves`), Fireflies (`fireflies`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `spring` | hot-spring, onsen, bath, spring |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `tea` | tea, tea-field |
| `bamboo` | bamboo, jungle, rainforest |
| `village` | village, hamlet, settlement |
| `old-tree` | old-tree, giant-tree |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `gravel` | rock-garden, garden, raked-gravel |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | street, plaza, square, paving, city |
| `steps` | steps, stairs, stairway |
| `avenue` | lantern-path, lanterns, avenue |
| `gates` | gates, gate-path, thousand-gates |
| `gate` | gate, big-gate, arch, gatehouse |
| `stone-gate` | stone-gate, small-gate |
| `foxes` | fox-statues, statue, statues |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `great` | great-shrine, castle, palace, fortress, keep, fort, stronghold, base |
| `sacred` | sacred-tree, monument |
| `shrine` | shrine, temple, church, hall, chapel, town-hall |
| `temple` | monastery, prayer-hall, manor, government |
| `pagoda` | pagoda, spire, lighthouse |
| `drum` | tower, drum-tower, bell-tower |
| `inn` | inn, tavern, pub, hotel, bathhouse, bar |
| `teahouse` | teahouse, tea-house, cafe |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `store` | storehouse, library, archive, study, warehouse |
| `dojo` | dojo, barracks, guard, garrison |
| `boat` | boat, boats, ship, harbour, port, dock, docks, pier |

Ways: `road` (road, path, trail); `bridge` (bridge). A road that crosses water becomes a bridge.

## Cedar Hall

A shrine and its guest house in cedar wood, with red doorways, paper screens and straw mats. The altar stands under a thick straw rope.

![Rooms off a wooden hall: an altar under a straw rope, shelves of scrolls, beds on the floor and a kitchen.](shots/cedar-hall.webp)

At night:

![The hall at night, with paper lamps lit.](shots/cedar-hall-night.webp)

Palettes: Lamplight (`night`), Dusk (`dusk`).

Sky effects: Falling leaves (`leaves`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `raked` | courtyard, gravel, sand |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Ink Scroll

Mountains, rivers and temples in black ink on pale paper, with red for gates, maples and seals.

![Ink mountains in mist, a wide river and a temple town, painted in black and grey with touches of red.](shots/ink-scroll.webp)

At night:

![The same land by moonlight.](shots/ink-scroll-night.webp)

Palettes: Moonlight (`night`), Old paper (`old-paper`), Indigo ink (`indigo`).

Sky effects: Cranes (`crane`), Drifting mist (`drift`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `mist` | mist, fog, air, cloud, clouds, sky, void, space |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `bamboo` | bamboo, jungle, rainforest |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, bog, mire |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `tea` | tea, garden, tea-field |
| `village` | village, hamlet, settlement |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `ruins` | ruins, ruin, rubble |
| `rock` | mountain, mountains, peak, rock, stone |
| `cliffs` | cliff, cliffs, plateau, mesa |
| `great-peak` | great-peak, sacred-mountain, monument |
| `paving` | city, street, plaza, square, paving |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `temple` | temple, shrine, church, monastery, chapel |
| `cliff-temple` | cliff-temple, hermitage, mountain-temple |
| `pagoda` | tower, pagoda, spire, lighthouse |
| `pavilion` | pavilion, teahouse, gazebo |
| `gate` | gate, arch, gatehouse |
| `castle` | castle, palace, fortress, fort, keep, stronghold, base |
| `inn` | inn, tavern, pub, hotel, bar |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `barracks` | barracks, guard, garrison, hall, manor, town-hall, government |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `statue` | statue, statues |
| `boat` | boat, boats, ship, fishing |
| `dock` | harbour, port, dock, docks, pier |

Ways: `road` (road, path, trail); `bridge` (bridge). A road that crosses water becomes a bridge.

## Paper Rooms

A scholar's house painted in black ink on pale paper, with red for cushions, seals and umbrellas. The study has brushes and half-finished paintings.

![Rooms painted in ink: paper walls, low tables, folding screens, bookshelves and a shrine, with pines in the garden.](shots/paper-rooms.webp)

At night:

![The house by lamplight.](shots/paper-rooms-night.webp)

Palettes: Lamplight (`night`), Old paper (`old-paper`), Indigo ink (`indigo`).

Sky effects: Drifting mist (`drift`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `bamboo` | bamboo |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `raked` | courtyard, gravel, sand |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office, studio, painting-room |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Loop Line

A modern city by the bay, with cherry trees, a railway, a red lattice tower and a snow-capped mountain behind it.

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
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `rice` | farmland, farm, rice, paddy |
| `crops` | garden, crops, vegetables, allotment, pasture, wheat |
| `cherry` | cherry-trees, cherry, blossom, blossoms |
| `park` | park, playground |
| `village` | village, hamlet, settlement |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `volcano` | great-mountain, sacred-mountain |
| `paving` | street, plaza, square, paving, city |
| `town` | town, house, home, houses, suburb, cottage |
| `flats` | apartments, flats, residential, tenement |
| `neon` | neon-street, nightlife, shopping-street, arcade |
| `offices` | downtown, offices, skyscraper, building |
| `konbini` | convenience-store, store |
| `market` | shop, shops, market, marketplace |
| `gateway` | gate, arch, shopping-arch |
| `izakaya` | inn, tavern, pub, bar, restaurant |
| `hotel` | hotel |
| `bath` | bathhouse, bath, hot-spring |
| `school` | school, academy, university |
| `hospital` | hospital, clinic |
| `police` | police, police-box, prison, jail |
| `fire` | fire-station, barracks, guard |
| `library` | library, archive, study, museum |
| `hall` | hall, city-hall, manor, government, town-hall |
| `works` | smithy, factory, workshop, warehouse |
| `barn` | stable, stables, barn |
| `temple` | temple, monastery, church, chapel |
| `shrine` | shrine |
| `castle` | castle, palace, fortress, fort, keep, stronghold, base |
| `tower` | lattice-tower, tower, spire, monument, lighthouse |
| `station` | station, railway-station, platform |
| `wheel` | ferris-wheel, funfair, amusement |
| `crane` | docks, dock, crane, container-port |
| `ship` | ship, ferry, harbour, port, pier |
| `fishing` | boat, boats, fishing |

Ways: `road` (road, path, trail, highway); `bridge` (bridge); `rail` (railway, rail, train, tracks, tram). A road that crosses water becomes a bridge.

## City Rooms

Flats, shops, offices, classrooms, bars and arcades of a city today.

![A bright hall with a shop, an office, a classroom, a living room, a kitchen and a bathroom.](shots/city-rooms.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, station |
| `boards` | boards, wooden-floor |
| `living` | parlour, parlor, lounge, sitting-room, living-room, apartment, home |
| `tiles` | tiles, tiled-floor |
| `kitchen` | kitchen, scullery, pantry |
| `carpet` | carpet, rug |
| `office` | office, study |
| `concrete` | concrete, garage |
| `stores` | cellar, vault, basement, storeroom, storage |
| `library` | library, archive |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters |
| `bath` | bath, bathroom, washroom |
| `laundry` | laundry |
| `shop` | shop, store, convenience-store, market |
| `classroom` | classroom, school |
| `lectern` | blackboard, lecture-hall |
| `lockers` | lockers, changing-room, locker-room |
| `bar` | bar, tavern, pub, inn, hearth |
| `arcade` | arcade, casino, game-room |
| `meeting` | meeting-room, boardroom, conference-room |
| `dining` | dining, dining-room, cafe, restaurant, ballroom, banquet |
| `stairs` | stairs, staircase, stairway, escalator |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.
