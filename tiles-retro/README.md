![Retro Tiles logo](logo.webp)

# Retro Tiles

Four worlds with a retro look: a neon coast, a world of glowing lines, a city after dark and the pictures of early home computer games.

Each world is a pair of tile sets: one draws the outdoors, the other the rooms inside buildings. They work together on one map.

## Use a set

Open a map on the World map page, choose **Edit map**, open the **Map** tab, pick the set under **Tile set and colours**, and apply. Pick the outdoor set. It brings its indoor set with it.

In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-retro/sunset-coast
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

![Globe, piano, statue, narrow bed, barrels, garden seat, banner, lift and stairs of Sunset Coast, Midnight City and Sixteen Colours.](shots/small-things.webp)

## Town walls

A room with the landmark `gatehouse` puts a wall around the town of rooms it belongs to. The road goes through the gate.

On a painted map, paint the wall with the terrain `wall`. It can run straight or slanting. Where a road crosses it there is a gate, and where a river crosses it there is a gate for the water.

![A town of Sunset Coast with straight and slanting walls. A river runs through a gate in the wall.](shots/walls.webp)

## Buildings in the 3D view

In the 2.5D and 3D views most buildings are solid: turn the map to see their sides and backs. Round and very thin ones, such as a water tower, turn to face you instead.

## Portal themes

| Tile set | Portal theme |
|---|---|
| Sunset Coast | Synthwave |
| Light Grid | Lumen Grid, Code Rain |
| Midnight City | Night Metropolis, Calling Card |
| Sixteen Colours | Sierra Nostalgia |

The pairs are suggestions. Any set works with any theme.

## Sunset Coast

Palms, pink beaches and neon signs on violet meadows. It has a motel, a petrol station, a boardwalk with a big wheel, a shopping mall, a roller rink and a car showroom.

![A walled town in Sunset Coast, with one building open.](shots/sunset-coast.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Sunset Coast adds to the standard ones, each under its type.](shots/sunset-coast-places.webp)

After dark:

![Sunset Coast after dark, with lit streets.](shots/sunset-coast-night.webp)

Palettes: `night` (After dark), `tape` (Worn tape).

Pictures for a sky effect: `bird`, `ship`.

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
| `void` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `arcade` | club, arcade, nightclub, casino |
| `diner` | tavern, bar, pub, diner, restaurant, kitchen |
| `screen` | theatre, theater, cinema, drive-in |
| `villa` | hall, palace, manor, government, villa |
| `institute` | library, archive, study, school, laboratory, lab |
| `chapel` | temple, church, shrine, chapel |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables, gas station |
| `station` | barracks, guard, garrison, police |
| `jail` | prison, jail, cell |
| `keep` | castle, fort, fortress, keep, stronghold, base |
| `lighthouse` | tower, spire, lighthouse |
| `marina` | harbour, harbor, port, dock, docks, pier, marina |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `motel` | motel, inn, hotel |
| `petrol` | petrol-station, gas-station, service-station |
| `boardwalk` | boardwalk, fairground, funfair, amusement-park, carnival |
| `radio` | radio-station, antenna, mast |
| `mall` | mall, shopping-centre, galleria |
| `pool` | pool, swimming-pool, water-park, spa |
| `airport` | airport, hangar, spaceport |
| `rink` | arena, stadium, roller-rink |
| `hospital` | hospital, clinic, infirmary, healer |
| `studio` | recording-studio, record-shop, studio |
| `showroom` | car-showroom, showroom |
| `bankhouse` | bank, office, offices, vault |
| `depot` | warehouse, factory, depot, works |
| `monorail` | station, monorail, train-station, terminus |
| `lifeguard` | beach-hut, lifeguard, outpost, camp |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`sunset-coast-indoors`):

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
| `bar` | inn, bar, pub, tavern, saloon |
| `stage` | theatre, theater, stage, cinema, auditorium |
| `lab` | laboratory, lab, science, research |
| `ward` | hospital, clinic, infirmary, medical, medbay, surgery |
| `workshop` | smithy, forge, blacksmith, workshop, parking, hangar, armourer |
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
| `arcade` | arcade, casino, games, lair, hideout |
| `poolside` | poolside, beach |
| `dance` | nightclub, disco, club, dance-floor |
| `recording` | recording-studio, studio, radio-station |
| `showroom` | car-showroom, showroom, garage |
| `gym` | gym, sauna, boxing-ring |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |

## Light Grid

Everything is drawn in glowing lines on black. It has an arena, a portal, a data centre, a waterfall of signs, a phone box as the way out, and a dojo. Its palette `code` turns all of it green, and the sky picture `rain` drops columns of signs.

![A walled town in Light Grid, with one building open.](shots/light-grid.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Light Grid adds to the standard ones, each under its type.](shots/light-grid-places.webp)

With the palette `code`, on the World map page:

![Light Grid in green in the Code Rain theme.](shots/light-grid-code.webp)

Palettes: `night` (Night), `code` (Green code).

Pictures for a sky effect: `rain`, `streak`.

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
| `void` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `club` | inn, tavern, bar, pub, hotel, club, kitchen |
| `hall` | hall, palace, manor, government |
| `archive` | library, archive, study, school, laboratory, lab, server |
| `core` | temple, church, shrine, chapel, core |
| `works` | factory, warehouse, industry, industrial |
| `smithy` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `guard` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `fort` | castle, fort, fortress, keep, stronghold, base |
| `beacon` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `court` | arena, stadium, sports-ground, colosseum |
| `gateway` | portal, teleporter, gateway, login |
| `generator` | power-station, power-plant, generator, reactor |
| `serverfarm` | data-centre, server-farm, server-room, records |
| `datafall` | waterfall, falls, data-stream |
| `callbox` | phone-box, call-box, exit-point |
| `railhalt` | station, train-station, monorail, terminus |
| `launchpad` | spaceport, airport, launch-pad, hangar |
| `repairs` | hospital, clinic, infirmary, healer |
| `codegarden` | greenhouse, botanical-garden, conservatory |
| `uplink` | antenna, radio-station, observatory, relay |
| `strongroom` | bank, vault, treasury |
| `dojo` | dojo, training-ground, training-room, gym |
| `glitch` | scrapyard, junkyard, glitch, wreckage, crash-site |
| `simulator` | theatre, cinema, simulator, holodeck |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`light-grid-indoors`):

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
| `workshop` | smithy, forge, blacksmith, workshop, garage, parking, hangar, armourer |
| `barracks` | barracks, guard, guardhouse, armoury, armory, police, security |
| `prison` | prison, cell, jail, dungeon, brig |
| `temple` | temple, church, chapel, shrine, sanctum |
| `cellar` | cellar, basement, storage, warehouse, cargo, cargo-hold, stockroom |
| `vault` | vault, bank, treasury |
| `throne` | castle, throne, throne-room, palace, council |
| `engine` | factory, works, engine, engineering, machine, power, reactor, mill |
| `glasshouse` | conservatory, greenhouse, hydroponics, courtyard, flowers |
| `gallery` | museum, exhibit, gallery, monument, statue |
| `stable` | stable, stables, barn, farm, hangar-bay |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs, tower |
| `steps-down` | stairs-down, downstairs |
| `lift` | lift, elevator, turbolift |
| `nexus` | control, control-room, bridge, command, headquarters, lair, hideout, nexus, arcade |
| `arena` | arena, court, training-ground |
| `gateway` | portal, portal-room, gateway, login, teleporter |
| `dojo` | dojo, training-room, gym |
| `servers` | server, server-room, mainframe, data-centre |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |

## Midnight City

A pixel city of stone towers, a clock tower, a casino and bare trees. It has an asylum, a tower that shines a signal into the sky, a chemical works, a closed fairground and an all-night cafe. It is late evening here by day too. Its palette `poster` leaves only black, white, grey and red.

![A walled town in Midnight City, with one building open.](shots/midnight-city.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Midnight City adds to the standard ones, each under its type.](shots/midnight-city-places.webp)

At night:

![Midnight City at night.](shots/midnight-city-night.webp)

With the palette `poster`, on the World map page:

![Midnight City in black, white and red.](shots/midnight-city-poster.webp)

Palettes: `night` (After midnight), `poster` (Black, white and red).

Pictures for a sky effect: `blimp`, `crow`, `card`.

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
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `casino` | casino, club, nightclub |
| `inn` | inn, tavern, bar, pub, hotel, kitchen |
| `theatre` | theatre, theater, cinema, opera |
| `hall` | hall, palace, government, courthouse |
| `manor` | manor, mansion, estate |
| `museum` | library, archive, study, museum, laboratory, lab |
| `bank` | bank, vault, cellar |
| `precinct` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `cathedral` | temple, church, shrine, chapel, cathedral |
| `works` | factory, warehouse, industry, industrial |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `clock` | tower, spire, clock, clock tower |
| `fort` | castle, fort, fortress, keep, stronghold, base |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ferry |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, fountain |
| `asylum` | hospital, asylum, infirmary, healer, clinic |
| `oldfair` | fairground, funfair, amusement-park, carnival, circus |
| `subway` | subway, metro, underground-station |
| `terminus` | station, train-station, terminus, airport, spaceport |
| `cafe` | cafe, restaurant, diner |
| `signal` | signal-tower, signal-lamp, police-roof, antenna |
| `schoolhouse` | school, academy, university, orphanage |
| `bathhouse` | bathhouse, baths, spa |
| `chemworks` | chemical-works, power-station, refinery, plant, reactor |
| `graves` | graveyard, cemetery, graves |
| `funhouse` | lair, hideout, funhouse |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`midnight-city-indoors`):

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
| `hideout` | lair, hideout, headquarters, control, bridge, command |
| `casino` | casino, games, arcade |
| `detective` | detective-office, detective, investigation, evidence-room |
| `court` | courtroom, courthouse, tribunal |
| `platform` | platform, subway, metro, station |
| `cafe` | cafe, diner, coffee-shop |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |

## Sixteen Colours

A fairy-tale land in the sixteen colours of early home computers, with a dragon's lair, a beanstalk, a gingerbread house, a sphinx and a crashed starship. Three more palettes show it on older screens: four colours, amber and green.

![A walled town in Sixteen Colours, with one building open.](shots/sixteen-colours.webp)

Places outdoors, on the left, and rooms indoors, on the right:

![The places and rooms that Sixteen Colours adds to the standard ones, each under its type.](shots/sixteen-colours-places.webp)

At night:

![Sixteen Colours at night.](shots/sixteen-colours-night.webp)

Palettes: `night` (Night), `four` (Four colours), `amber` (Amber screen), `green` (Green screen).

Pictures for a sky effect: `gull`, `wyrm`.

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
| `town` | city, town, downtown, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential |
| `shops` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel, kitchen |
| `smithy` | smithy, forge, blacksmith, workshop |
| `stable` | stable, stables, barn, ranch |
| `mill` | windmill, mill |
| `church` | temple, church, shrine, chapel |
| `library` | library, archive, study, school |
| `barracks` | barracks, guard, garrison |
| `prison` | prison, jail, cell |
| `palace` | hall, palace, manor, government |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `wizard` | tower, spire, wizard tower, laboratory |
| `hut` | witch hut, hut, swamp hut |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `ship` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `circle` | stone circle, standing stones, monument, statue |
| `well` | well, fountain |
| `ring` | mushrooms, fairy ring |
| `sign` | crossroads, signpost |
| `dragonlair` | dragon-lair, lair, dragon, monster-lair |
| `beanstalk` | beanstalk, giant-castle, skyway |
| `gingerbread` | gingerbread-house, sweetshop, witch-house |
| `wagons` | caravan, wagons, travellers |
| `camp` | camp, campsite, tents |
| `sphinx` | sphinx, desert-temple, pyramid |
| `treehouse` | treehouse, tree-village, outpost |
| `cascade` | waterfall, falls |
| `starwreck` | crash-site, starship, spaceport, wreck |
| `graves` | graveyard, cemetery, graves |
| `playhouse` | theatre, playhouse, fairground, circus |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Indoors (`sixteen-colours-indoors`):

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
| `lair` | lair, cavern-room, hideout, crypt |
| `hoard` | dragon-lair, dragon, hoard, den |
| `witch` | witch, witch-kitchen, potion-room, alchemy, alchemist |
| `wizard` | wizard, tower-room, magic, observatory |
| `starship` | starship, bridge, cockpit, control-room |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone |
