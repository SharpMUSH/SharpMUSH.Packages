![Quest Tiles logo](logo.webp)

# Quest Tiles

Eight pixel tile sets for World maps of fantasy games. Each one goes with a theme of the portal, and any map can use any of them.

| Set | Portal themes it goes with |
|---|---|
| [Glass Realm](#glass-realm) | Heart Realm |
| [Crystal Reach](#crystal-reach) | Crystal Epic |
| [Inked Map](#inked-map) | Adventurer's Handbook, Trailblazer |
| [Wyrm Cliffs](#wyrm-cliffs) | Dragonrider |
| [Academy Grounds](#academy-grounds) | Arcane Academy |
| [Ashen Ruins](#ashen-ruins) | Ashen |
| [Banner Realm](#banner-realm) | Chronicle, Chronicle by Candlelight |
| [Green Current](#green-current) | Materia Epic |

Heart Realm, Crystal Epic, Adventurer's Handbook, Trailblazer, Dragonrider, Arcane Academy and Ashen come with SharpMUSH. [Chronicle](../theme-chronicle/) and [Materia Epic](../theme-materia-epic/) are packages.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-quest/banner-realm
```

Every set draws the standard terrain types, such as `field`, `forest`, `city` and `inn`, so land painted for one can be drawn in another. A few types belong to one set, such as `sleeping-dragon` or `compass`; the tables below list them all.

A castle, a town and each set's own landmark have a large picture, which appears where four places in a square have that type. One place alone gets a small picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

An exit up or down is drawn as stairs beside its room.

Places painted as `wall` join into a town wall with towers. It can run at an angle, a road through it draws a gate, and a river painted over it draws a water gate. A road more than two places wide, or a river more than three, leaves a gap.

In the 3D view, inns, shops, temples and most other buildings are solid, so they have sides and a back when the map is turned. Most castles and some houses are flat and always face the player.

Each set has a companion for the rooms inside its buildings, in the package [Quest Rooms](../tiles-quest-rooms/).

Every set has the palette `night`, in which windows, lamps and fires light up, and at least one more.

## Glass Realm

Lands of stained glass adrift among the stars, with crooked houses, a carousel, a clock tower and a rose window that stands by itself.

![Lands of stained glass adrift among the stars, with crooked houses, a carousel, a clock tower and a rose window that stands by itself.](shots/glass-realm.webp)

At night:

![The Glass Realm at night, with its rose window lit.](shots/glass-realm-night.webp)

Palettes: Night, Rose dusk.

For a sky effect: Glass dust, Falling stars.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal, sky, void, space, stars, cloud, clouds |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste, lava, volcano |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `fountain` | fountain, well |
| `lamps` | lamp, lamps |
| `statue` | statue, monument, window, mirror |
| `crystal` | crystal, crystals, glass, shards |
| `rose-window` | rose-window, landmark, gate, portal |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships, airship |
| `carousel` | carousel, funfair, fairground, carnival, circus |
| `clock-tower` | clock-tower, clock, clocktower |
| `sky-stair` | sky-stair, stairs, stairway, staircase |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, amphitheatre, arena, stage |
| `graveyard` | graveyard, cemetery, graves |
| `mill` | mill, windmill, watermill |
| `warehouse` | warehouse, storehouse, granary |
| `camp` | camp, tents, campfire, encampment |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Crystal Reach

Cold blue country under a midnight sky: white towns with blue roofs, an airship at its dock, and crystals taller than the houses.

![Cold blue country under a midnight sky: white towns with blue roofs, an airship at its dock, and crystals taller than the houses.](shots/crystal-reach.webp)

Palettes: Night, Gold dawn.

For a sky effect: White birds, Motes of light.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `crystal` | crystal, crystals, gems, shards |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `fountain` | fountain, well |
| `statue` | statue, monument |
| `lamps` | lamp, lamps |
| `great-crystal` | great-crystal, landmark, wonder, beacon |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships |
| `skyport` | skyport, airship, airships, airfield, airport |
| `arena` | arena, colosseum, coliseum, amphitheatre, battle-arena |
| `wayshrine` | wayshrine, altar, sanctum, sacred-ground |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, stage |
| `graveyard` | graveyard, cemetery, graves |
| `mill` | mill, windmill, watermill |
| `warehouse` | warehouse, storehouse, granary |
| `camp` | camp, tents, campfire, encampment |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Inked Map

A chart on old paper, drawn in brown ink and touched with watercolour, with a compass rose, a dungeon mouth, a wizard's tower and a sea serpent.

![A chart on old paper, drawn in brown ink and touched with watercolour, with a compass rose, a dungeon mouth, a wizard's tower and a sea serpent.](shots/inked-map.webp)

In the palette Engraved:

![The same map in brown and cream.](shots/inked-map-engraved.webp)

Palettes: Night, Engraved.

For a sky effect: Gulls.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables, warehouse, storehouse, granary, barn |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `well` | well, fountain |
| `statue` | statue, monument |
| `lamps` | lamp, lamps |
| `signpost` | signpost, crossroads, sign, waypoint |
| `camp` | camp, tents, encampment, campfire |
| `compass` | compass, landmark, crossway |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships |
| `serpent` | serpent, sea-monster, monster, maelstrom |
| `delve` | dungeon-gate, delve, dungeon-entrance, undercroft |
| `wizard-tower` | wizard-tower, mage-tower, wizard, mage, sorcerer |
| `lair` | lair, hoard, den, monster-den, treasure |
| `guildhall` | guildhall, guild, adventurers-guild, quest-board |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, amphitheatre, arena, stage |
| `graveyard` | graveyard, cemetery, graves |
| `mill` | mill, windmill, watermill |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Wyrm Cliffs

A dry country of terraces, with homes cut in the rock, a volcano, a hatching ground, and dragons asleep on the ledges.

![A dry country of terraces, with homes cut in the rock, a volcano, a hatching ground, and dragons asleep on the ledges.](shots/wyrm-cliffs.webp)

Palettes: Night, Sunset.

For a sky effect: Dragons, Dust.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `desert` | desert, dunes, sandy |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables, warehouse, storehouse, granary, barn |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `well` | well, fountain |
| `perch` | perch, dragon, statue, monument, ledge |
| `nest` | nest, eggs, hatchery, lair |
| `beacon` | beacon, signal, watchfire |
| `lamps` | lamp, lamps |
| `volcano` | volcano, lava, magma |
| `dragon` | sleeping-dragon, wyrm, drake, landmark |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships |
| `hatching-ground` | hatching-ground, amphitheatre, arena, hatching-sands |
| `paddock` | paddock, herd, herds, livestock, ranch |
| `cliffhold` | cliffhold, cliff-dwellings, hold, eyrie, weyrs |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, stage |
| `graveyard` | graveyard, cemetery, graves |
| `mill` | mill, windmill, watermill |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Academy Grounds

A school of magic among old trees, with quadrangles, a glasshouse, an observatory, a playing field, a duelling ring and candles that float.

![A school of magic among old trees, with quadrangles, a glasshouse, an observatory, a playing field, a duelling ring and candles that float.](shots/academy-grounds.webp)

Palettes: Night, Autumn term.

For a sky effect: Owls, Stray magic.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building, dormitory |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables, warehouse, storehouse, granary, barn |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `fountain` | fountain, well |
| `statue` | statue, monument |
| `lamps` | lamp, lamps |
| `candles` | candles, candle, lights |
| `circle` | circle, rune, runes, portal, summoning |
| `glasshouse` | glasshouse, greenhouse, conservatory |
| `herbs` | garden, gardens, herbs, apothecary, alchemist, potions |
| `observatory` | observatory, planetarium, astronomy |
| `castle` | academy, school, college, university, castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier, boathouse |
| `boat` | boat, boats, ship, ships |
| `duelling-ring` | duelling-ring, duel, arena, practice-ground, training |
| `playing-field` | playing-field, pitch, stadium, sports-ground, field-day |
| `menagerie` | menagerie, creatures, creature-pens, paddock, beasts |
| `clock-tower` | clock-tower, clock, clocktower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `theatre` | theatre, theater, amphitheatre, stage |
| `graveyard` | graveyard, cemetery, graves |
| `mill` | mill, windmill, watermill |
| `camp` | camp, tents, campfire, encampment |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Ashen Ruins

Grey land under falling ash: embers in the cracks of the ground, a roofless cathedral, a leaning belfry and a stone hand as tall as a house.

![Grey land under falling ash: embers in the cracks of the ground, a roofless cathedral, a leaning belfry and a stone hand as tall as a house.](shots/ashen-ruins.webp)

Palettes: Night, Ember dusk.

For a sky effect: Crows, Ash.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `lava` | lava, magma, volcano, embers, fire |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `well` | well, fountain |
| `lamps` | lamp, lamps, brazier, bonfire |
| `statue` | statue, monument |
| `graves` | graves, graveyard, cemetery, cairn, cairns |
| `cathedral` | cathedral, abbey, arch |
| `colossus` | colossus, giant, relic |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships |
| `belfry` | belfry, bell-tower, bell, campanile |
| `great-tree` | great-tree, hollow-tree, dead-tree, old-tree |
| `gibbet` | gibbet, gallows, cages, execution-ground |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, amphitheatre, arena, stage |
| `mill` | mill, windmill, watermill |
| `warehouse` | warehouse, storehouse, granary |
| `camp` | camp, tents, campfire, encampment |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Banner Realm

A land of castles: a keep on its hill, thatched villages, windmills, a tiltyard with tents around it and a ring of old stones.

![A land of castles: a keep on its hill, thatched villages, windmills, a tiltyard with tents around it and a ring of old stones.](shots/banner-realm.webp)

Palettes: Night, Candlelight, Winter.

For a sky effect: Crows, Snow.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble |
| `village` | village, settlement, hamlet |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `well` | well, fountain |
| `statue` | statue, monument |
| `lamps` | lamp, lamps, brazier |
| `circle` | circle, stones, standing-stones, dolmen, barrow |
| `camp` | camp, tents, encampment, tourney |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships |
| `tiltyard` | tiltyard, lists, tournament, joust, tourney-ground, arena |
| `windmill` | windmill, mill, granary, miller |
| `old-tree` | old-tree, great-tree, sacred-grove, grove |
| `watchtower` | watchtower, lookout, outpost, border-fort, beacon |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college |
| `theatre` | theatre, theater, amphitheatre, stage |
| `graveyard` | graveyard, cemetery, graves |
| `warehouse` | warehouse, storehouse |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Green Current

A dark city of iron towers over huts built from scrap, with a railway station, a playhouse, a helicopter pad and a great works that draws green light out of the cracked ground.

![A dark city of iron towers over huts built from scrap, with a railway station, a playhouse, a helicopter pad and a great works that draws green light out of the cracked ground.](shots/green-current.webp)

At night:

![The Green Current at night, with lit flats and glowing cracks in the ground.](shots/green-current-night.webp)

Palettes: Night, Amber smog.

For a sky effect: Green motes, Soot.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, swim, noswim, underwater, canal |
| `sand` | beach, sand, shore, coast, desert, dunes, sandy |
| `waste` | wasteland, badlands, barren, waste |
| `marsh` | swamp, marsh, mire, bog, fen |
| `snow` | tundra, snow |
| `ice` | ice, glacier |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture |
| `soil` | farmland, farm, crops, wheat, garden, gardens |
| `forest` | forest, woods, wood, lightforest, darkforest, thickforest, taiga, jungle, rainforest |
| `spring` | spring, springs, lava, magma, energy, current, crystal |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | city, street, square, plaza, paving |
| `cave` | cave, cavern, tunnel, mine, underground, catacomb, crypt, tomb, sewer, dungeon |
| `hills` | hills, hill, highland |
| `ruins` | ruins, ruin, rubble, scrap |
| `village` | village, settlement, hamlet, slum, slums |
| `home` | home, house, houses, cottage, residential, apartments, building |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `inn` | inn, tavern, bar, pub, hotel |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `hall` | hall, palace, manor, government, town-hall |
| `barracks` | barracks, guard, garrison |
| `tower` | tower, spire, lighthouse |
| `stable` | stable, stables |
| `prison` | prison, jail, cell, brig |
| `temple` | temple, church, shrine, chapel |
| `market` | market, marketplace, bazaar |
| `fountain` | fountain, well |
| `statue` | statue, monument |
| `lamps` | lamp, lamps |
| `tank` | tank, refinery, generator, power, laboratory, lab |
| `works` | works, factory, foundry, power-plant, landmark, industrial |
| `castle` | castle, fort, fortress, keep, stronghold, base, headquarters |
| `town` | town |
| `harbour` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ships, barge |
| `station` | station, platform, metro |
| `helipad` | helipad, airfield, airport, aircraft, landing-pad, skyport |
| `scrapyard` | scrapyard, junkyard, dump, salvage |
| `playhouse` | playhouse, theatre, theater, nightclub, casino, cinema |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland, scrub |
| `healer` | healer, hospital, infirmary, clinic |
| `school` | school, college, university |
| `warehouse` | warehouse, storehouse, depot |
| `police` | police, police-station, outpost |
| `restaurant` | restaurant, diner, cafe, noodle-bar |
| `graveyard` | graveyard, cemetery, graves |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard); `rail` (rail, railway, tracks, train, tram).
