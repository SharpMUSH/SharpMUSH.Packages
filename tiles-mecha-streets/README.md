![Mecha Street Tiles logo](logo.webp)

# Mecha Street Tiles

Eight pixel tile sets for maps where a place is a few steps wide. Each one shows the towns of a set in [Mecha Tiles](../tiles-mecha/) close up, with streets, yards and whole buildings. When you walk into a building, its roof lifts and you see the rooms.

| Set | Shows the towns of | Rooms drawn by |
|---|---|---|
| [Rust Marches Streets](#rust-marches-streets) | Rust Marches | Rust Marches Rooms |
| [Titan Bay Streets](#titan-bay-streets) | Titan Bay | Titan Bay Rooms |
| [World Powers Streets](#world-powers-streets) | World Powers | World Powers Rooms |
| [Colony Interior Streets](#colony-interior-streets) | Colony Interior | Colony Interior Rooms |
| [High Orbit Docks](#high-orbit-docks) | High Orbit | High Orbit Rooms |
| [Near Side Streets](#near-side-streets) | Near Side | Near Side Rooms |
| [Ice Moon Streets](#ice-moon-streets) | Ice Moon | Ice Moon Rooms |
| [Red Plains Streets](#red-plains-streets) | Red Plains | Red Plains Rooms |

The rooms come from [Mecha Room Tiles](../tiles-mecha-rooms/), which is installed with this package.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-mecha-streets/rust-marches-streets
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

## Rust Marches Streets

Brick and stone houses under red, green and grey roofs, with crates, benches and handcarts along the streets.

![Streets drawn with Rust Marches Streets, with one building open.](shots/rust-marches-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/rust-marches-streets-tilted.webp)

At night:

![The same streets at night.](shots/rust-marches-streets-night.webp)

Palettes: Night, Ashfall.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `mud` | swamp, marsh, bog, mud |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `farmland` | farmland, farm, crops, greenhouse |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `wasteland` | wasteland, badlands, battlefield, barren, desert |
| `tundra` | tundra, snow, ice, snowfield |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `wreckage` | ruins, ruin, wreck, wrecks, scrapyard |
| `mine` | cave, cavern, mine, underground, bunker |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `temple` | temple, church, shrine, chapel |
| `tower` | tower, watchtower, beacon |
| `harbour` | harbour, harbor, port, dock, docks |
| `depot` | depot, supplies, cargo |
| `pad` | landing-pad, helipad, airfield, airport |
| `walker` | walker, walkers, mech, mechs, robot |
| `fort` | castle, fort, fortress, stronghold, base, outpost |
| `bays` | mech-bay, hangar, bays |
| `foundry` | steelworks, refinery, industry |
| `barge` | boat, boats, ship, ships |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `arena` | arena, coliseum, fighting-pit |
| `lander` | dropship, lander, spaceport |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Titan Bay Streets

White walls, red and blue roofs and palms along clean paved streets.

![Streets drawn with Titan Bay Streets, with one building open.](shots/titan-bay-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/titan-bay-streets-tilted.webp)

Palettes: Night, Sunset.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `jungle` | jungle, swamp, rainforest |
| `farmland` | farmland, farm, crops, greenhouse |
| `desert` | desert, dunes |
| `tundra` | tundra, snow, ice |
| `ash` | wasteland, badlands, barren |
| `lava` | lava, magma |
| `minehead` | cave, cavern, mine, underground |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `temple` | temple, shrine, church |
| `watch` | tower, lighthouse, beacon |
| `dock` | harbour, harbor, port, dock |
| `tvtower` | broadcast-tower, antenna |
| `rocket` | launchpad, spaceport, rocket |
| `robots` | robot, robots, titan, mech |
| `beasts` | monster, machine-beast |
| `ruins` | ruins, ruin, rubble, scrapyard |
| `institute` | institute, laboratory, lab |
| `hangar` | castle, base, hangar, fortress, fort |
| `carrier` | battleship, airship, flagship, airport |
| `boat` | boat, boats, ship, ships |
| `seabase` | sea-base, undersea-base, water-base |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## World Powers Streets

Stone streets with slate and copper roofs, hedges and lamps, as in an old capital.

![Streets drawn with World Powers Streets, with one building open.](shots/world-powers-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/world-powers-streets-tilted.webp)

Palettes: Night, War room.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `jungle` | jungle, rainforest, swamp |
| `farmland` | farmland, farm, crops, greenhouse |
| `desert` | desert, dunes |
| `snow` | tundra, snow, ice, snowfield |
| `taiga` | taiga, pines |
| `trench` | wasteland, battlefield, front, barren, trench |
| `ruins` | ruins, ruin, wreck, scrapyard |
| `paving` | street, city, paving, square, plaza |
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
| `hospital` | hospital, healer, clinic |
| `chapel` | temple, shrine, church, chapel |
| `watch` | tower, watchtower, radar |
| `dock` | harbour, harbor, port, dock, naval-base |
| `minehead` | cave, cavern, mine, underground |
| `bunkers` | bunker, bunkers |
| `border` | border, checkpoint, frontier, outpost |
| `airfield` | airfield, airbase, airport |
| `launch` | launchpad, spaceport, rocket |
| `suits` | suit, suits, robot, mech |
| `tanks` | tank, tanks, army |
| `boat` | boat, boats, ship, ships |
| `bastion` | castle, base, fortress, fort, headquarters |
| `arsenal` | arsenal, hangar, suit-works |
| `parliament` | parliament, assembly, embassy, office |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Colony Interior Streets

White houses with red tiles and solar panels, on lawns inside the colony.

![Streets drawn with Colony Interior Streets, with one building open.](shots/colony-interior-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/colony-interior-streets-tilted.webp)

Palettes: Night, Evening mirrors.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `window` | space, void, air, sky, window, ice |
| `sand` | beach, sand, shore |
| `gravel` | desert, dunes, tundra, snow |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, terrace |
| `crag` | rock, cliff, cliffs, stone |
| `flowers` | flowers, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `farmland` | farmland, farm, crops, greenhouse |
| `scar` | wasteland, badlands, barren, breach, lava |
| `wrecks` | ruins, ruin, wreck, scrapyard |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `chapel` | temple, shrine, church, chapel |
| `pylon` | tower, light-tower, beacon |
| `dock` | harbour, harbor, port, dock, boat, boats, ship, ships |
| `hatch` | cave, cavern, mine, underground, airlock |
| `tram` | tram, train, station |
| `trucks` | truck, trucks, cargo, warehouse |
| `suits` | suit, suits, robot, mech |
| `arsenal` | arsenal, hangar, suit-works |
| `fort` | castle, base, fortress, fort, keep |
| `academy` | academy, pilot-school, training-ground |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## High Orbit Docks

The decks of a dockyard in orbit: berths for ships, shuttles, cranes, cargo and airlocks, with space all round.

![Streets drawn with High Orbit Docks, with one building open.](shots/high-orbit-docks.webp)

In 2.5D:

![The same streets in 2.5D.](shots/high-orbit-docks-tilted.webp)

Palettes: Night.

| Drawn as | Terrain types |
|---|---|
| `space` | space, void, vacuum, field, grass, plains, plain, water, sea, lake, air, sky, beach, sand |
| `hull` | hull, rock, stone, hills, hill, wasteland, desert |
| `grating` | grating, catwalk, floor |
| `turf` | garden, park, forest, woods, meadow, farmland, farm, crops, greenhouse |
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
| `shuttles` | shuttle, landing-pad, hangar, airport, spaceport |
| `freight` | freight, cargo, containers, warehouse |
| `crane` | crane, port, dock, docks, harbour, harbor, pier |
| `mast` | mast, relay, antenna, beacon |
| `tanks` | tanks, fuel, refinery, power-station |
| `lock` | airlock, lock, cave, tunnel, mine, underground |
| `panel` | solar-panel, solar-station |
| `planting` | fountain, monument, flowers, bushes |
| `pod` | escape-pod, pod, wreck, ruins, scrapyard |
| `suits` | suits, suit, robot, mech |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Near Side Streets

Smooth hulls with ribbons of glass on the grey dust, and glass roofs over the crops.

![Streets drawn with Near Side Streets, with one building open.](shots/near-side-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/near-side-streets-tilted.webp)

At night:

![The same streets at night.](shots/near-side-streets-night.webp)

Palettes: Night, Earthlight.

| Drawn as | Terrain types |
|---|---|
| `mare` | water, sea, ocean, lake, river, stream, mare, basalt |
| `dust` | desert, dunes, beach, sand, shore |
| `regolith` | field, grass, plains, plain, meadow, wasteland, barren, regolith |
| `shadow` | badlands, lava, swamp, marsh, polar-shadow |
| `ice` | ice, tundra, snow |
| `farmland` | farmland, farm, crops, pasture |
| `graded` | landing-field, runway, spaceport-field |
| `hills` | hills, hill, highland |
| `craters` | crater, craters |
| `rock` | mountain, mountains, peak, mesa |
| `crag` | rock, cliff, cliffs, stone, crystal |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `garden` | forest, wood, jungle, garden, park, garden-dome, greenhouse, flowers, bushes |
| `chapel` | temple, shrine, church, chapel |
| `mast` | tower, antenna, relay |
| `solar` | solar-farm, power-station |
| `dock` | harbour, harbor, port, dock |
| `port` | spaceport, launchpad, shuttle, airport, ship, ships, boat, boats |
| `shaft` | cave, cavern, mine, underground |
| `landers` | ruins, ruin, wreck, old-lander, scrapyard |
| `frames` | frame, frames, robot, mech |
| `rover` | rover, rovers, buggy, wagon |
| `harvester` | harvester, machine |
| `hangar` | hangar, frame-hangar |
| `first-landing` | first-landing, monument, museum |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Ice Moon Streets

Hulls in white and blue on the ice, with orange doors and glass roofs over the crops.

![Streets drawn with Ice Moon Streets, with one building open.](shots/ice-moon-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/ice-moon-streets-tilted.webp)

Palettes: Night, Giantrise.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `ice` | field, grass, plains, plain, ice, tundra, glacier |
| `snow` | snow, beach, sand, shore, frost |
| `dust` | desert, dust, dunes |
| `rifts` | wasteland, badlands, rift, barren, swamp |
| `crystal` | crystal, crystals |
| `hills` | hills, hill, highland |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
| `geyser` | geyser, geysers, vent, lava |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `garden` | forest, wood, jungle, garden, gardens, park, flowers, bushes |
| `glasshouse` | farmland, farm, crops, pasture, greenhouse |
| `chapel` | temple, shrine, church, chapel |
| `mast` | tower, antenna, relay |
| `dock` | harbour, harbor, port, dock, boat, boats, ship, ships |
| `drill` | drill, refinery, mine |
| `minehead` | cave, cavern, underground |
| `wrecks` | ruins, ruin, wreck, scrapyard |
| `frames` | frame, frames, robot, mech |
| `rover` | rover, rovers, buggy |
| `hangar` | hangar, frame-hangar |
| `rail` | launchpad, spaceport, launch-rail, airport |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

## Red Plains Streets

Cream and red hulls on red sand, with solar panels and glass roofs over the crops.

![Streets drawn with Red Plains Streets, with one building open.](shots/red-plains-streets.webp)

In 2.5D:

![The same streets in 2.5D.](shots/red-plains-streets-tilted.webp)

Palettes: Night, Dust storm.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `regolith` | field, grass, plains, plain, wasteland, barren |
| `dust` | desert, dunes, beach, sand, shore |
| `dark` | badlands, lava, crystal |
| `ice` | ice, tundra, snow |
| `moss` | swamp, marsh, moss, meadow, flowers, bushes |
| `farmland` | farmland, farm, crops, pasture |
| `hills` | hills, hill, highland |
| `craters` | crater, craters |
| `rock` | mountain, mountains, peak, mesa |
| `crag` | rock, cliff, cliffs, stone |
| `paving` | street, city, paving, square, plaza |
| `home` | home, house, building, village, settlement |
| `town` | town |
| `shop` | shop, shops, store, market, marketplace |
| `inn` | inn, tavern, bar, pub, hotel, cafe |
| `works` | smithy, forge, blacksmith, workshop, factory, foundry |
| `library` | library, archive, school |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury, castle, fort, fortress, base, headquarters |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `garden` | forest, wood, jungle, garden, park, greenhouse |
| `chapel` | temple, shrine, church, chapel |
| `mast` | tower, antenna, relay |
| `dock` | harbour, harbor, port, dock, boat, boats, ship, ships |
| `minehead` | cave, cavern, mine, underground |
| `hulks` | ruins, ruin, wreck, scrapyard |
| `frames` | frame, frames, robot, mech |
| `rover` | rover, rovers, buggy |
| `shuttle` | spaceport, launchpad, shuttle, airport |
| `hangar` | hangar, frame-hangar |
| `yard` | yard, clutter |
| `lamps` | lamp, streetlamp, lantern |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
