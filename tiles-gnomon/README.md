![Gnomon Tiles logo](logo.webp)

# Gnomon Tiles

Six pixel tile sets for World maps. They draw one land in six ages, and each has a sundial as large as a hill, so the same landmark can stand on every map while the world around it changes. They are made for the Overworld scale, where one place is a stretch of country.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-gnomon/orchard-age
```

Each level of a map can have a set of its own:

```
&MAP`LEVEL`2`TILES Westmarch=tiles-gnomon/brass-age
```

The sets read the same terrain words, so land painted for one can be drawn in another. They draw the standard types, such as `field`, `beach`, `city` and `tower`. For a standard type that a set lacks, it draws the nearest one it has.

Woods, bushes and flowers grow in uneven groups with several kinds of plant. Old paving has moss or grass between its stones, or dust in the Salt Age. Rivers bend round corners, and a road or bridge painted two places wide is drawn as one wide surface, except for the rails of the Brass Age. Two ways to make a bridge:

- paint `road` over water, and it becomes a bridge there
- paint `bridge` where you want one and leave the road as it is

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

The houses between the rooms face their street. In the Coral and Lantern Ages they are round and look much the same from every side.

All six have the palette `night`, in which windows, lamps and fires light up.

## Towns with walls

Every set has a town wall of its own: shells and lime, stone, brick and iron, plates cut from wrecks, stone with lanterns, or a clipped hedge.

![A walled town in each of the six ages.](shots/towns.webp)

On a painted map, paint `wall` round the town. The wall turns its own corners, with a tower at each, and it can also run at a slant: paint the places corner to corner. A road up to two places wide that crosses the wall gets a gate, and a river up to three places wide gets an arch with bars. Paint the river after the wall. Paint `gatehouse` or `wall-tower` to choose the place yourself.

On a map of rooms, make the room at the edge of the town a gatehouse, and the wall goes round the whole town:

```
&MAP`LANDMARK here=gatehouse
```

In the High Gardens the town ends in the open sky, so the wall stands only at the gates.

## Buildings and wet ground

Every set has these in its own style: `library`, `barracks`, `stable`, `prison`, `market`, `mill`, `camp`, `ruins`, `graveyard` and `cave`. Fields (`farmland`) are rows of the crops of that age. A `swamp` is dark ground with pools and reeds, and people can walk on it.

On a map of rooms, rooms side by side with the same large building, such as `castle` or `temple`, are drawn as one building. Where an exit leads up or down, the room has stairs.

## Streets

The `ENVIRONMENT` attribute of an exit chooses its street: `alley` for a narrow one, `avenue` for a wide one. Without it, the street is of middle width. On a painted map, paint `road`, `alley` or `avenue`. Each becomes a bridge over water.

```
&ENVIRONMENT east=avenue
```

## In 3D

The houses of the Orchard, Brass and Salt Ages and the High Gardens are solid in the 2.5D and 3D views, with walls on every side. So are the market stalls of the Orchard Age, the foundries of the Brass Age, and the barracks and stables of all but the Coral and Salt Ages. Round houses, tents, castles and the sundial are pictures that face you, as trees are.

![A village of the Orchard Age in the 3D view, turned to one side.](shots/solid.webp)

## Coral Age

A young world: warm reefs, mushroom woods, giant shells and people who live in them.

![A young world: warm reefs, mushroom woods, giant shells and people who live in them.](shots/coral-age.webp)

Palettes: Night, Dusk.

For a sky effect: Sky rays, Spores.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `reef` | reef, shoal, shallows, coral |
| `sand` | sand, beach, shore, desert, dunes |
| `grass` | grass, plains, plain, field, grassland, meadow |
| `hills` | hill, hills, highland, mound |
| `forest` | forest, wood, woods, jungle, mushrooms, rainforest, mushroom |
| `village` | village, hamlet, settlement, home, house, houses, cottage, residential, apartments, building |
| `geyser` | geyser, spring, vent |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, rock, peak, stone, cliff, cliffs |
| `paving` | city, paving, plaza, square, street, floor |
| `town` | town, shop, inn, tavern, shops, store, bar, pub, hotel |
| `pearl` | temple, shrine, church, oracle, pearl, chapel |
| `lamps` | lamp, lamps |
| `volcano` | volcano, crater |
| `palace` | castle, palace, fort, keep, hall, town-hall, manor, government, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `turtle` | turtle, boat, boats, ship, harbour, port, dock, docks, pier |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `soil` | farm, farmland, crops, wheat, pasture |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `windmill` | mill, windmill |
| `stalls` | market, marketplace |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `camp` | camp, campsite, tents |
| `ruins` | ruins, ruin, rubble |
| `graves` | graveyard, cemetery, graves, tomb |
| `cave` | cave, cavern, underground, tunnel |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Orchard Age

Red roofs, windmills, blossom trees and ripe fields round a blue bay.

![Red roofs, windmills, blossom trees and ripe fields round a blue bay.](shots/orchard-age.webp)

Palettes: Night, Dawn.

For a sky effect: Gulls, Petals.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, canal, stream, pond |
| `sand` | sand, beach, shore, desert, dunes |
| `grass` | grass, plains, plain, field, grassland |
| `meadow` | meadow, garden |
| `soil` | farm, farmland, crops, pasture, wheat |
| `hills` | hill, hills, highland |
| `orchard` | orchard, blossom, grove |
| `forest` | forest, wood, woods, jungle, rainforest |
| `village` | village, hamlet, settlement |
| `mill` | mill, windmill |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, rock, peak, stone, cliff, cliffs |
| `paving` | city, paving, plaza, square, street, floor |
| `house` | house, home, shop, inn, tavern, houses, cottage, residential, apartments, building, shops, store, bar, pub, hotel |
| `market` | market, marketplace, bazaar |
| `well` | well, fountain |
| `chapel` | temple, shrine, church, chapel |
| `lamps` | lamp, lamps |
| `lighthouse` | lighthouse, beacon, tower, spire |
| `town` | town |
| `castle` | castle, palace, fort, keep, hall, town-hall, manor, government, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `boat` | boat, boats, ship, harbour, turtle, port, dock, docks, pier |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `camp` | camp, campsite, tents |
| `ruins` | ruins, ruin, rubble |
| `graves` | graveyard, cemetery, graves, tomb |
| `cave` | cave, cavern, underground, tunnel |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Brass Age

Autumn trees, rails, foundries with smoking chimneys, and airships over a grey sea.

![Autumn trees, rails, foundries with smoking chimneys, and airships over a grey sea.](shots/brass-age.webp)

At night:

![The Brass Age at night, with lit windows, furnaces and airships.](shots/brass-age-night.webp)

Palettes: Night, Smog.

For a sky effect: Crows, Airships.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, canal, stream, pond |
| `sand` | sand, beach, shore, desert, dunes |
| `grass` | grass, plains, plain, field, grassland, meadow |
| `hills` | hill, hills, highland |
| `forest` | forest, wood, woods, jungle, rainforest |
| `orchard` | orchard, blossom, grove |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, rock, peak, stone, cliff, cliffs |
| `village` | village, hamlet, settlement |
| `paving` | city, paving, plaza, square, street, floor |
| `house` | house, home, shop, inn, tavern, houses, cottage, residential, apartments, building, shops, store, bar, pub, hotel |
| `works` | factory, works, foundry, mill, windmill, smithy, forge, blacksmith, workshop |
| `mine` | mine, cave, quarry, cavern, underground |
| `train` | train, station |
| `mast` | mast, airdock, lighthouse, beacon, tower, spire |
| `airship` | airship, airships |
| `lamps` | lamp, lamps |
| `crates` | crates, cargo |
| `town` | town |
| `exchange` | castle, palace, hall, keep, temple, shrine, church, chapel, town-hall, manor, government, fort, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `steamer` | boat, boats, ship, harbour, turtle, port, dock, docks, pier |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `soil` | farm, farmland, crops, wheat, pasture |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `stalls` | market, marketplace |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `camp` | camp, campsite, tents |
| `ruins` | ruins, ruin, rubble |
| `graves` | graveyard, cemetery, graves, tomb |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |

Ways: `rail` (road, path, trail, rail, railway); `span` (road, path, trail, rail, railway); `trestle` (bridge); `lane` (lane, cobbles); `lane-bridge` (lane, cobbles); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Salt Age

The sea has gone. Wrecks, bones and crystals lie on its white bed, beside red desert.

![The sea has gone. Wrecks, bones and crystals lie on its white bed, beside red desert.](shots/salt-age.webp)

Palettes: Night, Red sun.

For a sky effect: Kites, Blown salt.

| Drawn as | Terrain types |
|---|---|
| `salt` | salt, flats, sea, ocean |
| `brine` | water, brine, river, lake, pool, stream, pond |
| `dust` | sand, beach, shore, desert, dunes |
| `scrub` | grass, plains, plain, field, grassland, meadow, scrub, wasteland, badlands, barren, waste |
| `hills` | hill, hills, highland |
| `thorns` | forest, wood, woods, orchard, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, rock, peak, mesa, stone, cliff, cliffs |
| `camp` | village, hamlet, settlement, camp |
| `paving` | city, paving, plaza, square, street, floor |
| `house` | house, home, shop, inn, tavern, houses, cottage, residential, apartments, building, shops, store, bar, pub, hotel |
| `market` | market, marketplace, bazaar, cargo |
| `spring` | spring, well, fountain |
| `ruins` | ruin, ruins, rubble |
| `beacon` | beacon, lighthouse, mast, tower, spire |
| `lamps` | lamp, lamps, torch |
| `wreck` | wreck, shipwreck, boat, boats, ship, harbour, port, dock, docks, pier |
| `ribs` | bones, ribs, skeleton |
| `crystals` | crystal, crystals |
| `crawler` | crawler, wagon, caravan, train, turtle |
| `town` | town |
| `hold` | castle, palace, hall, keep, fort, temple, shrine, church, chapel, town-hall, manor, government, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `soil` | farm, farmland, crops, wheat, pasture |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `windmill` | mill, windmill |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `graves` | graveyard, cemetery, graves, tomb |
| `cave` | cave, cavern, underground, tunnel |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `ruts` (road, path, trail); `track` (track, bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## Lantern Age

It is always evening here: glowing woods, crystal lamps and glass towers.

![It is always evening here: glowing woods, crystal lamps and glass towers.](shots/lantern-age.webp)

Palettes: Night, Aurora.

For a sky effect: Sky drakes, Motes of light.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, canal, stream, pond |
| `sand` | sand, beach, shore, desert, dunes |
| `grass` | grass, plains, plain, field, grassland |
| `glade` | meadow, garden, orchard |
| `hills` | hill, hills, highland |
| `forest` | forest, wood, woods, jungle, rainforest |
| `plateau` | plateau, bluff, tableland |
| `rock` | mountain, mountains, rock, peak, stone, cliff, cliffs |
| `village` | village, hamlet, settlement |
| `paving` | city, paving, plaza, square, street, floor |
| `house` | house, home, shop, inn, tavern, houses, cottage, residential, apartments, building, shops, store, bar, pub, hotel |
| `fountain` | fountain, well |
| `crystals` | crystal, crystals |
| `ruins` | ruin, ruins, wreck, rubble |
| `sunken` | sunken, drowned |
| `spire` | lighthouse, beacon, mast, temple, shrine, church, chapel, tower, spire |
| `lamps` | lamp, lamps |
| `pod` | airship, airships, train, balloon |
| `town` | town |
| `palace` | castle, palace, hall, keep, town-hall, manor, government, fort, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `boat` | boat, boats, ship, harbour, turtle, port, dock, docks, pier |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `soil` | farm, farmland, crops, wheat, pasture |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `windmill` | mill, windmill |
| `stalls` | market, marketplace |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `camp` | camp, campsite, tents |
| `graves` | graveyard, cemetery, graves, tomb |
| `cave` | cave, cavern, underground, tunnel |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

## High Gardens

Green islands and white courts that hang in a violet sky.

![Green islands and white courts that hang in a violet sky.](shots/high-gardens.webp)

Palettes: Night, Clear noon.

For a sky effect: Herons, Petals.

| Drawn as | Terrain types |
|---|---|
| `sky` | sky, air, void, water, sea, ocean, space |
| `cloud` | cloud, clouds, fog, mist |
| `water` | lake, river, pond, stream, pool, waterfall |
| `sand` | sand, beach, shore, desert, dunes |
| `grass` | grass, plains, plain, field, grassland |
| `flowers` | meadow, flowers, garden |
| `hills` | hill, hills, highland |
| `forest` | forest, wood, woods, orchard, jungle, rainforest |
| `rock` | mountain, mountains, rock, peak, stone, cliff, cliffs |
| `village` | village, hamlet, settlement |
| `paving` | city, paving, plaza, square, street, floor |
| `house` | house, home, shop, inn, tavern, houses, cottage, residential, apartments, building, shops, store, bar, pub, hotel |
| `fountain` | fountain, well |
| `pergola` | pergola, market, marketplace |
| `spire` | tower, spire, lighthouse, beacon, temple, shrine, church, chapel |
| `lamps` | lamp, lamps |
| `glasshouse` | town, glasshouse |
| `court` | castle, palace, hall, keep, town-hall, manor, government, fort, fortress, stronghold, base |
| `gnomon` | gnomon, sundial, monument |
| `skiff` | boat, boats, ship, harbour, airship, airships, port, dock, docks, pier |
| `island` | island, islands |
| `islet` | islet, islets |
| `bushes` | bushes, shrubs, undergrowth, heathland |
| `soil` | farm, farmland, crops, wheat, pasture |
| `marsh` | swamp, marsh, bog, fen, mire, wetland |
| `windmill` | mill, windmill |
| `library` | library, archive, study, school, academy |
| `barracks` | barracks, guard, garrison, outpost |
| `stable` | stable, stables |
| `prison` | prison, jail, dungeon |
| `camp` | camp, campsite, tents |
| `ruins` | ruins, ruin, rubble |
| `graves` | graveyard, cemetery, graves, tomb |
| `cave` | cave, cavern, underground, tunnel |
| `town-wall` | wall, town-wall, rampart, palisade |
| `gatehouse` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).
