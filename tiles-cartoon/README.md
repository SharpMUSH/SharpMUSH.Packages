![Cartoon Tiles logo](logo.webp)

# Cartoon Tiles

Three worlds that draw a World map like a cartoon: a printed comic, an early film cartoon and a 1980s adventure cartoon.

Each world is a pair of tile sets: one draws the outdoors, the other the rooms inside buildings. They work together on one map.

## Use a set

Open a map on the World map page, choose **Edit map**, open the **Map** tab, pick the set under **Tile set and colours**, and apply. Pick the outdoor set. It brings its indoor set with it.

In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-cartoon/comic-city
```

Say what the land is, and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=station
```

A palette changes the colours of the whole map. Every set has the palette `night`:

```
&MAP`PALETTE Westmarch=night
```

Every set draws all the standard types, such as `field`, `beach`, `city` and `castle`, so a map painted for another set works with these too.

## Buildings that open

A room with the terrain `inside` or `corridor` is part of a building. Rooms like these that are joined by exits stand under one roof, and the roof lifts when you walk in. A landmark says what the room is:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=kitchen
```

An exit up or down to a room on another level draws stairs.

Every set has four kinds of front for its buildings. Which one a building gets can depend on the rooms inside it: a shop doesn't look like a prison.

Each set has furniture of its own:

![Seat, bed, fireplace, bookshelf, desk, stove, stage, clock and plant of each set in the package.](shots/furniture.webp)

Small things have a shape of their own too:

![Globe, piano, statue, narrow bed, barrels, garden seat, banner, lift and stairs of each set in the package.](shots/small-things.webp)

## Town walls

A room with the landmark `gatehouse` puts a wall around the town of rooms it belongs to. The road goes through the gate.

On a painted map, paint the wall with the terrain `wall`. It can run straight or slanting. Where a road crosses it there is a gate, and where a river crosses it there is a gate for the water.

![A town of Star Kingdom with straight and slanting walls. A river runs through a gate in the wall.](shots/walls.webp)

## Buildings in the 3D view

In the 2.5D and 3D views most buildings are solid: turn the map to see their sides and backs. Round and very thin ones, such as a water tower, turn to face you instead.

## Portal themes

| Tile set | Portal theme |
|---|---|
| Comic City | Comic Book |
| Silver Screen | Rubber Hose |
| Star Kingdom | 80s Cartoon |

The pairs are suggestions. Any set works with any theme.

## Comic City

A bright city in thick ink lines, shaded with printed dots. Its best-known places are the heroes' headquarters, a newspaper with a globe on its roof, a manor above a cave, and a chemical works.

![A walled town in Comic City, with one building open.](shots/comic-city.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Comic City adds to the standard ones, each under its type.](shots/comic-city-places.webp)

At night the windows and street lamps light up:

![Comic City at night, with lit windows and street lamps.](shots/comic-city-night.webp)

Palettes: `night` (Night), `newsprint` (Newsprint).

Pictures for a sky effect: `gull`, `plane`.

Outdoors:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `sky` | air, sky, cloud, clouds, void, space |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, metal |
| `lot` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb, suburbs |
| `shops` | shop, store, market, shops, mall |
| `diner` | inn, tavern, bar, pub, hotel, diner, restaurant, kitchen |
| `theatre` | theatre, theater, cinema, club |
| `cityhall` | hall, palace, government, courthouse |
| `museum` | library, archive, study, museum |
| `bank` | bank, vault, cellar |
| `police` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell, brig |
| `lab` | laboratory, lab, science |
| `hospital` | hospital, clinic |
| `church` | temple, church, shrine, chapel |
| `school` | school, university |
| `works` | factory, warehouse, industry, industrial |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `lair` | castle, fort, fortress, keep, stronghold, base, lair |
| `observatory` | tower, spire, observatory, antenna, mast, dish |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, fountain |
| `headquarters` | headquarters, hero-base, embassy |
| `newspaper` | newspaper, newsroom, press |
| `fair` | fairground, funfair, carnival, amusement-park, circus |
| `subway` | subway, metro, underground-station |
| `station` | station, train-station, terminus, airport, spaceport |
| `mansion` | manor, mansion, estate, villa |
| `stadium` | arena, stadium, sports-ground |
| `chemworks` | power-station, chemical-works, refinery, plant, reactor |
| `firehouse` | fire-station, firehouse |
| `graves` | graveyard, cemetery, graves |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`comic-city-indoors`):

| Drawn as | Terrain types |
|---|---|
| `garden` | grass, field, plains, garden, park, lawn, outside, meadow, yard |
| `trees` | forest, wood, woods, grove, jungle |
| `pond` | water, pond, fountain, pool, lake |
| `hall` | hall, hallway, corridor, passage, room, foyer, inside, indoors, plaza, building, city, town, village, side-door |
| `carpet` | carpeted |
| `wood` | boards, boarded |
| `tile` | tiled |
| `stone` | flagstones, cave |
| `plate` | plated |
| `marble` | marbled |
| `lounge` | lounge, parlour, parlor, living-room, sitting-room, drawing-room, smoking-room, common-room |
| `home` | home, house, apartment, flat, cabin, quarters, crew |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, dormitory |
| `bathroom` | bath, bathroom, washroom, spa |
| `kitchen` | kitchen, galley, pantry, scullery |
| `dining` | dining, dining-room, restaurant, mess, mess-hall, cafeteria, banquet, ballroom |
| `library` | library, archive, archives |
| `study` | study, office, records |
| `school` | school, classroom, academy, briefing |
| `shop` | shop, store, market, trade, stall |
| `bar` | inn, bar, pub, tavern, club, nightclub, saloon |
| `stage` | theatre, theater, stage, cinema, studio, auditorium |
| `lab` | laboratory, lab, science, research |
| `ward` | hospital, clinic, infirmary, medical, medbay, surgery |
| `workshop` | smithy, forge, blacksmith, workshop, garage, parking, hangar, armourer |
| `barracks` | barracks, guard, guardhouse, armory, police, security |
| `prison` | prison, cell, jail, dungeon, brig |
| `temple` | temple, church, chapel, shrine, sanctum |
| `cellar` | cellar, basement, storage, warehouse, cargo, cargo-hold, stockroom |
| `vault` | vault, bank, treasury |
| `throne` | castle, throne, throne-room, court, palace, council |
| `engine` | factory, works, engine, engineering, machine, power, reactor, mill |
| `glasshouse` | conservatory, greenhouse, hydroponics, courtyard, flowers |
| `gallery` | museum, exhibit, gallery, monument, statue |
| `stable` | stable, stables, barn, farm |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs, tower |
| `steps-down` | stairs-down, downstairs |
| `lift` | lift, elevator, turbolift |
| `base` | lair, hideout, headquarters, base, bridge, command, control, control-room |
| `press` | press, newsroom, newspaper, print-shop |
| `trophies` | trophy-room, trophies, costume-room, armoury |
| `platform` | platform, subway, metro, station |
| `court` | courtroom, courthouse, tribunal |
| `cafe` | cafe, diner, coffee-shop |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |

## Silver Screen

A land in black, white and grey with a little dark red. Houses lean, some have faces, and boats, mills and flowers move as if to music. It has a circus, a film studio, a toy shop and a haunted manor.

![A walled town in Silver Screen, with one building open.](shots/silver-screen.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Silver Screen adds to the standard ones, each under its type.](shots/silver-screen-places.webp)

At night:

![Silver Screen at night.](shots/silver-screen-night.webp)

Palettes: `night` (Night), `tinted` (Amber tint).

Pictures for a sky effect: `notes`, `tunes`.

Outdoors:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `sky` | air, sky, cloud, clouds, void, space |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `club` | club, jazz club, nightclub, dance hall |
| `piano` | stage, music, bandstand |
| `inn` | inn, tavern, bar, pub, hotel, restaurant, kitchen |
| `theatre` | theatre, theater, cinema |
| `hall` | hall, palace, manor, government |
| `library` | library, archive, study, school |
| `police` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `church` | temple, church, shrine, chapel |
| `works` | factory, warehouse, industry, industrial |
| `smithy` | smithy, forge, blacksmith, workshop, garage |
| `barn` | stable, stables, barn, ranch |
| `mill` | windmill, mill |
| `haunt` | castle, fort, fortress, keep, stronghold, haunted house, haunted, base |
| `lighthouse` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, riverboat |
| `ruins` | ruins, ruin, rubble |
| `circus` | circus, big-top, carnival, arena, stadium |
| `fair` | fairground, funfair, amusement-park, ferris-wheel |
| `studio` | film-studio, studio, movie-lot |
| `station` | station, train-station, terminus |
| `graves` | graveyard, cemetery, graves |
| `sweets` | sweet-shop, candy-shop, bakery, cafe |
| `toyshop` | toy-shop, toy-factory |
| `hospital` | hospital, clinic, infirmary, healer |
| `radio` | radio-station, antenna, mast |
| `lab` | laboratory, lab, science, observatory |
| `airfield` | airport, hangar, spaceport, airship |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`silver-screen-indoors`):

| Drawn as | Terrain types |
|---|---|
| `garden` | grass, field, plains, garden, park, lawn, outside, meadow, yard |
| `trees` | forest, wood, woods, grove, jungle |
| `pond` | water, pond, fountain, pool, lake |
| `hall` | hall, hallway, corridor, passage, room, foyer, inside, indoors, plaza, building, city, town, village, side-door |
| `carpet` | carpeted |
| `wood` | boards, boarded |
| `tile` | tiled |
| `stone` | flagstones, cave |
| `plate` | plated |
| `marble` | marbled |
| `lounge` | lounge, parlour, parlor, living-room, sitting-room, smoking-room, common-room |
| `home` | home, house, apartment, flat, cabin, quarters, crew |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, dormitory |
| `bathroom` | bath, bathroom, washroom, spa |
| `kitchen` | kitchen, galley, pantry, scullery |
| `dining` | dining, dining-room, restaurant, mess, mess-hall, cafeteria, cafe, banquet, ballroom |
| `library` | library, archive, archives |
| `study` | study, office, records |
| `school` | school, classroom, academy, briefing |
| `shop` | shop, store, market, trade, stall |
| `bar` | inn, bar, pub, tavern, club, nightclub, saloon |
| `stage` | theatre, theater, stage, cinema, auditorium |
| `lab` | laboratory, lab, science, research |
| `ward` | hospital, clinic, infirmary, medical, medbay, surgery |
| `workshop` | smithy, forge, blacksmith, workshop, garage, parking, hangar, armourer |
| `barracks` | barracks, guard, guardhouse, armoury, armory, police, security |
| `prison` | prison, cell, jail, dungeon, brig |
| `temple` | temple, church, chapel, shrine, sanctum |
| `cellar` | cellar, basement, storage, warehouse, cargo, cargo-hold, stockroom |
| `vault` | vault, bank, treasury |
| `throne` | castle, throne, throne-room, court, palace, council |
| `engine` | factory, works, engine, engineering, machine, power, reactor, mill |
| `glasshouse` | conservatory, greenhouse, hydroponics, courtyard, flowers |
| `gallery` | museum, exhibit, gallery, monument, statue |
| `stable` | stable, stables, barn, farm |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs, tower |
| `steps-down` | stairs-down, downstairs |
| `lift` | lift, elevator, turbolift |
| `haunt` | attic, haunted, lair, hideout, crypt |
| `projection` | projection-room, projector, film-store |
| `animators` | animation-studio, drawing-room, art-room, studio |
| `circus` | circus, big-top, circus-ring, carnival |
| `toyworks` | toy-workshop, toy-factory, toyshop |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |

## Star Kingdom

Domed houses, rainbow bridges and pink woods. It has a castle in the clouds, a horned fortress for the villains, a portal, a palace under the sea, a treehouse and a hangar for robots.

![A walled town in Star Kingdom, with one building open.](shots/star-kingdom.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Star Kingdom adds to the standard ones, each under its type.](shots/star-kingdom-places.webp)

At night:

![Star Kingdom at night.](shots/star-kingdom-night.webp)

Palettes: `night` (Night), `storm` (Violet storm).

Pictures for a sky effect: `comet`, `horse`.

Outdoors:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `space` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel, restaurant, kitchen |
| `hall` | hall, palace, manor, government |
| `library` | library, archive, study, school, observatory |
| `lab` | laboratory, lab, science, factory |
| `barracks` | barracks, guard, garrison |
| `prison` | prison, jail, cell |
| `temple` | temple, church, shrine, chapel |
| `smithy` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `rocket` | spaceport, launch pad, rocket |
| `robot` | robot, giant robot, mecha |
| `castle` | castle, keep |
| `fortress` | fort, fortress, stronghold, base, lair |
| `tower` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, sword |
| `skycastle` | cloud-castle, sky-palace |
| `horned` | villain-lair, dark-castle, bunker |
| `portal` | portal, star-gate, teleporter |
| `mushrooms` | mushroom-village, mushroom-house, camp |
| `hangar` | hangar, airport, hero-base, outpost |
| `seapalace` | sea-palace, underwater-palace |
| `treefort` | treehouse, tree-fort |
| `arena` | arena, stadium, tournament |
| `healer` | hospital, healer, clinic, infirmary |
| `stage` | theatre, stage, concert-hall, theater, cinema |
| `crystalcave` | crystal-cave |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`star-kingdom-indoors`):

| Drawn as | Terrain types |
|---|---|
| `garden` | grass, field, plains, garden, park, lawn, outside, meadow, yard |
| `trees` | forest, wood, woods, grove, jungle |
| `pond` | water, pond, fountain, pool, lake |
| `hall` | hall, hallway, corridor, passage, room, foyer, inside, indoors, plaza, building, city, town, village, side-door |
| `carpet` | carpeted |
| `wood` | boards, boarded |
| `tile` | tiled |
| `stone` | flagstones, cave |
| `plate` | plated |
| `marble` | marbled |
| `lounge` | lounge, parlour, parlor, living-room, sitting-room, drawing-room, smoking-room, common-room |
| `home` | home, house, apartment, flat, cabin, quarters, crew |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, dormitory |
| `bathroom` | bath, bathroom, washroom, spa |
| `kitchen` | kitchen, galley, pantry, scullery |
| `dining` | dining, dining-room, restaurant, mess, mess-hall, cafeteria, cafe, banquet, ballroom |
| `library` | library, archive, archives |
| `study` | study, office, records |
| `school` | school, classroom, academy, briefing |
| `shop` | shop, store, market, trade, stall |
| `bar` | inn, bar, pub, tavern, club, nightclub, saloon |
| `stage` | theatre, theater, stage, cinema, studio, auditorium |
| `lab` | laboratory, lab, science, research |
| `ward` | hospital, clinic, infirmary, medical, medbay, surgery |
| `workshop` | smithy, forge, blacksmith, workshop, parking, armourer |
| `barracks` | barracks, guard, guardhouse, armoury, armory, police, security |
| `prison` | prison, cell, jail, dungeon, brig |
| `temple` | temple, church, chapel, shrine, sanctum |
| `cellar` | cellar, basement, storage, warehouse, cargo, cargo-hold, stockroom |
| `vault` | vault, bank, treasury |
| `throne` | castle, throne, throne-room, court, palace, council |
| `engine` | factory, works, engine, engineering, machine, power, reactor, mill |
| `glasshouse` | conservatory, greenhouse, hydroponics, courtyard, flowers |
| `gallery` | museum, exhibit, gallery, monument, statue |
| `stable` | stable, stables, barn, farm |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs, tower |
| `steps-down` | stairs-down, downstairs |
| `lift` | lift, elevator, turbolift |
| `play` | playroom, toy-room, nursery-room |
| `bridge` | bridge, command, control, control-room, cockpit |
| `gateway` | portal, portal-room, gateway, teleporter |
| `hangar` | robot-bay, hangar, launch-bay, garage |
| `villain` | lair, hideout, villain-hall, dark-throne |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |
