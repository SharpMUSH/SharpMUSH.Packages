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

Every set draws the same common rooms, among them `kitchen`, `bedroom`, `bath`, `library`, `study`, `shop`, `inn`, `smithy`, `temple`, `throne`, `dining`, `stairs`, `barracks`, `prison`, `crypt`, `laboratory` and `stable`. Each set draws them with furniture of its own, and has rooms that no other set has. The tables below list them all.

An exit up or down is drawn as stairs in its room.

In all sets but Wyrm Hold, the building has windows and stands on open ground. A room with the terrain `outside` gets a path to a front door when an exit joins it to a room north of it. Wyrm Hold is underground, with rock on every side.

On a painted map, `throne`, `dining` and `stairs` have a large picture, which appears where four places in a square have that type.

Every set has the palette `night`, in which windows, lamps and fires light up, and at least one more.

## House of Glass

Rooms with floors of stained glass, standing among the stars, with a nursery, a clockwork room, a small theatre and a hall of mirrors. It goes with Glass Realm.

![Rooms with floors of stained glass, standing among the stars, with a nursery, a clockwork room, a small theatre and a hall of mirrors.](shots/glass-house.webp)

Rooms of its own: `nursery`, `mirror`, `crystal`, `clockwork`, `theatre`, `jars`, `card-castle`, `kaleidoscope`, `moon-swing`, `glassblower`, `snow-globe`.

Palettes: Night, Rose dusk.

For a sky effect: Glass dust, Falling stars.

| Drawn as | Terrain types |
|---|---|
| `void` | void, stars, sky, space, outside, water, pool, clouds |
| `lawn` | garden, courtyard, park, grass |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `clockwork` | clockwork, clock-room, clock-tower, clockmaker |
| `theatre` | theatre, theater, stage, puppets, playhouse |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `steps-down` | stairs-down, downstairs |
| `jars` | jars, fireflies, wishing-room |
| `cards` | cards, card-castle, games-room |
| `kaleidoscope` | kaleidoscope, looking-glass |
| `swing` | swing, moon-swing |
| `glassworks` | glassworks, glassblower, bottle-room |
| `snowglobe` | snow-globe, little-world |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Crystal Keep

White marble halls with blue floors, lit by crystals, with an airship cabin, a training hall and a great crystal on a dais. It goes with Crystal Reach.

![White marble halls with blue floors, lit by crystals, with an airship cabin, a training hall and a great crystal on a dais.](shots/crystal-keep.webp)

At night:

![The Crystal Keep at night, lit by its crystals.](shots/crystal-keep-night.webp)

Rooms of its own: `heart`, `council`, `airship`, `relics`, `training`, `organ`, `shipwright`, `frozen-fountain`, `moon-dial`, `sleeping-knight`, `robing-room`.

Palettes: Night, Gold dawn.

For a sky effect: Motes of light.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `snow` | snow, garden, courtyard, field, outside, park, tundra |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `cabin` | airship, cabin, ship, wheelhouse, helm, engine-room, engine, skyport |
| `relics` | relic, relics, relic-room, museum, artifact |
| `training` | arena, training, training-hall, dojo, practice |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `heart` | crystal, crystals, heart, sanctum, power, landmark |
| `council` | council, war-room, map-room, planetarium |
| `steps-down` | stairs-down, downstairs |
| `organ` | organ, music-room |
| `skyship` | model-ship, shipwright, chart-house |
| `icefountain` | fountain, frozen-fountain |
| `moondial` | moon-dial, moon-room, astrology |
| `sleeper` | slumber, sleeping-knight, ice-block |
| `robing` | robing-room, vestry, regalia |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Inked Floor Plan

A plan of rooms on old paper, with walls cross-hatched in brown ink, a guild hall, a map room, a pit trap and a monster in its den. It goes with Inked Map.

![A plan of rooms on old paper, with walls cross-hatched in brown ink, a guild hall, a map room, a pit trap and a monster in its den.](shots/inked-plan.webp)

In the palette Engraved:

![The same plan in brown and cream.](shots/inked-plan-engraved.webp)

Rooms of its own: `map-room`, `trap`, `puzzle`, `guild`, `lair`, `printer`, `campsite`, `hourglass`, `secret-door`, `caravan`, `gaming-table`.

Palettes: Night, Engraved.

For a sky effect: Gulls.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `field` | outside, garden, courtyard, field, grass, yard, park, paper |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `guild` | guildhall, guild, notice-board, quest-board |
| `den` | lair, den, monster, monsters |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `map-table` | map-room, council, war-room, camp |
| `trap` | trap, pit, danger |
| `steps-down` | stairs-down, downstairs |
| `press` | printing, press, printer, broadsheets |
| `bedroll` | campsite, rest, bedroll, night-watch |
| `hourglass` | hourglass, timer, sand-clock |
| `hidden` | secret-door, secret, hidden-passage |
| `handcart` | caravan, handcart, provisions, expedition |
| `gaming` | games, gaming-table, dice, cards |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Wyrm Hold

Halls and homes cut into red rock, with a dragon in its lair, a nest of eggs, a sickroom, a gathering hall and a hot spring. It goes with Wyrm Cliffs.

![Halls and homes cut into red rock, with a dragon in its lair, a nest of eggs, a sickroom, a gathering hall and a hot spring.](shots/wyrm-hold.webp)

Rooms of its own: `dragon`, `nest`, `harness`, `hot-spring`, `lava`, `healer`, `gathering`, `tannery`, `signal-horn`, `dragon-skull`, `feeding`, `glider`, `cave-paintings`.

Palettes: Night, Sunset.

For a sky effect: Dust.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, hot-spring, springs, moat |
| `grass` | grass, garden, courtyard, field, yard, outside, park, ledge |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `healer` | infirmary, healer, healers, clinic, hospital |
| `gather` | gathering, council, gathering-hall, war-room, meeting |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `lair` | dragon, dragons, lair, den, roost, weyr, wyrm, wyvern, monster |
| `nest` | nest, nests, hatchery, eggs |
| `steps-down` | stairs-down, downstairs |
| `tanning` | tannery, tanner, hides |
| `horn` | signal-horn, horn, alarm, watch |
| `greatskull` | dragon-skull, great-skull, trophy, trophies |
| `feeding` | feeding, feeding-room, larder, meat-store |
| `glider` | glider, wings, wing-store, flying |
| `paintings` | cave-paintings, painted-wall, story-stone |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Academy Halls

The rooms of a school of magic: classrooms, a duelling hall, a trophy room, an attic, a summoning circle and candles that hang in the air. It goes with Academy Grounds.

![The rooms of a school of magic: classrooms, a duelling hall, a trophy room, an attic, a summoning circle and candles that hang in the air.](shots/academy-halls.webp)

Rooms of its own: `classroom`, `circle`, `duelling-hall`, `trophy-room`, `attic`, `anatomy`, `spell-books`, `chess`, `post-room`, `weather-room`, `music-room`.

Palettes: Night, Autumn term.

For a sky effect: Stray magic, Owls.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `grass` | grass, garden, courtyard, quadrangle, yard, outside, park, lawn |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `duelling` | duelling-hall, duel, duelling-ring, training, practice, arena |
| `trophies` | trophy-room, trophies, portraits, gallery-of-portraits |
| `attic` | attic, loft, lost-property, storage-loft |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `circle` | circle, rune, runes, portal, summoning, magic |
| `steps-down` | stairs-down, downstairs |
| `skeleton` | anatomy, natural-history, skeleton |
| `flyingbooks` | spell-books, flying-books, restricted |
| `chess` | chess, games, games-room |
| `letters` | post-room, letters, messages, mail |
| `weather` | weather, storm-glass, weather-room |
| `cello` | music-room, music, choir, recital |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Ashen Halls

Cold rooms with cracked floors, leaning shelves and broken pillars, an ossuary, a bell chamber and a few fires still burning. It goes with Ashen Ruins.

![Cold rooms with cracked floors, leaning shelves and broken pillars, an ossuary, a bell chamber and a few fires still burning.](shots/ashen-halls.webp)

At night:

![The Ashen Halls at night, with their fires burning.](shots/ashen-halls-night.webp)

Rooms of its own: `webs`, `rubble`, `ossuary`, `belfry`, `cages`, `vigil`, `sealed-door`, `roots`, `colossus`, `last-stand`, `chandelier`.

Palettes: Night, Ember dusk.

For a sky effect: Ash.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `waste` | wasteland, garden, courtyard, field, yard, outside, waste, grass, park |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `ossuary` | ossuary, bones, bone-room, catacombs, charnel |
| `bells` | belfry, bell, bells, bell-tower |
| `cages` | cages, oubliette, dungeon-cages |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `steps-down` | stairs-down, downstairs |
| `vigil` | vigil, candles, remembrance |
| `sealed` | sealed-door, chained-door, sealed, vault-door |
| `roots` | roots, overgrown, rootbound |
| `colossus` | colossus, broken-statue, giant-hand |
| `laststand` | last-stand, battlefield, old-battle |
| `chandelier` | chandelier, fallen-chandelier, old-ballroom |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Banner Keep

The rooms of a castle: straw on the floor of the great hall, long tables, a brewhouse, a tourney pavilion, stables and a mews for the hawks. It goes with Banner Realm.

![The rooms of a castle: straw on the floor of the great hall, long tables, a brewhouse, a tourney pavilion, stables and a mews for the hawks.](shots/banner-keep.webp)

Rooms of its own: `council`, `mews`, `solar`, `brewhouse`, `pavilion`, `siege-store`, `mill`, `great-kitchen`, `scriptorium`, `heraldry`, `portcullis`.

Palettes: Night, Candlelight, Winter.

For a sky effect: Dust in the light, Crows.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, well, pond, moat, canal |
| `grass` | garden, courtyard, field, grass, yard, outside, park |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `solar` | solar, bower, weaving, loom, music-room |
| `brewhouse` | brewhouse, buttery, brewery, distillery |
| `pavilion` | pavilion, tent, camp, encampment |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `sickroom` | healer, infirmary, ward, hospital, clinic, medical |
| `stage` | stage, theatre, theater, playhouse, performance, music-hall |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `mews` | mews, aviary, falconry |
| `council` | council, war-room, map-room |
| `steps-down` | stairs-down, downstairs |
| `ballista` | siege-store, ballista, siege |
| `mill` | mill, millstone, flour, granary |
| `spit` | great-kitchen, roasting, spit, roast |
| `scriptorium` | scriptorium, scribe, copying-room, illumination |
| `heraldry` | heraldry, painter, shield-maker |
| `portcullis` | winch, portcullis, gatehouse, gate-room |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |

## Current Works

Steel decks and pipes, with a reactor of green light, a control room, a clinic, a train carriage, a club with a stage and a tank room. It goes with Green Current.

![Steel decks and pipes, with a reactor of green light, a control room, a clinic, a train carriage, a club with a stage and a tank room.](shots/current-works.webp)

At night:

![The Current Works at night, with green light in the tanks.](shots/current-works-night.webp)

Rooms of its own: `reactor`, `control`, `clinic`, `lift`, `spring`, `carriage`, `specimen`, `stage`, `vending`, `press-floor`, `radio-room`, `noodle-stall`, `checkpoint`, `valve-room`.

Palettes: Night, Amber smog.

For a sky effect: Green motes.

| Drawn as | Terrain types |
|---|---|
| `water` | water, pool, canal, sewer, reservoir |
| `waste` | wasteland, yard, outside, waste, courtyard, field, grass, garden, park |
| `spring` | spring, springs, energy, current, lava, magma, crystal |
| `floor` | inside, indoors, room, floor, corridor, passage, hallway, building, metal, lobby, side-door |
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
| `clinic` | clinic, healer, ward, hospital, infirmary, medical, medbay, surgery |
| `carriage` | train, carriage, metro, station, platform, railway |
| `specimen` | specimen, specimens, containment, experiment, research |
| `stage` | club, nightclub, stage, theatre, cabaret, casino |
| `schoolroom` | classroom, class, school, university, academy, lecture |
| `temple` | temple, church, shrine, altar |
| `forge` | smithy, forge, blacksmith |
| `hearth` | hearth, fireplace, smoking-room |
| `dining` | dining, dining-room, banquet, ballroom, feast |
| `throne` | throne, court, castle, fort, fortress, keep, stronghold, base |
| `stairs` | stairs, staircase, stairway |
| `reactor` | reactor, engine, boiler, power, generator, factory, industrial, tank, plant |
| `lift` | lift, elevator, shaft |
| `steps-down` | stairs-down, downstairs |
| `vending` | vending, vending-machine, break-room |
| `punchpress` | press-floor, punch-press, assembly, production |
| `radio` | radio, radio-room, broadcast |
| `noodles` | noodle-stall, street-food, food-stall |
| `checkpoint` | checkpoint, turnstile, security-gate |
| `valve` | valve, valve-room, main-valve, pumps |
| `door` | door, doorway, gate |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | wall, rock, mountain, stone, cliff |
