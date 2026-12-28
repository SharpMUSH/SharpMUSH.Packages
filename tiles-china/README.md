![China Tiles logo](logo.webp)

# China Tiles

Six pixel tile sets for World maps, from China's history: a palace city in peace and a river valley at war, each with a town and the rooms inside the houses.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-china/golden-eaves
```

The sets come at two sizes. Golden Eaves and Three Banners are for maps of a whole country, where a town is a few squares. Red Walls and Garrison Town draw one town street by street, with a room of the game for each part of a street. Inner Court and War Hall are the inside of its houses.

The sets of the land and of the streets draw the standard terrain types, such as `field`, `beach`, `city` and `tower`, so a map painted for another set can use them. Each also has types of its own, such as `lotus`, `tea` or `red-camp`. For a standard type that one lacks, it draws the nearest it has.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=temple
```

With a set of streets, rooms such as a kitchen or a hallway that lead into each other are drawn as one house. The house has a roof, which lifts for the players who walk in, and the rooms under it use the set of the rooms inside.

An exit can be a narrow alley or a wide avenue instead of a road:

```
&ENVIRONMENT north=alley
```

To put a wall round a town, give the room at its gate the landmark `gatehouse`. On a painted map, draw the wall with the terrain `wall` and its gates with `gatehouse`. A wall can run straight or at a slant, and where it crosses a river it gets a water gate; paint the river after the wall.

Where an exit leads up or down to a room on another level, every set draws stairs that go that way, also in the streets and in cellars.

In the 2.5D and 3D views, the buildings and most of the furniture are solid, so you can turn the map and see them from the side and from behind. Trees, lamps and small pieces are flat pictures that always face you.

A set of the rooms inside draws walls round the rooms, doors where the exits lead through them, and a little furniture for each kind of room, with open floor for people. Working rooms such as `forge`, `stable` and `apothecary` have pieces of their own too. Name the kind as the room's terrain, or choose a ground of the set:

```
&ENVIRONMENT here=throne-room
&MAP`TILE here=armoury
```

Each set has the palette `night`, in which windows, lamps and fires light up. To add one of a set's sky effects, name it on the map:

```
&MAP`EFFECT`SKY Westmarch={"kind":"sky","sprite":"lantern"}
```

## Golden Eaves

A palace city with red walls and gold roofs, white marble terraces, a round altar, lotus ponds and tea on the hills. It also has an opera stage, an observatory and an imperial tomb.

![A palace with a gold roof on white marble beside a canal, and a town with a round blue-roofed altar.](shots/golden-eaves.webp)

At night:

![The palace city at night, with lit windows and lanterns.](shots/golden-eaves-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Sky lanterns (`lantern`), Cranes (`crane`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `lotus` | pond, lotus, lilies |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `tea` | tea, tea-field, vineyard |
| `bamboo` | bamboo, jungle, rainforest |
| `village` | village, hamlet, settlement |
| `garden` | garden, park, moon-gate, scholars-garden |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave |
| `paving` | street, plaza, square, paving, city |
| `marble` | terrace, court, courtyard |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `hall` | hall, town-hall, manor, government |
| `palace` | palace, castle, fortress, keep, fort, stronghold, base, imperial-palace |
| `altar` | altar, monument, statue, statues, lions, prayer-hall |
| `temple` | temple, shrine, church, monastery, chapel, hospital |
| `pagoda` | tower, pagoda, spire, lighthouse |
| `arch` | gate, arch, memorial-arch |
| `gatehouse` | palace-gate |
| `inn` | inn, tavern, pub, hotel, teahouse, bar, tea-house, cafe, station, restaurant |
| `shop` | shop, store, shops, apothecary, herbalist, clinic, healer |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study, school, academy, office, museum |
| `barracks` | barracks, guard, garrison, arena, police |
| `drum` | drum-tower, bell-tower, clock |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `boat` | boat, boats, ship, harbour, port, dock, docks, pier, harbor |
| `stage` | opera-stage, theatre, theater, stage |
| `mausoleum` | imperial-tomb, tomb, grave, graveyard, cemetery, crypt |
| `star-tower` | observatory, star-tower |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `ruins` | ruins, ruin, rubble |
| `town-wall` | wall, town-wall, rampart, palisade |
| `town-gate` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Red Walls

A quarter of the palace city, street by street: grey-roofed houses with red doors, tea houses, a market, an opera stage, stone lions and the high red wall with its gold tiles.

![Streets of grey-roofed houses with red doors, a temple with a green roof and a garden with a pond.](shots/red-walls.webp)

At night:

![The same streets at night, with red lanterns lit.](shots/red-walls-night.webp)

Palettes: Night (`night`), Dusk (`dusk`).

Sky effects: Sky lanterns (`lantern`), Cranes (`crane`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, badlands, barren, waste |
| `desert` | desert, dunes, wasteland |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave |
| `paving` | street, plaza, square, paving, city |
| `yard` | yard, alley-corner, backyard |
| `home` | home, house, houses, cottage, residential, apartments, town, village, settlement, hamlet, building |
| `inn` | inn, tavern, bar, pub, hotel, station, restaurant |
| `teahouse` | teahouse, tea-house, cafe |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `apothecary` | apothecary, herbalist, clinic, healer, hospital |
| `barracks` | barracks, guard, garrison, arena, police |
| `prison` | prison, jail, brig |
| `stable` | stable, stables |
| `palace` | palace, imperial-palace, castle, fort, fortress, keep, stronghold, base |
| `court` | hall, town-hall, manor, government |
| `altar` | altar, prayer-hall |
| `temple` | temple, shrine, church, chapel, monastery |
| `pagoda` | tower, pagoda, spire, lighthouse |
| `library` | library, archive, study, school, academy, office, museum |
| `drum` | drum-tower, bell-tower, clock |
| `arch` | gate, arch, memorial-arch, palace-gate |
| `stage` | opera-stage, theatre, theater, stage |
| `mausoleum` | imperial-tomb, tomb, grave, graveyard, cemetery, crypt |
| `star-tower` | observatory, star-tower |
| `stalls` | market, marketplace, bazaar |
| `lions` | statue, statues, monument, lions |
| `scholar` | garden, park, moon-gate, scholars-garden |
| `marble` | terrace, court, courtyard |
| `lotus` | pond, lotus, lilies |
| `boat` | boat, boats, ship, harbour, harbor, port, dock, docks, pier |
| `rice` | farmland, farm, rice, paddy, crops, pasture, wheat |
| `tea` | tea, tea-field, vineyard |
| `bamboo` | bamboo, jungle, rainforest |
| `patch` | allotment, kitchen-garden, backyard-garden |
| `lamps` | lamp, lantern, streetlamp |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `ruins` | ruins, ruin, rubble |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Inner Court

The halls and private rooms of a palace: round gates, red pillars, a gold throne before a carved screen, curtained beds and shelves of porcelain. It also has an opera stage, a tea house and a room for watching the stars. Only this set has a `bell-hall`, a `dressing-room`, a `bridal-hall`, an `embroidery-room`, a `lotus-room` and a `jade-room`.

![Palace rooms with a gold throne, shelves of porcelain, an opera stage, a tea house and a brass globe of the stars.](shots/inner-court.webp)

At night:

![The palace rooms by candlelight.](shots/inner-court-night.webp)

Palettes: Lamplight (`night`), Dawn (`dawn`).

Sky effects: Petals (`petals`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, side-door |
| `rug` | rug, carpet |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom, salon, home, house, apartment |
| `jade` | jade, green-rug |
| `library` | library, archive |
| `marble` | marble, flagstones |
| `stores` | treasury, vault, cellar, basement, storeroom, storage, warehouse, mill, factory, garage |
| `boards` | kitchen, scullery, pantry |
| `study` | study, office, school, classroom |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters, ward, hospital |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `throne` | throne, throne-room, audience-hall, court |
| `shrine` | shrine, temple, chapel, altar |
| `dining` | dining, dining-room, ballroom, banquet, feast |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `theatre` | opera, stage, theatre, theater, opera-stage, playhouse |
| `teahouse` | teahouse, tea-house, tavern, inn, restaurant, shop, bar, pub |
| `observatory` | observatory, star-tower, laboratory |
| `bronze-chimes` | music-room, chimes, bell-hall |
| `vanity` | dressing-room, powder-room, wardrobe |
| `bridal-chair` | bridal-hall, wedding-hall, sedan-chair |
| `embroidery` | sewing-room, embroidery-room, weaving-room |
| `lotus-bowl` | lotus-room, conservatory, winter-garden, greenhouse |
| `jade-mountain` | jade-room, gift-room, museum |
| `bronze-foundry` | forge, smithy, blacksmith, foundry, workshop |
| `imperial-stall` | stable, stables, imperial-stable |
| `red-cell` | prison, cell, jail, dungeon |
| `halberds` | armoury, armory, barracks, guardroom |
| `medicine-drawers` | apothecary, herbalist, clinic, healer, medicine-room |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Three Banners

Three armies camp along one river, with blue, green and red banners. Between them lie watchtowers, stakes, a fortress town, red cliffs, a mountain pass, a peach orchard and the altar where oaths are sworn.

![Tents with blue, green and red banners on both sides of a river, a walled fortress and red cliffs.](shots/three-banners.webp)

At night:

![The camps at night, with lit tents and fires.](shots/three-banners-night.webp)

Palettes: Night (`night`), Dusk (`dusk`), River mist (`mist`).

Sky effects: Geese (`geese`), Falling leaves (`leaves`).

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, canal, pond |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland, barren, waste |
| `desert` | desert, dunes, wasteland |
| `millet` | farmland, farm, millet, crops, wheat, pasture |
| `rows` | vegetables, garden, crop-rows |
| `bamboo` | bamboo, jungle, rainforest |
| `mud` | camp-ground, mud, badlands |
| `village` | village, hamlet, settlement |
| `red` | red-camp, camp, encampment, tents |
| `green` | green-camp |
| `blue` | blue-camp |
| `hq` | headquarters, command-tent, war-room |
| `palisade` | stakes, defences |
| `battle` | battlefield, ruins, ruin, rubble |
| `watch` | watchtower, lookout, tower, outpost |
| `beacon` | beacon, signal-tower, lighthouse |
| `tomb` | tomb, grave, graveyard, cemetery, crypt |
| `rock` | mountain, mountains, peak, stone |
| `gorge` | gorge, cliffs, cliff, canyon, rock, cave |
| `paving` | street, plaza, square, paving, city |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `fort` | fortress, fort, castle, keep, stronghold, base |
| `hall` | hall, palace, manor, government, town-hall, office, theatre |
| `gatehouse` | gate |
| `inn` | inn, tavern, pub, hotel, teahouse, bar, station, tea-house, restaurant |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop, armoury |
| `library` | library, archive, study, school, academy, museum |
| `barracks` | barracks, guard, garrison, police |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `temple` | temple, shrine, church, monastery, chapel, hospital |
| `pagoda` | pagoda, spire, bell-tower |
| `junk` | warship, fleet, junk, ship, harbour, port, dock, docks, pier, harbor |
| `raft` | raft, boat, boats, fishing |
| `siege` | siege-works, siege, siege-engine, catapult |
| `granary` | granary, storehouse, warehouse, supplies |
| `drill` | training-ground, drill-ground, archery-range, arena |
| `pass` | mountain-pass, pass |
| `peach` | peach-orchard, orchard, blossoms |
| `terrace` | oath-altar, altar, terrace, monument |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `town-wall` | wall, town-wall, rampart, palisade |
| `town-gate` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## Garrison Town

A town that serves the armies, street by street: timber houses, barracks, stables, granaries, fire baskets on poles and a wall of rammed earth with square towers.

![Streets of timber houses with brown and grey roofs, fire baskets and vegetable gardens.](shots/garrison-town.webp)

At night:

![The same streets at night, with fires and windows lit.](shots/garrison-town-night.webp)

Palettes: Night (`night`), Dusk (`dusk`), River mist (`river-mist`).

Sky effects: Geese (`geese`), Falling leaves (`leaves`).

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
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs, cave |
| `paving` | street, plaza, square, paving, city |
| `yard` | yard, alley-corner, backyard |
| `home` | home, house, houses, cottage, residential, apartments, town, village, settlement, hamlet, building |
| `inn` | inn, tavern, bar, pub, hotel, teahouse, station, tea-house, restaurant |
| `shop` | shop, store, shops, healer, apothecary |
| `smithy` | smithy, forge, blacksmith, workshop, armoury |
| `library` | library, archive, study, school, academy, museum |
| `barracks` | barracks, guard, garrison, police |
| `stable` | stable, stables |
| `prison` | prison, jail, brig |
| `fort` | castle, fort, fortress, stronghold, keep, base |
| `hall` | hall, palace, manor, government, town-hall, office, theatre |
| `hq` | headquarters, command-tent, war-room |
| `watch` | watchtower, lookout, tower, outpost |
| `beacon` | beacon, signal-tower, lighthouse |
| `temple` | temple, shrine, church, chapel, monastery, hospital |
| `pagoda` | pagoda, spire, bell-tower |
| `granary` | granary, storehouse, warehouse, supplies |
| `drill` | training-ground, drill-ground, archery-range, arena, mud, camp-ground |
| `siege` | siege-works, siege, siege-engine, catapult |
| `pass` | mountain-pass, pass, gorge, canyon |
| `terrace` | oath-altar, altar, terrace, monument |
| `tomb` | tomb, grave, graveyard, cemetery, crypt |
| `camp-red` | red-camp, camp, encampment, tents |
| `camp-green` | green-camp |
| `camp-blue` | blue-camp |
| `stall` | market, marketplace, bazaar |
| `battle` | battlefield, ruins, ruin, rubble |
| `peach` | peach-orchard, orchard, blossoms |
| `junk` | warship, fleet, junk, ship, harbour, harbor, port, dock, docks, pier |
| `raft` | raft, boat, boats, fishing |
| `millet` | farmland, farm, millet, crops, wheat, pasture |
| `bamboo` | bamboo, jungle, rainforest |
| `patch` | allotment, kitchen-garden, backyard-garden, garden, vegetables, crop-rows |
| `torches` | lamp, lantern, torch, brazier |
| `snow` | snow, ice, tundra, snowfield |
| `marsh` | swamp, marsh, bog, mire |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, town-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard). A road that crosses water becomes a bridge.

## War Hall

The inside of a fortress, of stone and heavy timber: a map table with the pieces of three armies, weapon racks, bunks, store rooms and cells. It also has the commander's tent, a treasury and the deck of a warship. Only this set has a `forge`, a `war-drum`, a `siege-store`, a `chariot-house`, a `tack-room` and an `oath-hall`.

![Stone rooms with a painted map on a table, a rack of spears, armour, a treasure chest, a tent and a cell.](shots/war-hall.webp)

At night:

![The fortress by the light of its fires.](shots/war-hall-night.webp)

Palettes: Firelight (`night`), Under siege (`siege`).

Sky effects: Embers (`embers`).

| Drawn as | Terrain types |
|---|---|
| `garden` | garden, grass, plains, park, outside, field, lawn |
| `grove` | forest, wood, trees, orchard |
| `flowers` | flowers, flowerbed |
| `pond` | water, pond, fountain, river, lake |
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, guardroom, side-door |
| `boards` | boards, wooden-floor |
| `barracks` | barracks, bedroom, quarters, bedchamber, guest-room, ward, hospital |
| `dirt` | dirt, earth-floor |
| `stores` | storeroom, storage, granary, cellar, basement, vault, warehouse, mill, factory, garage |
| `rug` | rug, carpet |
| `council` | parlour, parlor, lounge, sitting-room, council, home, house, theatre |
| `armoury` | armoury, armory, arsenal, training-hall |
| `war-room` | war-room, map-room, headquarters, command |
| `study` | study, office, school, classroom |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `cell` | prison, cell, jail, dungeon |
| `bath` | bath, bathroom, washroom |
| `hearth` | hearth, fireplace, smoking-room |
| `shrine` | shrine, temple, chapel, altar |
| `throne` | throne, throne-room, audience-hall, court |
| `dining` | dining, dining-room, mess, mess-hall, ballroom, banquet, inn, restaurant, tavern, bar, pub |
| `stairs` | stairs, stairs-up, upstairs, staircase, stairway |
| `door` | door, doorway |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |
| `tent` | tent, command-tent, camp, field-camp |
| `deck` | deck, ship, ship-deck, boat, galley, bridge-deck |
| `treasury` | treasury, treasure-room, treasure-hall, spoils |
| `forge` | forge, smithy, weapon-smith, workshop |
| `war-drum` | drum-room, war-drum, signal-room |
| `great-crossbow` | siege-store, siege-room, artillery |
| `chariot` | chariot-house, coach-house, carriage-house |
| `saddles` | tack-room, saddlery, stable |
| `oath-table` | oath-hall, sworn-hall, banner-room |
| `sutler` | shop, store, market, bazaar, night-market |
| `steps-down` | stairs-down, downstairs |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.
