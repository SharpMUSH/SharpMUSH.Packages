![Japan Tiles logo](logo.webp)

# Japan Tiles

Nine tile sets for World maps, from the myth and history of Japan: three countries, a town in each, and the rooms inside the houses. Six sets are pixel art. Ink Scroll, Willow Lanes and Paper Rooms are painted in black ink with a brush.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-japan/night-parade
```

The sets come at two sizes. Night Parade, Thousand Gates and Ink Scroll are for maps of a whole country, where a town is a few squares. Lantern Row, Shrine Town and Willow Lanes draw one town street by street, with a room of the game for each part of a street. Lantern Inn, Cedar Hall and Paper Rooms are the inside of its houses.

The sets of the land and of the streets draw the standard terrain types, such as `field`, `beach`, `city` and `tower`, so a map painted for another set can use them. Each also has types of its own, such as `spider-lilies`, `haunted-mansion` or `lantern-path`. For a standard type that one lacks, it draws the nearest it has.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=shrine
```

With a set of streets, rooms such as a kitchen or a hallway that lead into each other are drawn as one house. The house has a roof, which lifts for the players who walk in, and the rooms under it use the set of the rooms inside.

An exit can be a narrow alley or a wide avenue instead of a road:

```
&ENVIRONMENT north=alley
```

To put a wall round a town, give the room at its gate the landmark `gatehouse`. On a painted map, draw the wall with the terrain `wall` and its gates with `gatehouse`. A wall can run straight or at a slant, and where it crosses a river it gets a water gate; paint the river after the wall.

Where an exit leads up or down to a room on another level, every set draws stairs that go that way, also in the streets and in cellars.

In the 2.5D and 3D views, the buildings and most of the furniture are solid, so you can turn the map and see them from the side and from behind. Trees, lamps and small pieces are flat pictures that always face you.

A set of the rooms inside draws walls round the rooms, doors where the exits lead through them, and a little furniture for each kind of room, with open floor for people. Working rooms such as `forge`, `stable` and `prison` have pieces of their own too. Name the kind as the room's terrain, or choose a ground of the set:

```
&ENVIRONMENT here=kitchen
&MAP`TILE here=bath
```

Each set has the palette `night`, in which windows, lamps and fires light up. To add one of a set's sky effects, name it on the map:

```
&MAP`EFFECT`SKY Westmarch={"kind":"sky","sprite":"wisps"}
```

## Night Parade

A dark country of spirits. Blue flames float over the graves, red spider lilies grow in the fields, and a black castle stands above a crooked town. Its places include a haunted mansion, a tunnel through the mountain, a tree hung with lanterns and a bathhouse.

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
| `keep` | dark-keep, castle, palace, fortress, fort, keep, stronghold, base, hall, manor, town-hall, government |
| `shrine` | shrine, temple, church, monastery, chapel, theatre, hospital |
| `gate` | gate, arch, torii |
| `inn` | inn, tavern, pub, hotel, teahouse, bar, station, restaurant |
| `bath` | bathhouse, bath, hot-spring |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, school, academy, office, museum |
| `barracks` | barracks, guard, garrison, arena, police |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `tower` | tower, pagoda, spire, lighthouse |
| `ghost-ship` | ghost-ship, ship, harbour, port, dock, docks, pier |
| `raft` | boat, boats, raft |
| `well` | well, old-well, wishing-well, fountain |
| `mansion` | haunted-mansion, haunted-house, mansion, abandoned-house |
| `crooked` | crooked-tree, old-tree, lantern-tree |
| `tunnel` | tunnel, cave, cavern, mine, underground |
| `stairs` | lantern-stairs, steps, stairs, stairway |
| `snow` | snow, ice, tundra, snowfield |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Lantern Row

A town in the dark country, street by street: old wooden houses with lit paper windows, lanterns on poles, a bathhouse, a night market and the haunted mansion at the end of the lane.

![Streets of dark wooden houses with tiled roofs, red lanterns, a shrine and a garden with a pond.](shots/lantern-row.webp)

At night:

![The same streets at night, with lit windows and lanterns.](shots/lantern-row-night.webp)

Palettes: Night (`night`), Red moon (`red-moon`).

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
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | street, plaza, square, paving, city |
| `yard` | yard, alley-corner, backyard |
| `home` | home, house, houses, cottage, residential, apartments, town, village, settlement, hamlet, building |
| `inn` | inn, tavern, bar, pub, hotel, teahouse, station, restaurant |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, school, academy, office, museum |
| `barracks` | barracks, guard, garrison, arena, police |
| `stable` | stable, stables |
| `prison` | prison, jail, brig |
| `keep` | castle, dark-keep, fort, fortress, stronghold, keep, palace, manor, government, base, hall, town-hall |
| `shrine` | temple, shrine, church, chapel, monastery, theatre, hospital |
| `gate` | gate, arch, torii |
| `tower` | tower, pagoda, spire, lighthouse |
| `bath` | bathhouse, hot-spring, bath |
| `mansion` | haunted-mansion, haunted-house, mansion, abandoned-house |
| `well` | well, old-well, fountain, wishing-well |
| `crooked` | crooked-tree, old-tree, lantern-tree |
| `tunnel` | tunnel, cave, cavern, mine, underground, catacomb, dungeon, sewer |
| `stairs` | lantern-stairs, steps, stairs, stairway |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `ruins` | ruins, ruin, rubble, ruined-temple |
| `statues` | statues, statue, monument, roadside-shrine |
| `stall` | market, marketplace, bazaar, festival, night-market, fair |
| `flames` | spirit-flames, ghosts, spirits, haunted, wisps |
| `ghost-ship` | ghost-ship, ship, harbour, harbor, port, dock, docks, pier |
| `raft` | boat, boats, raft |
| `marsh` | swamp, marsh, bog, mire, fen |
| `lilies` | spider-lilies, red-lilies |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `bamboo` | bamboo, jungle, rainforest |
| `patch` | allotment, kitchen-garden, backyard-garden, garden |
| `lamps` | lamp, lantern, streetlamp |
| `snow` | snow, ice, tundra, snowfield |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Lantern Inn

An old inn at night, of dark timber, with lanterns that burn blue. It has an iron bath over a fire, beds under white nets, a shadow theatre, a night market and a haunted room. Only this set has a `candle-circle`, a `well`, a `doll-room`, a `mask-room`, a `shoe-room` and a `clock-room`.

![The dark rooms of an inn, with an iron bath, a shadow theatre, market stalls and a haunted room.](shots/lantern-inn.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, side-door |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom, home, house, apartment |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage, warehouse, mill, factory, garage, healer, apothecary |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office, school, classroom |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters, ward, hospital |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast, inn, restaurant, tavern, bar, pub |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `theatre` | stage, theatre, theater, playhouse, opera |
| `night-market` | night-market, market, shop, store, bazaar, festival |
| `haunted` | haunted-room, attic, abandoned-room, ghost-room |
| `candle-ring` | story-room, candle-circle, seance |
| `indoor-well` | well, well-room, haunted-well |
| `dolls` | doll-room, dolls, toy-room |
| `shoes` | cloakroom, shoe-room, changing-room |
| `clock` | clock-room, clock |
| `masks` | mask-room, masks, dressing-room |
| `smith` | forge, smithy, blacksmith, workshop |
| `horse-stall` | stable, stables, horse-stall |
| `cell` | prison, cell, jail, dungeon |
| `swords` | armoury, armory, guardroom, barracks |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Thousand Gates

A shrine mountain in autumn. Rows of red gates climb between maples to the great shrine, past hot springs, a waterfall, tea fields and a garden of raked gravel, and one gate stands in the sea. Each place painted `gates` has one gate; paint `steps` between them to set the gates further apart.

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
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave, cavern, underground |
| `paving` | street, plaza, square, paving, city |
| `steps` | steps, stairs, stairway |
| `lantern-path` | lantern-path, lanterns |
| `gates` | gates, gate-path, thousand-gates |
| `gate` | gate, big-gate, arch, torii |
| `stone-gate` | stone-gate, small-gate |
| `foxes` | fox-statues, statue, statues |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar, festival |
| `great` | great-shrine, castle, palace, fortress, keep, fort, stronghold, base |
| `sacred` | sacred-tree, monument |
| `shrine` | shrine, temple, church, hall, chapel, town-hall, theatre |
| `temple` | monastery, prayer-hall, manor, government, hospital, office, academy |
| `pagoda` | pagoda, spire, lighthouse |
| `drum` | tower, drum-tower, bell-tower |
| `inn` | inn, tavern, pub, hotel, bathhouse, bar, station, restaurant |
| `teahouse` | teahouse, tea-house, cafe |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop |
| `store` | storehouse, library, archive, study, warehouse, granary, stable, stables, museum |
| `dojo` | dojo, barracks, guard, garrison, school, police, prison, arena, jail |
| `boat` | boat, boats, ship, harbour, port, dock, docks, pier, harbor |
| `cascade` | waterfall, cascade, falls |
| `sea-gate` | sea-gate, floating-gate, water-gate |
| `basin` | purification-fountain, fountain, washing-basin, well |
| `wishes` | prayer-boards, wishing-boards, plaques |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `ruins` | ruins, ruin, rubble |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Shrine Town

The town at the foot of the shrine mountain, street by street: cedar houses, stone lanterns, tea houses, a dojo, a hot spring, and the great shrine with its fox statues and its prayer boards.

![Streets of cedar houses among red maples, with stone lanterns and a shrine.](shots/shrine-town.webp)

At night:

![The same streets at night, with stone lanterns and windows lit.](shots/shrine-town-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Maple leaves (`leaves`), Fireflies (`fireflies`).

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
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | street, plaza, square, paving, city |
| `yard` | yard, alley-corner, backyard |
| `home` | home, house, houses, cottage, residential, apartments, town, village, settlement, hamlet, building |
| `inn` | inn, tavern, bar, pub, hotel, bathhouse, station, bath, restaurant |
| `teahouse` | teahouse, tea-house, cafe |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, office, museum, academy |
| `dojo` | dojo, barracks, guard, garrison, prison, jail, arena, police, school |
| `stable` | stable, stables |
| `great` | great-shrine, hall, town-hall, palace, manor, government, castle, fort, fortress, keep, stronghold, base |
| `shrine` | temple, shrine, church, chapel, monastery, theatre, hospital, prayer-hall |
| `pagoda` | pagoda, spire |
| `gate` | gate, big-gate, arch, torii, stone-gate, small-gate |
| `drum` | tower, drum-tower, bell-tower, lighthouse |
| `store` | storehouse, warehouse, granary |
| `basin` | purification-fountain, fountain, washing-basin, well |
| `wishes` | prayer-boards, wishing-boards, plaques |
| `cascade` | waterfall, cascade, falls, cave, cavern, underground |
| `sea-gate` | sea-gate, floating-gate, water-gate |
| `sacred` | sacred-tree, giant-tree, old-tree |
| `foxes` | fox-statues, statue, statues, monument |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `steps` | steps, stairs, stairway |
| `gates` | gates, gate-path, thousand-gates |
| `gravel` | rock-garden, raked-gravel |
| `spring` | hot-spring, onsen, spring |
| `market` | market, marketplace, bazaar, festival |
| `boat` | boat, boats, ship, harbour, harbor, port, dock, docks, pier |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `tea` | tea, tea-field |
| `bamboo` | bamboo, jungle, rainforest |
| `patch` | allotment, kitchen-garden, backyard-garden, garden |
| `lamps` | lamp, lantern, streetlamp, lanterns, lantern-path |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `ruins` | ruins, ruin, rubble |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Cedar Hall

A shrine and its guest house in cedar wood, with red doorways, paper screens and straw mats. It has an altar under a thick straw rope, a stage for dances, a treasury, a practice hall and an indoor hot spring. Only this set has a `portable-shrine`, a `bell-rope`, `fortunes`, `wishes`, a `sake-store` and a `drum-room`.

![Rooms off a wooden hall: an altar under a straw rope, a stage, a kitchen, a hot spring and a practice hall.](shots/cedar-hall.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, side-door |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom, home, house, apartment |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage, warehouse, mill, factory, garage, healer, apothecary |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office, school, classroom |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters, ward, hospital |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast, inn, restaurant, tavern, bar, pub |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `theatre` | stage, theatre, theater, playhouse, dance-stage |
| `treasury` | treasury, treasure-hall, treasure-room, museum |
| `dojo` | dojo, training-hall, armoury, armory, barracks |
| `hot-spring` | hot-spring, onsen, spring-bath, spa |
| `carried-shrine` | portable-shrine, festival-store, procession-store |
| `bell-rope` | offering-hall, prayer-hall, bell-rope |
| `fortunes` | fortune-room, fortunes, oracle, shop, store, market |
| `wish-boards` | wishing-room, wishes, votive-hall |
| `sake-casks` | sake-store, brewery, offering-casks |
| `flame-drum` | drum-room, music-room, sacred-dance |
| `shrine-smith` | forge, smithy, blacksmith, workshop |
| `white-horse` | stable, stables, sacred-stable |
| `lock-up` | prison, cell, jail, dungeon |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Ink Scroll

Mountains, rivers and temples in black ink on pale paper, with red for gates, maples and seals. Among its places are a great waterfall, pillars of stone, a village on stilts and a round bridge.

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
| `rock` | mountain, mountains, peak, rock, stone, cave, cavern, underground |
| `cliffs` | cliff, cliffs, plateau, mesa |
| `great-peak` | great-peak, sacred-mountain, monument |
| `paving` | city, street, plaza, square, paving |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar, festival |
| `temple` | temple, shrine, church, monastery, chapel, hospital |
| `cliff-temple` | cliff-temple, hermitage, mountain-temple |
| `pagoda` | tower, pagoda, spire, lighthouse |
| `pavilion` | pavilion, teahouse, gazebo, theatre, tea-house, cafe, poets-pavilion |
| `gate` | gate, arch, torii |
| `castle` | castle, palace, fortress, fort, keep, stronghold, base |
| `inn` | inn, tavern, pub, hotel, bar, bathhouse, station, restaurant |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, school, academy, office, museum |
| `barracks` | barracks, guard, garrison, hall, manor, town-hall, government, dojo, arena, police |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `statue` | statue, statues |
| `boat` | boat, boats, ship, fishing |
| `dock` | harbour, port, dock, docks, pier, harbor |
| `cascade` | waterfall, cascade, falls |
| `pillars` | stone-pillars, pillars, rock-spires |
| `stilts` | stilt-village, fishing-village, fishing-huts |
| `moon-bridge` | moon-bridge, arched-bridge |
| `snow` | snow, ice, tundra, snowfield |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Willow Lanes

A river town painted in ink, street by street: white walls under grey tiles, red doors, willows, stone lanterns and a garden with a pond.

![Pale streets between ink houses with grey roofs and red doors, with willows and pines.](shots/willow-lanes.webp)

At night:

![The same streets by moonlight, with lit windows.](shots/willow-lanes-night.webp)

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
| `tea` | tea, tea-field |
| `rock` | mountain, mountains, peak, rock, stone, great-peak, sacred-mountain |
| `cliffs` | cliff, cliffs, plateau, mesa, pillars, stone-pillars, rock-spires |
| `paving` | city, street, plaza, square, paving |
| `home` | home, house, houses, cottage, residential, apartments, town, village, settlement, hamlet, building |
| `inn` | inn, tavern, bar, pub, hotel, bathhouse, station, restaurant |
| `shop` | shop, store, shops, healer, apothecary |
| `teahouse` | teahouse, tea-house, cafe |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, school, academy, office, museum |
| `barracks` | barracks, guard, garrison, dojo, arena, police |
| `stable` | stable, stables |
| `prison` | prison, jail, brig |
| `temple` | temple, shrine, church, chapel, monastery, hospital |
| `pagoda` | pagoda, tower, spire, lighthouse |
| `castle` | castle, palace, fortress, fort, keep, stronghold, manor, government, base, hall, town-hall |
| `pavilion` | pavilion, gazebo, poets-pavilion, theatre |
| `gate` | gate, arch, torii |
| `stall` | market, marketplace, bazaar, festival |
| `statue` | statue, statues, monument, fountain |
| `graves` | graveyard, cemetery, grave, crypt, tomb |
| `ruins` | ruins, ruin, rubble |
| `cliff-temple` | cliff-temple, hermitage, mountain-temple |
| `cascade` | waterfall, cascade, falls, cave, cavern, underground |
| `moon-bridge` | moon-bridge, arched-bridge |
| `stilts` | stilt-village, fishing-village, fishing-huts |
| `dock` | dock, docks, harbour, harbor, port, pier |
| `boat` | boat, boats, ship, fishing |
| `scholars` | scholar-stones, rock-garden |
| `yard` | yard, alley-corner, backyard |
| `patch` | garden, allotment, kitchen-garden, backyard-garden |
| `lamps` | lamp, lantern, streetlamp |
| `snow` | snow, ice, tundra, snowfield |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Paper Rooms

A scholar's house painted in black ink on pale paper, with red for cushions, seals and umbrellas. The study has brushes and half-finished paintings, and there is a music room and a hall for meditation. Only this set has a `brush-room`, a `bonsai-room`, a `sand-tray`, a `drying-room`, a `print-room` and a `stone-basin`.

![Rooms painted in ink: a study, bookshelves, a music room, a shrine and a hall for meditation.](shots/paper-rooms.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, side-door |
| `mats` | mats, tatami, matting |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom, home, house, apartment |
| `stone` | flagstones, stone-floor |
| `stores` | cellar, vault, basement, storeroom, storage, warehouse, mill, factory, garage, healer, apothecary |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `study` | study, office, studio, painting-room, school, classroom |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters, ward, hospital |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `altar` | shrine, temple, chapel, altar, sanctuary |
| `dining` | dining, dining-room, ballroom, banquet, feast, inn, restaurant, tavern, bar, pub |
| `alcove` | alcove, tokonoma |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `music` | music-room, music, theatre, theater, stage |
| `meditation` | meditation-hall, meditation, monastery, dojo, training-hall |
| `great-brush` | calligraphy-hall, calligraphy, brush-room |
| `bonsai` | bonsai-room, bonsai, sunroom, greenhouse |
| `sand-tray` | sand-tray, contemplation, zen-room |
| `drying-sheets` | drying-room, paper-store, paper-mill, shop, store, market |
| `woodblocks` | print-room, print-shop, workshop |
| `stone-basin` | wash-place, stone-basin, spring-room |
| `little-forge` | forge, smithy, blacksmith |
| `bamboo-stall` | stable, stables, horse-stall |
| `bamboo-cell` | prison, cell, jail, dungeon |
| `bows` | armoury, armory, barracks, bow-room, guardroom |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.
