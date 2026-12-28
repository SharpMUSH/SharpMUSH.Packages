![Mecha Tiles logo](logo.webp)

# Mecha Tiles

Eight pixel tile sets for World maps of mecha games. Each one goes with a theme of the portal, and any map can use any of them.

| Set | Portal themes it goes with |
|---|---|
| [Rust Marches](#rust-marches) | Mech Machine |
| [Titan Bay](#titan-bay) | Super Robot |
| [World Powers](#world-powers) | Real Robot |
| [Colony Interior](#colony-interior) | Real Robot |
| [High Orbit](#high-orbit) | Real Robot |
| [Near Side](#near-side) | Real Robot, Jovian |
| [Ice Moon](#ice-moon) | Jovian |
| [Red Plains](#red-plains) | Jovian |

The themes come with SharpMUSH. The package [Mecha Room Tiles](../tiles-mecha-rooms/) has an indoor set for each of these, and [Mecha Street Tiles](../tiles-mecha-streets/) has a set that shows its streets close up.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-mecha/rust-marches
```

Each level of a map can have a set of its own, so one map can hold a planet, the space above it and its moon:

```
&MAP`LEVEL`1`TILES Westmarch=tiles-mecha/high-orbit
&MAP`LEVEL`2`TILES Westmarch=tiles-mecha/near-side
```

A place on these maps is a wide piece of land, with a whole town in a few places. High Orbit covers more: a place there can hold a planet. For a map where a place is a few steps wide, use the street sets.

Every set draws the standard terrain types, such as `field`, `forest`, `city` and `inn`, or the nearest thing it has. Land painted for one set can be drawn in another. A few types belong to one set; the tables below list them all.

The types under **Large pictures** have a big picture, which appears where four places in a square have that type. One place alone gets a small picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

## Streets and town walls

An exit can be a narrow `alley` or a wide `avenue`. With neither, it is a road:

```
&ENVIRONMENT north=avenue
```

In every set but High Orbit, a town can have a wall. Make one room outside the town a gatehouse, and a wall goes up round the whole town, with a gate at each gatehouse:

```
&MAP`LANDMARK here=gatehouse
```

On a painted map, paint the wall with the type `wall`. A road that crosses it gets a gate. The wall can also run diagonally from corner to corner. Paint a river after the wall, up to three places wide, and it flows through a water gate.

![A town of rooms with a wall and four gates, drawn with Titan Bay.](shots/town.webp)

![A painted town with a slanting wall, gates and a river, drawn with Titan Bay.](shots/river.webp)

## Buildings in 3D

Most buildings are solid in the 2.5D and 3D views, so when you turn a 3D map you see their sides and backs. Plants, rocks, robots, ruins, domes, round buildings, cranes and lattice towers are flat pictures that always face you.

![A Titan Bay town in the 3D view, seen from two sides.](shots/turned.webp)

## Rust Marches

A worn-out frontier of mud, pines and scrap, fought over by walking war machines from brick factories and earth forts.

![A map drawn with Rust Marches.](shots/rust-marches.webp)

Palettes: Night, Ashfall.

For a sky effect: Crows, Gunships.

Large pictures: `castle`, `mech-bay`, `steelworks`, `arena`, `dropship`.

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
| `barracks` | barracks, garrison, armoury |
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
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Titan Bay

A bright bay with a science institute, a giant robot in its cliff hangar, and monsters that wade ashore.

![A map drawn with Titan Bay.](shots/titan-bay.webp)

At night:

![The same map at night.](shots/titan-bay-night.webp)

Palettes: Night, Sunset.

For a sky effect: Gulls, Jets.

Large pictures: `institute`, `castle`, `lair`, `battleship`, `barrier-tower`, `sea-base`.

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
| `barracks` | barracks, garrison, armoury |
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
| `lair` | lair, volcano, evil-castle |
| `carrier` | battleship, airship, flagship, airport |
| `boat` | boat, boats, ship, ships |
| `barrier` | barrier-tower, barrier, shield |
| `seabase` | sea-base, undersea-base, water-base |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## World Powers

An Earth of rival countries. Each has a capital and towns of its own: northern, desert, island, highland, union and southern.

![A map drawn with World Powers.](shots/world-powers.webp)

Palettes: Night, War room.

For a sky effect: Gulls, Jets.

Large pictures: `carrier`, `castle`, `arsenal`, `northern-capital`, `desert-capital`, `island-capital`, `highland-capital`, `union-capital`, `southern-capital`, `parliament`, `crash-site`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond, canal |
| `sand` | beach, sand, shore |
| `grass` | field, grass, plains, plain, grassland, meadow, pasture, flowers, wildflowers, heath |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods |
| `rock` | mountain, mountains, peak |
| `crag` | rock, cliff, cliffs, stone |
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
| `library` | library, archive, school, laboratory, lab, science |
| `hall` | hall, town-hall, palace, manor, government |
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `hospital` | hospital, healer, clinic |
| `chapel` | temple, shrine, church, chapel |
| `watch` | tower, watchtower, radar |
| `dock` | harbour, harbor, port, dock, naval-base |
| `minehead` | cave, cavern, mine, underground |
| `border` | border, bunker, checkpoint, frontier, outpost |
| `airfield` | airfield, airbase, airport |
| `launch` | launchpad, spaceport, rocket |
| `suits` | suit, suits, robot, mech |
| `tanks` | tank, tanks, army |
| `carrier` | carrier, fleet, navy |
| `boat` | boat, boats, ship, ships |
| `bastion` | castle, base, fortress, fort, headquarters |
| `arsenal` | arsenal, hangar, suit-works |
| `north` | northern-capital |
| `north-town` | northern-town |
| `desert-city` | desert-capital |
| `desert-town` | desert-town |
| `isles` | island-capital |
| `isles-town` | island-town |
| `high` | highland-capital |
| `high-town` | highland-town |
| `union` | union-capital, capital |
| `union-town` | union-town |
| `south` | southern-capital |
| `south-town` | southern-town |
| `parliament` | parliament, assembly, embassy, office |
| `colonyfall` | crash-site, fallen-colony, crater |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Colony Interior

The land inside a turning space colony: towns and fields between long windows that look out on the stars.

![A map drawn with Colony Interior.](shots/colony-interior.webp)

Palettes: Night, Evening mirrors.

For a sky effect: Birds, Drones.

Large pictures: `downtown`, `arsenal`, `castle`, `academy`, `spaceport`.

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
| `barracks` | barracks, garrison, armoury |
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
| `downtown` | downtown, capital, high-rise |
| `spoke` | spoke, lift, elevator |
| `arsenal` | arsenal, hangar, suit-works |
| `fort` | castle, base, fortress, fort, keep |
| `academy` | academy, pilot-school, training-ground |
| `spacegate` | spaceport, shuttle-port, end-wall, airport |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## High Orbit

Space round a home world, with planets, a moon, warships and about twenty kinds of station: wheels, twin cylinders, spheres, hollow rocks, shipyards and more.

![A map drawn with High Orbit.](shots/high-orbit.webp)

Palettes: Tactical display, Eclipse.

For a sky effect: Ships, Comets.

Large pictures: `planet`, `moon`, `mountain`, `city`, `town`, `sphere`, `castle`, `shipyard`, `flagship`, `colony-cannon`, `broken-colony`.

| Drawn as | Terrain types |
|---|---|
| `space` | space, void, vacuum, field, grass, plains, plain, water, air, sky, beach, sand |
| `nebula` | nebula, cloud, clouds, forest, jungle, swamp |
| `dust` | dust, haze, desert, wasteland, lava |
| `home` | planet, home-world, world, earth |
| `luna` | moon, luna |
| `worlds` | worlds, dwarf, rocky-planet |
| `giants` | gas-giant, giant |
| `sun` | sun, star |
| `asteroids` | rock, hills, hill, asteroids, asteroid, belt |
| `boulder` | mountain, mountains, great-asteroid |
| `ices` | ice, tundra, snow, crystal, comets |
| `debris` | ruins, ruin, debris, wreck, battlefield, scrapyard |
| `mines` | minefield, mines |
| `wheel` | city, wheel, wheel-station, station |
| `twins` | town, colony, cylinder, cylinder-colony |
| `sphere` | sphere, sphere-colony, village, settlement |
| `rockbase` | castle, fortress, fort, base, asteroid-base, cave, underground |
| `yard` | shipyard, yard |
| `hub` | home, house, building, habitat, outpost, hospital |
| `spindle` | tower, spindle |
| `bowl` | bowl-colony, garden, park, flowers, bushes |
| `farms` | farmland, farm, crops, farm-station, greenhouse |
| `solar` | solar-station, power-station |
| `relay` | relay, antenna, beacon |
| `market` | shop, store, market, trade-station |
| `resort` | inn, tavern, bar, hotel, resort, theatre, arena |
| `works` | smithy, forge, workshop, factory, refinery |
| `observatory` | temple, shrine, church, observatory, laboratory, lab, science |
| `archive` | library, archive |
| `command` | hall, palace, barracks, garrison, command-post, office |
| `hangarpod` | stable, hangar, garage |
| `cellblock` | prison, jail |
| `dockring` | harbour, harbor, port, dock, docks, airport, spaceport |
| `elevator` | space-elevator, elevator |
| `gate` | gate, jumpgate, portal |
| `fleet` | fleet, ship, ships, boat |
| `flagship` | flagship, battleship |
| `suits` | suits, suit, robot, mech |
| `cannon` | colony-cannon, cannon, superweapon |
| `shoal` | broken-colony, shoal, graveyard |

Ways: `lane` (lane, route, road, path, trail, bridge, street, square, corridor, paving, plaza).

## Near Side

The Moon, with high-rise cities, a port and farms under glass domes, bases dug into the ground, a mass driver and a listening dish in a crater.

![A map drawn with Near Side.](shots/near-side.webp)

At night:

![The same map at night.](shots/near-side-night.webp)

Palettes: Night, Earthlight.

For a sky effect: Shuttles.

Large pictures: `crater`, `hangar`, `dome`, `port-dome`, `terrace-dome`, `tube-town`, `castle`, `mass-driver`, `observatory`, `first-landing`, `crater-base`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `garden` | forest, wood, jungle, garden, park, garden-dome, flowers, bushes |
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
| `capital` | dome, dome-city, domes, capital, city-dome |
| `harbourdome` | port-dome, harbour-dome |
| `terraces` | terrace-dome, green-dome, farm-dome, greenhouse |
| `tubetown` | tube-town, settlement-domes, outpost |
| `base` | castle, fortress, fort, base, moon-base, keep |
| `driver` | mass-driver, launcher |
| `ear` | observatory, listening-dish, telescope |
| `first-landing` | first-landing, monument, museum |
| `crater-base` | crater-base, hidden-base, lunar-command |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Ice Moon

A frozen moon of a giant planet, with a high-rise city and farms under glass domes, geysers, mirrors that gather the faint sunlight, and hangars for robots.

![A map drawn with Ice Moon.](shots/ice-moon.webp)

Palettes: Night, Giantrise.

For a sky effect: Shuttles.

Large pictures: `dome`, `farm-dome`, `castle`, `hangar`, `launchpad`, `undersea-town`, `gas-works`.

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
| `barracks` | barracks, garrison, armoury |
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
| `city` | dome, dome-city, domes, capital |
| `farmdome` | farm-dome, green-dome |
| `citadel` | castle, fortress, fort, base, keep |
| `hangar` | hangar, frame-hangar |
| `rail` | launchpad, spaceport, launch-rail, airport |
| `undersea` | undersea-town, ice-hole, under-ice |
| `gasworks` | gas-works, gas-refinery, balloon-station |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Red Plains

Mars, with high-rise cities and farms under glass domes, a space elevator, and plants that make air.

![A map drawn with Red Plains.](shots/red-plains.webp)

At night:

![The same map at night.](shots/red-plains-night.webp)

Palettes: Night, Dust storm.

For a sky effect: Shuttles.

Large pictures: `hangar`, `dome`, `lake-dome`, `market-dome`, `castle`, `air-plant`, `canal-town`, `polar-station`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
| `prison` | prison, jail, gaol |
| `laboratory` | laboratory, lab, science |
| `office` | office, offices, bank |
| `hospital` | hospital, healer, clinic |
| `garden` | forest, wood, jungle, garden, park |
| `chapel` | temple, shrine, church, chapel |
| `mast` | tower, antenna, relay |
| `dock` | harbour, harbor, port, dock, boat, boats, ship, ships |
| `minehead` | cave, cavern, mine, underground |
| `hulks` | ruins, ruin, wreck, scrapyard |
| `frames` | frame, frames, robot, mech |
| `rover` | rover, rovers, buggy |
| `shuttle` | spaceport, launchpad, shuttle, airport |
| `hangar` | hangar, frame-hangar |
| `capital` | dome, dome-city, domes, capital |
| `lakecity` | lake-dome, green-dome, farm-dome, greenhouse |
| `market` | market-dome, old-dome, tower-dome |
| `citadel` | castle, fortress, fort, base, keep |
| `elevator` | space-elevator, elevator |
| `airplant` | air-plant, terraformer |
| `canal-city` | canal-town, first-town, old-town |
| `polar` | polar-station, ice-works, ice-mine |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).
