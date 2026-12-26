![Anime Tiles logo](logo.webp)

# Anime Tiles

Five pixel tile sets for World maps in anime settings. Each goes with one of the portal's themes, and any of them can be used with any theme.

| Set | Goes with the theme |
|---|---|
| [Ribbon City](#ribbon-city) | Magical Girl |
| [Encore District](#encore-district) | Idol |
| [Tournament Lands](#tournament-lands) | Shonen |
| [Ranger Country](#ranger-country) | Wild Tamer |
| [Data Land](#data-land) | Data Partner |

To use a set, open a map on the World map page, choose **Edit map**, open **Tile set and colours** on the **Map** tab, pick the set, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-anime/ribbon-city
```

The sets draw the standard types, such as `field`, `beach`, `city` and `tower`. For a standard type that a set lacks, it draws the nearest one it has. A type that only one set knows, such as `paddock`, stays an empty place in every other set.

Some buildings are large. Paint the same type on four places that form a square, and the set draws one large building there. On a single place it draws a small one.

Paint `road` over water, and it becomes a bridge there. To choose where a bridge stands, paint `bridge`.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=school
```

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Ribbon City

A pastel town by a lilac sea, with a moon clock, a palace, a Ferris wheel and shops shaped like cakes.

![Ribbon City by day.](shots/ribbon-city.webp)

At night:

![Ribbon City at night, with lit windows.](shots/ribbon-city-night.webp)

Palettes: Night, Sunset.

For the effect **In the air**: Hearts and petals, Falling stars.

Large on four places: `moon-clock`, `palace`, `wheel`, `school`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `moon-clock` | clock, clocktower, tower, spire, monument |
| `palace` | castle, palace, fort, keep, hall, manor, government |
| `wheel` | fairground, funfair, amusement, carnival, wheel |
| `shops` | shop, store, market, shops, bakery, cafe, inn, tavern, bar |
| `carousel` | carousel, park, playground |
| `fountain` | fountain, well, wishing-well |
| `school` | school, academy, library, archive, university |
| `observatory` | observatory, planetarium, laboratory |
| `moon-gate` | gate, portal, temple, church, shrine, chapel |
| `crystals` | crystal, crystals |
| `swan` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |
| `balloons` | balloon, balloons, sky, air |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Encore District

A concert district in indigo and violet. It has a domed arena, an open-air stage, clubs, studios and screens that move.

![Encore District by day.](shots/encore-district.webp)

At night:

![Encore District at night, with lit windows.](shots/encore-district-night.webp)

Palettes: Night, Daytime show, Last song.

For the effect **In the air**: Confetti.

Large on four places: `dome`, `open-stage`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `dome` | arena, dome, stadium, hall, castle, fort, palace, keep |
| `open-stage` | stage, concert, open-air, festival, bandstand |
| `hotel` | hotel, inn, tower, skyscraper, dormitory |
| `live-house` | club, tavern, bar, pub, nightclub, live-house |
| `shops` | shop, store, market, shops, cafe |
| `dance-studio` | dance, gym, dojo, training, barracks |
| `studio` | studio, office, school, academy, laboratory, government |
| `theatre` | theatre, theater, cinema, library, museum, opera |
| `ticket-booth` | ticket-booth, booth, kiosk, stall, gate |
| `stalls` | stalls, fair, bazaar |
| `screen` | screen, billboard, sign, statue, monument |
| `fountain` | fountain, well, park |
| `crowd` | crowd, audience, fans |
| `hall` | temple, church, shrine, chapel, wedding |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Tournament Lands

Fighting grounds drawn like a printed comic, in black, white, grey dots and one red. It has a coliseum, a ring, a dojo and stone pillars.

![Tournament Lands by day.](shots/tournament-lands.webp)

At night:

![Tournament Lands at night, with lit windows.](shots/tournament-lands-night.webp)

Palettes: Night, Old paper, Final round.

For the effect **In the air**: Leaves, Red sparks.

Large on four places: `arena-ring`, `coliseum`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `arena-ring` | arena, ring, battle, battlefield, duel |
| `coliseum` | coliseum, stadium, castle, fort, palace, keep |
| `dojo` | dojo, school, academy, training, barracks, gym |
| `tower` | tower, spire, watchtower, trial |
| `waterfall` | waterfall, falls |
| `training-posts` | training-ground, drill, practice |
| `pillars` | canyon, mesa, pillars, badlands, wasteland |
| `crater` | crater, ruins, ruin |
| `split-rock` | boulder, split-rock, landmark, statue, monument |
| `gate` | gate, entrance, portal |
| `shops` | shop, store, market, shops, tavern, inn, smithy, forge, cafe |
| `medic` | clinic, hospital, infirmary, camp, tent |
| `temple` | temple, shrine, church, library |
| `fortress` | fortress, lair, hideout, prison, stronghold |
| `scoreboard` | scoreboard, sign, board |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `banner` | banner, banners, lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Ranger Country

Sunny country with tall grass, nests and paddocks, and the lodge, lookout and hatchery of the rangers who work there.

![Ranger Country by day.](shots/ranger-country.webp)

At night:

![Ranger Country at night, with lit windows.](shots/ranger-country-night.webp)

Palettes: Night, Late sun, Morning mist.

For the effect **In the air**: Floating seeds, Dragonflies.

Large on four places: `lodge`, `paddock`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `lodge` | lodge, castle, hall, government, fort, palace, keep, town-hall |
| `lookout` | lookout, tower, spire, watchtower, lighthouse |
| `paddock` | paddock, pen, corral, ranch |
| `hatchery` | hatchery, nursery, temple, church, shrine, chapel |
| `nests` | nest, nests, eggs |
| `burrows` | burrow, burrows, den, warren |
| `berries` | berries, orchard, berry-orchard, grove |
| `tents` | camp, tent, tents, campsite |
| `supply` | shop, store, market, shops, supply, tavern, inn, bar |
| `animal-doctor` | clinic, hospital, infirmary, animal-doctor |
| `field-station` | laboratory, library, school, academy, field-station, observatory, museum |
| `stable` | stable, stables, barn |
| `training-ring` | arena, training, training-ground, barracks, ring, practice |
| `hot-spring` | hot-spring, spring, bath, baths, fountain, well |
| `cave` | cave, cavern, grotto, mine, dungeon, prison |
| `old-stones` | ruins, ruin, monument, statue, standing-stones |
| `gate` | gate, gates, entrance |
| `signpost` | signpost, sign, notice-board |
| `tall-grass` | tall-grass, long-grass, reeds, savanna |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps, lantern |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Data Land

A country made of data. The grass is a grid, the trees are cubes, and code runs down the rivers.

![Data Land by day.](shots/data-land.webp)

At night:

![Data Land at night, with lit windows.](shots/data-land-night.webp)

Palettes: Night, Amber screen, System error.

For the effect **In the air**: Loose bits.

Large on four places: `data-core`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, sea, ocean, river, lake, stream, pond |
| `sand` | beach, sand, shore, desert, dunes |
| `grass` | field, grass, plains, plain, grassland, pasture |
| `meadow` | meadow, garden, flowers, flowerbed |
| `soil` | farmland, farm, crops |
| `hills` | hills, hill, highland |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, peak, rock, stone, cliff |
| `bushes` | bushes, shrubs, undergrowth, hedge |
| `paving` | city, street, square, plaza, paving, floor |
| `houses` | town, village, settlement, home, house, houses, cottage, residential, apartments |
| `data-core` | castle, palace, fort, keep, government, core, data-core, hall |
| `server-towers` | server, tower, spire, skyscraper, watchtower, lighthouse, archive, library |
| `portal` | portal, gate, gates, temple, church, shrine, chapel |
| `firewall` | firewall, fortress, barracks, stronghold, wall |
| `antenna` | antenna, laboratory, school, academy, relay, observatory |
| `shops` | shop, store, market, shops, tavern, inn, bar, cafe, smithy, forge |
| `repair` | clinic, hospital, infirmary, repair |
| `quarantine` | prison, quarantine, jail, dungeon |
| `arena` | arena, ring, training, stadium, dojo, theatre |
| `glitch` | glitch, ruins, ruin, wasteland, badlands, corrupted, swamp |
| `cubes` | cube, cubes, crystal, crystals, statue, monument |
| `fountain` | fountain, well, park |
| `data-farm` | data-farm, orchard, greenhouse |
| `boat` | boat, boats, ship, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).
