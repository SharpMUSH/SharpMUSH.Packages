![Far Future Street Tiles logo](logo.webp)

# Far Future Street Tiles

Seven pixel tile sets for maps where a place is a few steps wide. Each one shows the towns of a set in [Far Future Tiles](../tiles-far-future/) close up, with streets, yards and whole buildings. When you walk into a building, its roof lifts and you see the rooms.

| Set | Shows the towns of | Rooms drawn by |
|---|---|---|
| [Grey Reach Streets](#grey-reach-streets) | Grey Reach | Grey Reach Rooms |
| [Storm Road Streets](#storm-road-streets) | Storm Road | Storm Road Rooms |
| [Proving Grounds Streets](#proving-grounds-streets) | Proving Grounds | Proving Grounds Rooms |
| [Quiet City Streets](#quiet-city-streets) | Quiet City | Quiet City Rooms |
| [Sleeping Stones Streets](#sleeping-stones-streets) | Sleeping Stones | Sleeping Stones Rooms |
| [Deep Dunes Streets](#deep-dunes-streets) | Deep Dunes | Deep Dunes Rooms |
| [Fleet Docks](#fleet-docks) | Plotting Table | Plotting Table Rooms |

The rooms come from [Far Future Room Tiles](../tiles-far-future-rooms/), which is installed with this package.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-far-future-streets/grey-reach-streets
```

## Buildings

A room with the terrain `inside` is part of a building. Rooms inside that an exit joins share one roof. An exit to the street becomes the front door. The landmark furnishes the room and picks the style of the building:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=inn
```

Each set has three styles: one for homes, one for places such as `inn`, `shop` and `library`, and one for places such as `barracks`, `hangar` and `workshop`.

An exit to a room on another level of the map is drawn as stairs, inside and outside.

Most buildings are solid in the 2.5D and 3D views, so when you turn a 3D map you see their sides and backs. Plants, rocks, robots, ruins, domes, round buildings, cranes and lattice towers are flat pictures that always face you.

Outside, use `street`, `plaza` or a type of land such as `field` for the terrain. An exit can be an `alley` or an `avenue`:

```
&ENVIRONMENT north=avenue
```

Rooms can be further apart, which makes the buildings larger. The number is 4, 6 or 8. The pictures below use 6:

```
&MAP`SPACING Westmarch=6
```

## Public buildings

Each set draws these eleven in shapes of its own. `works` is the picture for a smithy, a workshop or a factory.

![Eleven public buildings of each street set.](shots/buildings.webp)

## Grey Reach Streets

Grey halls and yellow tin sheds on broken concrete, with cargo and pipes in the yards.

![Streets drawn with Grey Reach Streets, with one building open.](shots/grey-reach-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/grey-reach-streets-tilted.webp)

Palettes: Night, Alert.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `acid` | lava, acid, magma |
| `sand` | beach, sand, shore |
| `ash` | desert, wasteland, badlands, barren, dunes |
| `steppe` | field, grass, plains, plain, grassland, meadow, pasture |
| `salt` | tundra, ice, salt |
| `snow` | snow, snowfield |
| `scar` | swamp, crater, blast, crystal |
| `forest` | forest, wood, woods, jungle |
| `farmland` | farmland, farm, crops, greenhouse |
| `hills` | hills, hill, highland |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `ruins` | ruins, ruin, rubble, scrapyard |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `office` | office, offices, bank |
| `hospital` | hospital, healer |
| `monument` | temple, shrine, church, monument |
| `mast` | mast, pylon, cables |
| `crane` | crane, construction |
| `lab` | laboratory, lab, clinic |
| `silo` | silo, silos, storage, warehouse |
| `dock` | harbour, harbor, port, dock |
| `shaft` | cave, cavern, mine, underground, shaft |
| `haulers` | hauler, haulers, truck, convoy |
| `barge` | boat, boats, ship, ships |
| `conveyor` | conveyor, quarry, refinery |
| `relay` | tower, relay, antenna, outpost |
| `flowers` | flowers, wildflowers |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `substation` | substation, power, power-station, reactor |
| `gunworks` | proving-pit, great-gun, artillery |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Storm Road Streets

Crowded terraces with rust-red, green and dark roofs, on ground where black crystals grow.

![Streets drawn with Storm Road Streets, with one building open.](shots/storm-road-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/storm-road-streets-tilted.webp)

At night:

![The same streets at night.](shots/storm-road-streets-night.webp)

Palettes: Night, Storm.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `dust` | desert, wasteland, badlands, barren, dunes |
| `steppe` | field, grass, plains, plain, grassland, meadow, pasture |
| `snow` | snow, snowfield, tundra, ice |
| `scar` | swamp, crater, blast, crystal, lava |
| `forest` | forest, wood, woods, jungle |
| `farmland` | farmland, farm, crops, greenhouse |
| `hills` | hills, hill, highland |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `ruins` | ruins, ruin, rubble, scrapyard |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `bell-hall` | temple, shrine, church, monument |
| `mast` | mast, pylon, cables |
| `crane` | crane, construction |
| `clinic` | clinic, hospital, healer |
| `silo` | silo, silos, storage |
| `dock` | harbour, harbor, port, dock |
| `shaft` | cave, cavern, mine, underground, shaft |
| `vans` | truck, van, convoy, vehicle |
| `barge` | boat, boats, ship, ships |
| `checkpoint` | gate, checkpoint, border, outpost, bunker |
| `freight-yard` | freight, depot, warehouse, containers |
| `power-works` | power, reactor, refinery, quarry |
| `signal-tower` | tower, relay, antenna |
| `flowers` | flowers, wildflowers |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Proving Grounds Streets

Pale team buildings with red and dark roofs, and cover to hide behind.

![Streets drawn with Proving Grounds Streets, with one building open.](shots/proving-grounds-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/proving-grounds-streets-tilted.webp)

Palettes: Night, Overtime.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `dunes` | desert, dunes |
| `snow` | tundra, snow, ice |
| `waste` | wasteland, badlands, barren, swamp, lava |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, mesa |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `farmland` | farmland, farm, crops, greenhouse |
| `ruins` | ruins, ruin, rubble, scrapyard |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `crates` | crates, containers, cargo, supplies, warehouse |
| `cover` | cover, barricade, walls, bunker |
| `chapel` | temple, shrine, church, monument |
| `perch` | tower, watchtower, perch, outpost |
| `tunnel` | cave, cavern, mine, underground, tunnel |
| `dock` | harbour, harbor, port, dock |
| `jump` | jump-pad, launch-pad, booster |
| `ramp` | ramp, stairs, high-ground |
| `dropship` | dropship, airship, landing-pad, airport, spaceport |
| `buggy` | buggy, car, vehicle |
| `boat` | boat, boats, ship, ships |
| `red-base` | castle, fortress, fort, base, red-base |
| `teal-base` | teal-base, blue-base |
| `coliseum` | arena, stadium, coliseum |
| `point` | capture-point, point, objective |
| `reactor` | reactor, power, power-station |
| `lootvault` | vault, supply-vault, treasury |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Quiet City Streets

Roofs that have turned to turf, on cracked paving where trees and shrubs have grown up.

![Streets drawn with Quiet City Streets, with one building open.](shots/quiet-city-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/quiet-city-streets-tilted.webp)

Palettes: Night, Old record.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `dunes` | desert, dunes |
| `snow` | tundra, snow, ice |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth |
| `marsh` | swamp, marsh, bog |
| `ruinfloor` | wasteland, badlands, barren, rubble |
| `farmland` | farmland, farm, crops |
| `ruins` | ruins, ruin, scrapyard |
| `towers` | old-city, skyscraper, downtown |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | school, reading-room |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, fort, base, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `chapel` | temple, shrine, church, chapel |
| `observatory` | observatory, dome |
| `camp` | camp, settlement-camp, outpost |
| `dock` | harbour, harbor, port, dock |
| `cellar` | cave, cavern, mine, underground, vault |
| `garden` | garden, park, greenhouse |
| `wagon` | wagon, cart, truck |
| `boat` | boat, boats, ship, ships |
| `keepers` | machine, machines, robot, android |
| `archive` | library, archive, great-library, castle, fortress |
| `spire` | tower, record-tower, lighthouse |
| `fairground` | fairground, fair, amusement-park |
| `bunker` | bunker, shelter, hideout |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Sleeping Stones Streets

Blue-green roofs on dark stone, with lines of light in the walls and marker stones in the grass.

![Streets drawn with Sleeping Stones Streets, with one building open.](shots/sleeping-stones-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/sleeping-stones-streets-tilted.webp)

At night:

![The same streets at night.](shots/sleeping-stones-streets-night.webp)

Palettes: Night, Waking.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `dunes` | desert, dunes |
| `snow` | tundra, snow, ice |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `marsh` | swamp, marsh, bog |
| `waste` | wasteland, badlands, barren, lava |
| `floor` | temple-floor, courtyard, floor |
| `farmland` | farmland, farm, crops, greenhouse |
| `ruins` | ruins, ruin, rubble, scrapyard |
| `menhirs` | standing-stones, stones, menhir, graveyard |
| `crystals` | crystal, crystals |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, fort, base, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `chapel` | church, chapel |
| `camp` | camp, outpost |
| `dig` | dig, excavation, mine |
| `dock` | harbour, harbor, port, dock |
| `stair` | cave, cavern, underground, vault |
| `gate` | gate, portal, airport, spaceport |
| `wagon` | wagon, cart |
| `boat` | boat, boats, ship, ships |
| `beetles` | machine, machines, automaton, robot |
| `vault` | castle, temple, shrine, great-vault, fortress |
| `giant` | colossus, giant, golem |
| `spire` | tower, spire, beacon |
| `strider` | strider, walking-tower, watcher |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Deep Dunes Streets

Thick walls and heavy roofs of pale stone on orange sand, with jars, carts and dry bushes along the lanes.

![Streets drawn with Deep Dunes Streets, with one building open.](shots/deep-dunes-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/deep-dunes-streets-tilted.webp)

Palettes: Night, Sandstorm, Two moons.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | field, desert, sand, plains, plain, beach, shore, dunes |
| `hills` | hills, hill, high-dunes |
| `deepsand` | wasteland, deep-desert, erg |
| `pan` | tundra, salt, saltpan, barren |
| `white` | snow, ice, gypsum |
| `red` | badlands, lava, crystal |
| `scrub` | grass, scrub, meadow, pasture, grassland, steppe, flowers, bushes |
| `oasis` | forest, wood, jungle, oasis, swamp, garden, park |
| `farmland` | farmland, farm, crops |
| `rock` | mountain, mountains, peak, mesa |
| `crag` | rock, cliff, cliffs, stone |
| `ruins` | ruins, ruin, wreck, scrapyard |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage, hangar |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `temple` | temple, shrine, church |
| `watch` | tower, watchtower, lighthouse, outpost |
| `dock` | harbour, harbor, port, dock |
| `port` | spaceport, landing-pad, airport |
| `cavemouth` | cave, cavern, mine, underground |
| `tents` | camp, tents, caravan |
| `skiffs` | boat, boats, ship, ships, skiff |
| `cistern` | cistern, well, reservoir |
| `crawler` | crawler, harvester, machine |
| `bones` | bones, skeleton, graveyard |
| `dewtraps` | dew-traps, water-farm, stillworks, greenhouse |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Fleet Docks

The decks of a war fleet's anchorage, in dark steel and brass: berths, cranes, cargo and airlocks, with space all round.

![Streets drawn with Fleet Docks, with one building open.](shots/fleet-docks.webp)

In 2.5D:

![The same streets in 2.5D.](shots/fleet-docks-tilted.webp)

Palettes: Night.

| Drawn as | Terrain types |
|---|---|
| `space` | space, void, vacuum, field, grass, plains, plain, water, sea, lake, air, sky, beach, sand |
| `hull` | hull, rock, stone, hills, hill, wasteland, desert |
| `grating` | grating, catwalk, floor |
| `turf` | garden, park, forest, woods, meadow, farmland, farm, crops |
| `paving` | street, city, paving, square, plaza, deck, dock-deck |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `temple` | temple, shrine, church, chapel |
| `command` | castle, fort, fortress, tower, command, control-tower |
| `berth` | berth, ship, ships, boat, flagship |
| `berth-two` | warship, cruiser, frigate |
| `shuttles` | shuttle, landing-pad, hangar |
| `freight` | freight, cargo, containers, warehouse |
| `crane` | crane, port, dock, docks, harbour, harbor, pier |
| `mast` | mast, relay, antenna, beacon |
| `tanks` | tanks, fuel, refinery, power-station |
| `lock` | airlock, lock, cave, tunnel, mine, underground |
| `panel` | solar-panel, solar-station |
| `planting` | fountain, monument, flowers, bushes |
| `pod` | escape-pod, pod, wreck, ruins |
| `suits` | suits, suit, robot, mech |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
