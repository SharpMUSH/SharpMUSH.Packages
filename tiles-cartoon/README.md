![Cartoon Tiles logo](logo.webp)

# Cartoon Tiles

Three tile sets that draw a World map like a cartoon: a printed comic, an early film cartoon and a 1980s adventure cartoon.

To use a set, open a map on the World map page, choose **Edit map**, open the **Map** tab, pick the set under **Tile set and colours**, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-cartoon/comic-city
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
| Comic City | Comic Book |
| Silver Screen | Rubber Hose |
| Star Kingdom | 80s Cartoon |

## Comic City

A bright city in thick ink lines, shaded with printed dots. It has skyscrapers, a diner, a theatre, a police station, a hospital, an observatory and a dark castle in the mountains.

![Comic City in the 2.5D view.](shots/comic-city.webp)

At night the windows and street lamps light up:

![Comic City at night, with lit windows and street lamps.](shots/comic-city-night.webp)

Palettes: `night` (Night), `newsprint` (Newsprint).

Pictures for a sky effect: `gull`, `plane`.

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
| `lot` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb, suburbs |
| `shops` | shop, store, market, shops, mall |
| `diner` | inn, tavern, bar, pub, hotel, diner, restaurant, kitchen |
| `theatre` | theatre, theater, cinema, club |
| `cityhall` | hall, palace, manor, government, courthouse |
| `museum` | library, archive, study, museum |
| `bank` | bank, vault, cellar |
| `police` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell, brig |
| `lab` | laboratory, lab, science |
| `hospital` | hospital, clinic |
| `church` | temple, church, shrine, chapel |
| `school` | school, university |
| `works` | factory, warehouse, industry, industrial |
| `garage` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `lair` | castle, fort, fortress, keep, stronghold, base, lair |
| `observatory` | tower, spire, observatory |
| `lighthouse` | lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, fountain |

## Silver Screen

A land in black, white and grey with a little dark red. The houses lean, and some houses and mountains have faces. Trees, houses and boats sway and bounce as if to music.

![Silver Screen in the 2.5D view.](shots/silver-screen.webp)

At night:

![Silver Screen at night.](shots/silver-screen-night.webp)

Palettes: `night` (Night), `tinted` (Amber tint).

Pictures for a sky effect: `notes`, `tunes`.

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
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `club` | club, jazz club, nightclub, dance hall |
| `piano` | stage, music, bandstand |
| `inn` | inn, tavern, bar, pub, hotel, restaurant, kitchen |
| `theatre` | theatre, theater, cinema |
| `hall` | hall, palace, manor, government |
| `library` | library, archive, study, school |
| `police` | barracks, guard, garrison, police |
| `prison` | prison, jail, cell |
| `church` | temple, church, shrine, chapel |
| `works` | factory, warehouse, industry, industrial |
| `smithy` | smithy, forge, blacksmith, workshop, garage |
| `barn` | stable, stables, barn, ranch |
| `mill` | windmill, mill |
| `haunt` | castle, fort, fortress, keep, stronghold, haunted house, haunted, base |
| `lighthouse` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship, riverboat |
| `ruins` | ruins, ruin, rubble |

## Star Kingdom

Domed houses, rainbow bridges, crystal mountains and pink woods. It has a rocket, a giant robot, a white castle and a fortress of crystal.

![Star Kingdom in the 2.5D view.](shots/star-kingdom.webp)

At night:

![Star Kingdom at night.](shots/star-kingdom-night.webp)

Palettes: `night` (Night), `storm` (Violet storm).

Pictures for a sky effect: `comet`, `horse`.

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
| `space` | air, sky, cloud, void, space |
| `lava` | lava, magma |
| `volcano` | volcano |
| `cave` | cave, cavern, tunnel, mine |
| `crystal` | crystal, crystals |
| `paving` | plaza, square, paving, street-market, inside, indoors, room, floor, corridor, bedroom, bath, cellar, metal |
| `cars` | parking, lot |
| `flats` | city, town, downtown, apartments, offices, building |
| `houses` | village, settlement, hamlet, home, house, houses, cottage, residential, suburb |
| `shops` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel, restaurant, kitchen |
| `hall` | hall, palace, manor, government |
| `library` | library, archive, study, school, observatory |
| `lab` | laboratory, lab, science, factory |
| `barracks` | barracks, guard, garrison |
| `prison` | prison, jail, cell |
| `temple` | temple, church, shrine, chapel |
| `smithy` | smithy, forge, blacksmith, workshop, garage, stable, stables |
| `rocket` | spaceport, launch pad, rocket, hangar |
| `robot` | robot, giant robot, mecha |
| `castle` | castle, keep |
| `fortress` | fort, fortress, stronghold, base, lair |
| `tower` | tower, spire, lighthouse |
| `dock` | harbour, harbor, port, dock, docks, pier |
| `boat` | boat, boats, ship |
| `ruins` | ruins, ruin, rubble |
| `statue` | statue, monument, sword |
