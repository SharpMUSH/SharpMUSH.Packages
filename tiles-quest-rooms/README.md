![Quest Rooms logo](logo.webp)

# Quest Rooms

Eight pixel tile sets for maps of the inside of buildings. Each one is the companion of a set in [Quest Tiles](../tiles-quest/), and any map can use any of them.

| Set | Goes with |
|---|---|
| [House of Glass](#house-of-glass) | [Glass Realm](../tiles-quest/#glass-realm) |
| [Crystal Keep](#crystal-keep) | [Crystal Reach](../tiles-quest/#crystal-reach) |
| [Inked Floor Plan](#inked-floor-plan) | [Inked Map](../tiles-quest/#inked-map) |
| [Wyrm Hold](#wyrm-hold) | [Wyrm Cliffs](../tiles-quest/#wyrm-cliffs) |
| [Academy Halls](#academy-halls) | [Academy Grounds](../tiles-quest/#academy-grounds) |
| [Ashen Halls](#ashen-halls) | [Ashen Ruins](../tiles-quest/#ashen-ruins) |
| [Banner Keep](#banner-keep) | [Banner Realm](../tiles-quest/#banner-realm) |
| [Current Works](#current-works) | [Green Current](../tiles-quest/#green-current) |

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch Keep=tiles-quest-rooms/banner-keep
```

On a map made of rooms and exits, each room gets a floor and furniture for its use, and each exit a doorway. Name the use on the room:

```
&ENVIRONMENT here=library
```

Rooms side by side that have the same use and are joined by an exit become one large room: two libraries make one long library. Bedrooms, shops, inns and prisons stay apart. A room with no use named is a plain floor, with a lamp here and there.

Every set draws the same common rooms, among them `kitchen`, `bedroom`, `bath`, `library`, `study`, `shop`, `inn`, `smithy`, `temple`, `throne`, `dining`, `stairs`, `barracks`, `prison`, `crypt`, `laboratory` and `stable`. Each has a few of its own as well, and the tables below list them all.

In all sets but Wyrm Hold, the building has windows and stands on open ground. A room with the terrain `outside` gets a path to a front door when an exit joins it to a room north of it. Wyrm Hold is underground, with rock on every side.

On a painted map, `throne`, `dining` and `stairs` have a large picture, which appears where four places in a square have that type.

Every set has the palette `night`, in which windows, lamps and fires light up, and at least one more.

## House of Glass

Rooms with floors of stained glass, standing among the stars, with a nursery full of toys and a hall of mirrors. It goes with Glass Realm.

![Rooms with floors of stained glass, standing among the stars, with a nursery full of toys and a hall of mirrors.](shots/glass-house.webp)

Rooms of its own: `nursery`, `mirror`, `crystal`.

Palettes: Night, Rose dusk.

For a sky effect: Glass dust, Falling stars.

| Drawn as | Terrain types |
|---|---|
| `void` | void, stars, sky, space, outside, water, pool, clouds |
| `lawn` | garden, courtyard, park, grass |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `mirrors` | mirror, mirrors, gallery-of-mirrors, maze, labyrinth, dream |
| `toys` | nursery, toys, playroom, toy-shop |
| `gems` | crystal, crystals, cave, cavern |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Crystal Keep

White marble halls with blue floors, lit by crystals, with snow outside and a great crystal on a dais. It goes with Crystal Reach.

![White marble halls with blue floors, lit by crystals, with snow outside and a great crystal on a dais.](shots/crystal-keep.webp)

At night:

![The Crystal Keep at night, lit by its crystals.](shots/crystal-keep-night.webp)

Rooms of its own: `heart`, `council`, `water`.

Palettes: Night, Gold dawn.

For a sky effect: Motes of light.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `snow` | snow, garden, courtyard, field, outside, park, tundra |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `heart` | crystal, crystals, heart, sanctum, power, landmark |
| `council` | council, war-room, map-room, planetarium |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Inked Floor Plan

A plan of rooms on old paper, with walls cross-hatched in brown ink, a map room, a pit trap and a stone idol. It goes with Inked Map.

![A plan of rooms on old paper, with walls cross-hatched in brown ink, a map room, a pit trap and a stone idol.](shots/inked-plan.webp)

In the palette Engraved:

![The same plan in brown and cream.](shots/inked-plan-engraved.webp)

Rooms of its own: `map-room`, `trap`, `puzzle`.

Palettes: Night, Engraved.

For a sky effect: Gulls.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `field` | outside, garden, courtyard, field, grass, yard, park, paper |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `puzzle` | puzzle, riddle, ruins, dungeon-hall, challenge |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `map-table` | map-room, council, war-room, camp |
| `trap` | trap, pit, danger |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Wyrm Hold

Halls and homes cut into red rock, with a dragon in its lair, a nest of eggs, a harness store and a hot spring. It goes with Wyrm Cliffs.

![Halls and homes cut into red rock, with a dragon in its lair, a nest of eggs, a harness store and a hot spring.](shots/wyrm-hold.webp)

Rooms of its own: `dragon`, `nest`, `harness`, `hot-spring`, `lava`.

Palettes: Night, Sunset.

For a sky effect: Dust.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, hot-spring, springs, moat |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `harness` | harness, saddlery, tack, gear, riders |
| `lava` | lava, magma, volcano, forge-pit, fire |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `lair` | dragon, dragons, lair, den, roost, weyr, wyrm, wyvern, monster |
| `nest` | nest, nests, hatchery, eggs |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `wall` | wall, rock, mountain, stone, cliff |

## Academy Halls

The rooms of a school of magic: classrooms, common rooms, a laboratory, a summoning circle and candles that hang in the air. It goes with Academy Grounds.

![The rooms of a school of magic: classrooms, common rooms, a laboratory, a summoning circle and candles that hang in the air.](shots/academy-halls.webp)

Rooms of its own: `classroom`, `circle`, `laboratory`.

Palettes: Night, Autumn term.

For a sky effect: Stray magic, Owls.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `grass` | grass, garden, courtyard, quadrangle, yard, outside, park, lawn |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `classroom` | classroom, class, school, university, academy, lecture |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `circle` | circle, rune, runes, portal, summoning, magic |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Ashen Halls

Cold rooms with cracked floors, leaning shelves and broken pillars, spiders in the corners and a few fires still burning. It goes with Ashen Ruins.

![Cold rooms with cracked floors, leaning shelves and broken pillars, spiders in the corners and a few fires still burning.](shots/ashen-halls.webp)

At night:

![The Ashen Halls at night, with their fires burning.](shots/ashen-halls-night.webp)

Rooms of its own: `webs`, `rubble`, `crypt`.

Palettes: Night, Ember dusk.

For a sky effect: Ash.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `waste` | wasteland, garden, courtyard, field, yard, outside, waste, grass, park |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `rubble` | ruins, ruin, rubble, collapsed, tunnel, cave, cavern, sewer |
| `webs` | web, webs, spider, spiders, lair, den |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Banner Keep

The rooms of a castle: straw on the floor of the great hall, long tables, a council table with a map, stables and a mews for the hawks. It goes with Banner Realm.

![The rooms of a castle: straw on the floor of the great hall, long tables, a council table with a map, stables and a mews for the hawks.](shots/banner-keep.webp)

Rooms of its own: `council`, `mews`, `dining`.

Palettes: Night, Candlelight, Winter.

For a sky effect: Dust in the light, Crows.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `grass` | garden, courtyard, field, grass, yard, outside, park |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `mews` | mews, aviary, falconry |
| `council` | council, war-room, map-room |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Current Works

Steel decks and pipes, with a reactor of green light, a control room, a clinic, a lift and bunks. It goes with Green Current.

![Steel decks and pipes, with a reactor of green light, a control room, a clinic, a lift and bunks.](shots/current-works.webp)

At night:

![The Current Works at night, with green light in the tanks.](shots/current-works-night.webp)

Rooms of its own: `reactor`, `control`, `clinic`, `lift`, `spring`.

Palettes: Night, Amber smog.

For a sky effect: Green motes.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, canal, sewer, reservoir |
| `waste` | wasteland, yard, outside, waste, courtyard, field, grass, garden, park |
| `spring` | spring, springs, energy, current, lava, magma, crystal |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby |
| `hall` | hall, great-hall, palace, manor, government, gallery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, dormitory, home |
| `bath` | bath, bathroom, washroom |
| `cellar` | cellar, storeroom, storage, warehouse, basement |
| `prison` | prison, jail, cell, brig, dungeon |
| `library` | library, archive |
| `study` | study, office |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | workshop |
| `nave` | nave, chapel |
| `barracks` | barracks, guard, garrison, armoury, armory |
| `lounge` | parlour, parlor, lounge, sitting-room, common-room, drawing-room |
| `laboratory` | laboratory, alchemy, potions |
| `crypt` | crypt, tomb, catacomb, underground |
| `treasury` | vault, treasury, treasure, hoard |
| `stable` | stable, stables |
| `tower` | tower, observatory, spire |
| `conservatory` | conservatory, greenhouse, garden-room |
| `control` | control, control-room, bridge, operations, security, communications, computer |
| `clinic` | clinic, hospital, infirmary, medical, medbay, surgery |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `reactor` | reactor, engine, boiler, power, generator, factory, industrial, tank, plant |
| `lift` | lift, elevator, shaft |
| `door` | door, doorway, gate |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |
