![Far Future Tiles logo](logo.webp)

# Far Future Tiles

Seven pixel tile sets for World maps of science fiction games. Each one goes with a theme of the portal, and any map can use any of them.

| Set | Portal themes it goes with |
|---|---|
| [Grey Reach](#grey-reach) | Directive, Directive Light |
| [Storm Road](#storm-road) | Directive, Directive Light |
| [Proving Grounds](#proving-grounds) | Arena |
| [Quiet City](#quiet-city) | Archivist |
| [Sleeping Stones](#sleeping-stones) | Relic Slate |
| [Deep Dunes](#deep-dunes) | Desert Planet |
| [Plotting Table](#plotting-table) | Fleet Command |

The themes come with SharpMUSH. The package [Far Future Room Tiles](../tiles-far-future-rooms/) has an indoor set for each of these, and [Far Future Street Tiles](../tiles-far-future-streets/) has a set that shows its streets close up. Two more of its science fiction themes go with sets it already has: Space Opera with Star Map, and Starship Console with Space Station.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-far-future/deep-dunes
```

A place on these maps is a wide piece of land, with a whole town in a few places. Plotting Table covers more: a place there can hold a star or a fleet. For a map where a place is a few steps wide, use the street sets.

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

In every set but Plotting Table, a town can have a wall. Make one room outside the town a gatehouse, and a wall goes up round the whole town, with a gate at each gatehouse:

```
&MAP`LANDMARK here=gatehouse
```

On a painted map, paint the wall with the type `wall`. A road that crosses it gets a gate. The wall can also run diagonally from corner to corner. Paint a river after the wall, up to three places wide, and it flows through a water gate.

![A town of rooms with a wall and four gates, drawn with Deep Dunes.](shots/town.webp)

![A painted town with a slanting wall, gates and a river, drawn with Storm Road.](shots/river.webp)

## Buildings in 3D

Most buildings are solid in the 2.5D and 3D views, so when you turn a 3D map you see their sides and backs. Plants, rocks, robots, ruins, domes, round buildings, cranes and lattice towers are flat pictures that always face you.

![A Storm Road city in the 3D view, seen from two sides.](shots/turned.webp)

## Grey Reach

A cold industrial frontier of concrete, cargo yards and drilling rigs, under round fortresses with heavy cranes.

![A map drawn with Grey Reach.](shots/grey-reach.webp)

Palettes: Night, Alert.

For a sky effect: Crows, Drones.

Large pictures: `facility`, `castle`, `conveyor`, `substation`, `proving-pit`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `works-site` | facility, complex, plant, airport, spaceport |
| `containment` | castle, containment, fortress, fort, base |
| `conveyor` | conveyor, quarry, refinery |
| `relay` | tower, relay, antenna, outpost |
| `flowers` | flowers, wildflowers |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `substation` | substation, power, power-station, reactor |
| `gunworks` | proving-pit, great-gun, artillery |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Storm Road

Plains scoured by storms, black crystals, and crowded cities of flat roofs, some of which travel on tracks.

![A map drawn with Storm Road.](shots/storm-road.webp)

At night:

![The same map at night.](shots/storm-road-night.webp)

Palettes: Night, Storm.

For a sky effect: Crows, Drones.

Large pictures: `castle`, `landship`, `gate`, `freight`, `power`, `slum`, `crystal-field`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `rolling-city` | castle, fortress, fort, base, capital |
| `landship` | landship, carrier, transport, airport, spaceport |
| `checkpoint` | gate, checkpoint, border, outpost, bunker |
| `freight-yard` | freight, depot, warehouse, containers |
| `power-works` | power, reactor, refinery, quarry |
| `signal-tower` | tower, relay, antenna |
| `flowers` | flowers, wildflowers |
| `bushes` | bushes, shrubs, undergrowth, garden, park |
| `slum` | slum, slums, shanty-town, undercity |
| `crystalfall` | crystal-field, meteor, impact |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Proving Grounds

Battlegrounds for two teams, with a red base, a teal base, points to capture, cover and jump pads.

![A map drawn with Proving Grounds.](shots/proving-grounds.webp)

Palettes: Night, Overtime.

For a sky effect: Gulls, Drones.

Large pictures: `castle`, `teal-base`, `arena`, `capture-point`, `reactor`, `vault`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `red-ring` | red-point |
| `teal-ring` | teal-point |
| `reactor` | reactor, power, power-station |
| `lootvault` | vault, supply-vault, treasury |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Quiet City

A great city long after its people left. Trees grow through the towers, an archive still stands, and old machines rest in the grass.

![A map drawn with Quiet City.](shots/quiet-city.webp)

Palettes: Night, Old record.

For a sky effect: Birds.

Large pictures: `library`, `colossus`, `fairground`, `bunker`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `colossus` | colossus, giant-machine |
| `spire` | tower, record-tower, lighthouse |
| `fairground` | fairground, fair, amusement-park |
| `bunker` | bunker, shelter, hideout |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Sleeping Stones

Dusk country with slate ruins, cut with lines of blue-green light, and stone machines that have not quite stopped.

![A map drawn with Sleeping Stones.](shots/sleeping-stones.webp)

At night:

![The same map at night.](shots/sleeping-stones-night.webp)

Palettes: Night, Waking.

For a sky effect: Lights, Birds.

Large pictures: `engine`, `castle`, `colossus`, `sky-shrine`, `strider`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `engine` | engine, great-engine, machinery |
| `vault` | castle, temple, shrine, great-vault, fortress |
| `giant` | colossus, giant, golem |
| `spire` | tower, spire, beacon |
| `skyshrine` | sky-shrine, trial, waking-place |
| `strider` | strider, walking-tower, watcher |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Deep Dunes

High dunes, heavy stone buildings with sloped walls and slatted light wells, wind towers, towns cut into cliffs, and wells with steps down to the water.

![A map drawn with Deep Dunes.](shots/deep-dunes.webp)

Palettes: Night, Sandstorm, Two moons.

For a sky effect: Hawks, Flyers.

Large pictures: `castle`, `wind-hall`, `cistern`, `canyon-town`, `crawler`, `bones`, `dew-traps`.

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
| `barracks` | barracks, garrison, armoury |
| `garage` | stable, stables, garage |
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
| `citadel` | castle, citadel, fortress, fort, keep |
| `windhall` | wind-hall, great-house, capital |
| `cistern` | cistern, well, reservoir |
| `canyon` | canyon-town, canyon |
| `crawler` | crawler, harvester, machine |
| `bones` | bones, skeleton, graveyard |
| `dewtraps` | dew-traps, water-farm, stillworks, greenhouse |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret |

Ways: `road` (road, path, trail, highway, track); `span` (road, path, trail, highway, track); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Plotting Table

A chart table on a warship: ruled glass, lit zones, minefields, and metal models of ships and stations on brass stands.

![A map drawn with Plotting Table.](shots/plotting-table.webp)

With the palette red alert:

![The same map with the palette Red alert.](shots/plotting-table-night.webp)

Palettes: Red alert, Blue lamps.

For a sky effect: Contacts.

Large pictures: `radar`, `planet`, `castle`, `flagship`, `carrier`, `shipyard`, `refinery`.

| Drawn as | Terrain types |
|---|---|
| `board` | space, void, vacuum, field, grass, plains, plain, meadow, beach, sand, sky, air |
| `allied` | water, sea, ocean, river, lake, stream, friendly-space |
| `cloud` | forest, wood, woods, jungle, nebula, cloud, clouds, swamp, marsh |
| `hostile` | desert, wasteland, lava, volcano, badlands, hostile-space, danger-zone |
| `cold` | snow, ice, tundra |
| `shoal` | shoal, dust, haze, ash |
| `store` | farmland, farm, crops, supply-zone |
| `deck` | square, plaza, paving, floor, courtyard |
| `scope` | radar, sensor-range, range |
| `world` | planet, home-world, world, earth, city |
| `worlds` | worlds, moon, dwarf, rocky-planet, island |
| `giant` | gas-giant, giant |
| `sun` | sun, star |
| `rocks` | hills, hill, rock, asteroids, asteroid-belt, belt, cliff, cliffs |
| `great-rock` | mountain, mountains, asteroid, great-asteroid, peak |
| `ices` | crystal, comets, glacier |
| `debris` | ruins, ruin, debris, wreck, battlefield, graveyard, cemetery, scrapyard |
| `mines` | minefield, mines |
| `citadel` | castle, fortress, fort, base, starbase |
| `stations` | town, village, settlement, home, house, building, station, colony, outpost, habitat, hospital, clinic |
| `beacon` | tower, lighthouse, beacon, watchtower |
| `farm` | farm-station, garden, park, greenhouse, flowers, bushes |
| `relay` | relay, antenna, monument |
| `shop` | shop, store, market, depot, trade-station |
| `inn` | inn, tavern, bar, hotel |
| `works` | smithy, forge, workshop, factory |
| `observatory` | temple, shrine, church, observatory, laboratory, lab, science |
| `library` | library, archive |
| `hall` | hall, palace, headquarters, command-post, flag-post, office |
| `barracks` | barracks, garrison, battery |
| `hangar` | stable, hangar, garage |
| `prison` | prison, jail, dungeon |
| `dock` | harbour, harbor, port, dock, docks, airport, spaceport |
| `gate` | gate, jumpgate, portal |
| `camp` | camp, rally-point |
| `shaft` | cave, cavern, mine, underground |
| `fleet` | fleet, ship, ships, boat, boats |
| `flagship` | flagship, battleship |
| `carrier` | carrier, enemy-flagship |
| `wings` | fighters, squadron, robot, mech, machine |
| `shipyard` | shipyard, yard, drydock |
| `refinery` | refinery, tanker, fuel-depot |

Ways: `lane` (lane, route, road, path, trail, highway, track, bridge, street, corridor).
