![School Life Tiles logo](logo.webp)

# School Life Tiles

Three pixel tile sets for World maps of school life. Each goes with one of the portal's themes, and any of them can be used with any theme.

| Set | Goes with the theme |
|---|---|
| [Rose Academy](#rose-academy) | Shojo |
| [Seaside School](#seaside-school) | Slice of Life |
| [Sports Park](#sports-park) | Sports |

To use a set, open a map on the World map page, choose **Edit map**, open **Tile set and colours** on the **Map** tab, pick the set, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-school/rose-academy
```

The sets draw the standard types, such as `field`, `beach`, `city` and `tower`. For a standard type that a set lacks, it draws the nearest one it has. A type that only one set knows, such as `lifeguard`, stays an empty place in every other set.

Some buildings are large. Paint the same type on four places that form a square, and the set draws one large building there. On a single place it draws a small one.

Paint `road` over water, and it becomes a bridge there. To choose where a bridge stands, paint `bridge`.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=school
```

All the sets have the palette `night`, in which windows and lamps light up. Each set also has pictures for the effect **In the air**, which you add under **Light, weather and sky** on the same tab.

## Rose Academy

A boarding school in cream stone with sea-green roofs, among rose beds, a hedge maze and blossom trees.

![Rose Academy by day.](shots/rose-academy.webp)

At night:

![Rose Academy at night, with lit windows.](shots/rose-academy-night.webp)

Palettes: Night, After school, Manga page.

For the effect **In the air**: Petals, Butterflies.

Large on four places: `academy`.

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
| `academy` | school, academy, university, hall, palace, manor, government, castle, fort, keep |
| `dormitory` | dormitory, dorm, bedroom, quarters, inn, hotel |
| `chapel` | temple, church, shrine, chapel, cathedral |
| `greenhouse` | greenhouse, conservatory, orangery |
| `library` | library, archive, study, museum |
| `music-hall` | theatre, theater, music-hall, ballroom, concert, opera |
| `tea-house` | shop, store, market, shops, cafe, tavern, bar, bakery |
| `tea-terrace` | terrace, tea, picnic |
| `gazebo` | gazebo, pavilion, park, bandstand |
| `rose-garden` | rose-garden, roses, orchard, grove |
| `maze` | maze, labyrinth |
| `fountain` | fountain, well, statue |
| `gate` | gate, gates, entrance |
| `stable` | stable, stables |
| `rowboat` | boat, boats, harbour, harbor, dock, pier |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Seaside School

A small town on a warm coast. The school has a pool and a sports field, and the beach has huts, parasols and a lighthouse.

![Seaside School by day.](shots/seaside-school.webp)

At night:

![Seaside School at night, with lit windows.](shots/seaside-school-night.webp)

Palettes: Night, Summer evening, Rainy day.

For the effect **In the air**: Gulls.

Large on four places: `school`, `pool`, `sports-field`.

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
| `school` | school, academy, university, government, castle, fort, palace, keep |
| `gym-hall` | gym, gymnasium, sports-hall, barracks, training, hall |
| `pool` | pool, swimming-pool, bath, baths |
| `lighthouse` | lighthouse, tower, spire, watchtower |
| `beach-huts` | beach-hut, beach-huts, resort |
| `parasols` | parasol, parasols, sunbathing |
| `lifeguard` | lifeguard, lookout |
| `shops` | shop, store, market, shops, bakery, post-office |
| `cafe` | cafe, tavern, inn, bar, restaurant, diner, hotel |
| `kiosk` | kiosk, stall, ice-cream, booth |
| `bus` | bus, car, cars, vehicle |
| `bus-stop` | bus-stop, station, stop |
| `playground` | playground, park, swings |
| `sports-field` | playing-field, sports-field, arena, stadium, track |
| `clinic` | clinic, hospital, infirmary, surgery |
| `library` | library, museum, archive, theatre, prison |
| `chapel` | temple, church, shrine, chapel |
| `allotment` | allotment, orchard, greenhouse, vegetable-garden |
| `fountain` | fountain, well, statue, monument |
| `boats` | boat, boats, ship, harbour, harbor, dock |
| `pier` | pier, jetty |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).

## Sports Park

A stadium, pitches, courts, a running track and a pool on striped mown grass.

![Sports Park by day.](shots/sports-park.webp)

At night:

![Sports Park at night, with lit windows.](shots/sports-park-night.webp)

Palettes: Night, Evening match, Winter games.

For the effect **In the air**: Streamers.

Large on four places: `stadium`, `ball-park`, `pitch`, `track`, `pool`.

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
| `stadium` | stadium, arena, coliseum, castle, fort, palace, keep |
| `ball-park` | baseball, ball-park, diamond |
| `pitch` | football, soccer, pitch, playing-field, field-of-play |
| `track` | track, running-track, athletics |
| `courts` | basketball, court, courts |
| `tennis` | tennis, tennis-court |
| `pool` | pool, swimming-pool, bath, baths |
| `ice-rink` | ice-rink, rink, ice, skating |
| `skate-park` | skate-park, playground, ramp |
| `gym` | gym, gymnasium, sports-hall, training, dojo, barracks, hall |
| `clubhouse` | clubhouse, tavern, inn, bar, hotel, library, school, academy |
| `stands` | stands, bleachers, crowd, audience |
| `scoreboard` | scoreboard, sign, board |
| `floodlight` | floodlight, floodlights, tower, spire, watchtower |
| `shops` | shop, store, market, shops, cafe, diner |
| `gates` | gate, gates, entrance, ticket-booth, turnstile |
| `trophy` | trophy, statue, monument, museum |
| `fountain` | fountain, well |
| `clinic` | clinic, hospital, physio, infirmary |
| `chapel` | temple, church, shrine, chapel |
| `parking` | parking, car, cars, garage |
| `rowers` | boat, boats, ship, harbour, harbor, dock, pier, rowing |
| `lamp` | lamp, lamps |

Ways: `road` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge).
