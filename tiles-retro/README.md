![Retro Tiles logo](logo.webp)

# Retro Tiles

Four tile sets with a retro look: a neon coast, a world of glowing lines, a city after dark and the pictures of early home computer games.

To use a set, open a map on the World map page, choose **Edit map**, open the **Map** tab, pick the set under **Tile set and colours**, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-retro/sunset-coast
```

Every set draws all the standard types, such as `field`, `beach`, `city` and `castle`, so a map painted for another set works with these too. A map of rooms works as well: set the terrain and what stands in the room.

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

A palette changes the colours of the whole map. Every set has the palette `night`:

```
&MAP`PALETTE Westmarch=night
```

Each set goes with a portal theme, and you can use it with any other theme:

| Tile set | Portal theme |
|---|---|
| Sunset Coast | Synthwave |
| Light Grid | Lumen Grid, Code Rain |
| Midnight City | Night Metropolis, Calling Card |
| Sixteen Colours | Sierra Nostalgia |

## Sunset Coast

Palms, pink beaches and neon signs on violet meadows, with wireframe mountains on the horizon.

![Sunset Coast in the 2.5D view.](shots/sunset-coast.webp)

After dark:

![Sunset Coast after dark, with lit streets.](shots/sunset-coast-night.webp)

Palettes: `night` (After dark), `tape` (Worn tape).

Pictures for a sky effect: `bird`, `ship`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `void` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops, mall |
| `arcade` | club, arcade, nightclub, casino |
| `diner` | inn, tavern, bar, pub, hotel, diner, restaurant, kitchen |
| `screen` | theatre, theater, cinema, drive-in |
| `villa` | hall, palace, manor, government, villa |
| `institute` | library, archive, study, school, laboratory, lab |
| `chapel` | temple, church, shrine, chapel |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables, gas station |
| `station` | barracks, guard, garrison, police |
| `jail` | prison, jail, cell |
| `keep` | castle, fort, fortress, keep, stronghold, base |
| `lighthouse` | tower, spire, lighthouse |
| `marina` | harbour, harbor, port, dock, docks, pier, marina |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |

## Light Grid

Everything is drawn in glowing lines on black. Its palette `code` turns all of it green, and the sky picture `rain` drops columns of signs.

![Light Grid in the 2.5D view.](shots/light-grid.webp)

With the palette `code`:

![Light Grid in green.](shots/light-grid-code.webp)

Palettes: `night` (Night), `code` (Green code).

Pictures for a sky effect: `rain`, `streak`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `void` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `club` | inn, tavern, bar, pub, hotel, club, kitchen, theatre |
| `hall` | hall, palace, manor, government |
| `archive` | library, archive, study, school, laboratory, lab, server |
| `core` | temple, church, shrine, chapel, core |
| `works` | factory, warehouse, industry, industrial |
| `smithy` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `guard` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `fort` | castle, fort, fortress, keep, stronghold, base |
| `beacon` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |

## Midnight City

A pixel city of stone towers, a clock tower, a casino and bare trees. It is late evening here by day too, and at night the windows light up. Its palette `poster` leaves only black, white, grey and red.

![Midnight City in the 2.5D view.](shots/midnight-city.webp)

At night:

![Midnight City at night.](shots/midnight-city-night.webp)

With the palette `poster`:

![Midnight City in black, white and red.](shots/midnight-city-poster.webp)

Palettes: `night` (After midnight), `poster` (Black, white and red).

Pictures for a sky effect: `blimp`, `crow`, `card`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `sky` | air, sky, cloud, clouds, void, space |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `casino` | casino, club, nightclub |
| `inn` | inn, tavern, bar, pub, hotel, diner, restaurant, kitchen |
| `theatre` | theatre, theater, cinema, opera |
| `hall` | hall, palace, government, courthouse |
| `manor` | manor, mansion, estate |
| `museum` | library, archive, study, museum, school, laboratory, lab |
| `bank` | bank, vault, cellar |
| `precinct` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `cathedral` | temple, church, shrine, chapel, cathedral |
| `works` | factory, warehouse, industry, industrial |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `clock` | tower, spire, clock, clock tower |
| `fort` | castle, fort, fortress, keep, stronghold, base |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, ferry |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, fountain |

## Sixteen Colours

A fairy-tale land in the sixteen colours of early home computers, with a castle, a wizard's tower and a windmill. Three more palettes show it on older screens: four colours, amber and green.

![Sixteen Colours in the 2.5D view.](shots/sixteen-colours.webp)

At night:

![Sixteen Colours at night.](shots/sixteen-colours-night.webp)

Palettes: `night` (Night), `four` (Four colours), `amber` (Amber screen), `green` (Green screen).

Pictures for a sky effect: `gull`, `wyrm`.

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean, stream, pond, swim |
| `sand` | beach, sand, shore, coast |
| `grass` | field, grass, plains, plain, meadow, grassland, pasture, garden, park |
| `sky` | air, sky, cloud, clouds, void, space |
| `waste` | desert, dunes, sandy, wasteland, badlands, barren, waste |
| `ice` | ice, tundra, snow |
| `mire` | swamp, marsh, mire, bog, fen |
| `soil` | farmland, farm, crops, wheat |
| `hills` | hills, hill, highland, plateau |
| `woods` | forest, wood, woods, lightforest, darkforest, thickforest, jungle, rainforest |
| `rock` | rock, stone, cliff, cliffs |
| `mountain` | mountain, mountains, peak |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth |
| `cavern` | underground, catacomb, crypt, tomb, sewer, dungeon |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar |
| `town` | city, town, downtown, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential |
| `shops` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel, kitchen |
| `smithy` | smithy, forge, blacksmith, workshop |
| `stable` | stable, stables, barn, ranch |
| `mill` | windmill, mill |
| `church` | temple, church, shrine, chapel |
| `library` | library, archive, study, school |
| `barracks` | barracks, guard, garrison |
| `prison` | prison, jail, cell |
| `palace` | hall, palace, manor, government |
| `castle` | castle, fort, fortress, keep, stronghold, base |
| `wizard` | tower, spire, wizard tower, laboratory |
| `hut` | witch hut, hut, swamp hut |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `ship` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `circle` | stone circle, standing stones, monument, statue |
| `well` | well, fountain |
| `ring` | mushrooms, fairy ring |
| `sign` | crossroads, signpost |
