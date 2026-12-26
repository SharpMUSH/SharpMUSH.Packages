![China Tiles logo](logo.webp)

# China Tiles

Four pixel tile sets for World maps, from China's history: a palace city in peace and a river valley at war, each with a set of the rooms inside.

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Westmarch=tiles-china/golden-eaves
```

The sets of the land draw the standard terrain types, such as `field`, `beach`, `city` and `tower`, so a map painted for another set can use them. Each also has types of its own, such as `lotus`, `tea` or `red-camp`. For a standard type that one lacks, it draws the nearest it has.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=temple
```

A set of the rooms inside draws walls round the rooms, doors where the exits lead through them, and a little furniture for each kind of room, with open floor for people. Name the kind as the room's terrain, or choose a ground of the set:

```
&ENVIRONMENT here=throne-room
&MAP`TILE here=armoury
```

Each set has the palette `night`, in which windows, lamps and fires light up. To add one of a set's sky effects, name it on the map:

```
&MAP`EFFECT`SKY Westmarch={"kind":"sky","sprite":"lantern"}
```

## Golden Eaves

A palace city with red walls and gold roofs, white marble terraces, a round altar, lotus ponds and tea on the hills.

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
| `garden` | garden, park, moon-gate |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `paving` | street, plaza, square, paving, city |
| `marble` | terrace, court, courtyard |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `hall` | hall, town-hall, manor, government |
| `palace` | palace, castle, fortress, keep, fort, stronghold, base |
| `altar` | altar, monument, observatory |
| `temple` | temple, shrine, church, monastery, chapel |
| `pagoda` | tower, pagoda |
| `arch` | gate, arch |
| `gatehouse` | gatehouse, city-gate, wall |
| `inn` | inn, tavern, pub, hotel, teahouse, bar |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop |
| `library` | library, archive, study |
| `barracks` | barracks, guard, garrison |
| `drum` | drum-tower, bell-tower, clock |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `boat` | boat, boats, ship, harbour, port, dock, docks, pier |

Ways: `road` (road, path, trail); `bridge` (bridge). A road that crosses water becomes a bridge.

## Inner Court

The halls and private rooms of a palace: round gates, red pillars, a gold throne before a carved screen, curtained beds and shelves of porcelain.

![Palace rooms with a gold throne, round tables, shelves of porcelain and a hall with round gates.](shots/inner-court.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby |
| `rug` | rug, carpet |
| `parlour` | parlour, parlor, lounge, sitting-room, tearoom, salon |
| `jade` | jade, green-rug |
| `library` | library, archive |
| `marble` | marble, flagstones |
| `stores` | treasury, vault, cellar, basement, storeroom, storage |
| `boards` | kitchen, scullery, pantry |
| `study` | study, office |
| `bedroom` | bedroom, bedchamber, guest-room, nursery, quarters |
| `bath` | bath, bathroom, washroom, bathhouse |
| `hearth` | hearth, fireplace, smoking-room |
| `throne` | throne, throne-room, audience-hall, court |
| `shrine` | shrine, temple, chapel, altar |
| `dining` | dining, dining-room, ballroom, banquet, feast |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.

## Three Banners

Three armies camp along one river, with blue, green and red banners. Between them lie watchtowers, stakes, a fortress town and red cliffs.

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
| `palisade` | palisade, stakes, defences |
| `battle` | battlefield, ruins, ruin, rubble |
| `watch` | watchtower, lookout, tower |
| `beacon` | beacon, signal-tower, lighthouse |
| `tomb` | tomb, grave, graveyard, cemetery, crypt |
| `rock` | mountain, mountains, peak, stone |
| `gorge` | gorge, cliffs, cliff, canyon, rock |
| `paving` | street, plaza, square, paving, city |
| `town` | town, house, home, houses, cottage, residential, apartments, building |
| `market` | market, marketplace, bazaar |
| `fort` | fortress, fort, castle, keep, stronghold, base |
| `hall` | hall, palace, manor, government, town-hall |
| `gatehouse` | gate, gatehouse, city-gate, wall |
| `inn` | inn, tavern, pub, hotel, teahouse, bar |
| `shop` | shop, store, shops |
| `smithy` | smithy, forge, blacksmith, workshop, armoury |
| `library` | library, archive, study |
| `barracks` | barracks, guard, garrison |
| `stable` | stable, stables |
| `prison` | prison, jail |
| `temple` | temple, shrine, church, monastery, chapel |
| `pagoda` | pagoda, spire, bell-tower |
| `junk` | warship, fleet, junk, ship, harbour, port, dock, docks, pier |
| `raft` | raft, boat, boats, fishing |

Ways: `road` (road, path, trail); `bridge` (bridge). A road that crosses water becomes a bridge.

## War Hall

The inside of a fortress, of stone and heavy timber: a map table with the pieces of three armies, weapon racks, bunks, store rooms and cells.

![Stone rooms with a painted map on a great table, a rack of spears, armour, bookshelves and a cell.](shots/war-hall.webp)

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
| `floor` | hall, hallway, corridor, passage, room, foyer, gallery, lobby, guardroom |
| `boards` | boards, wooden-floor |
| `barracks` | barracks, bedroom, quarters, bedchamber, guest-room |
| `dirt` | dirt, earth-floor |
| `stores` | storeroom, storage, granary, cellar, basement, vault |
| `rug` | rug, carpet |
| `council` | parlour, parlor, lounge, sitting-room, council |
| `armoury` | armoury, armory, arsenal, training-hall |
| `war-room` | war-room, map-room, headquarters, command |
| `study` | study, office |
| `library` | library, archive |
| `kitchen` | kitchen, scullery, pantry |
| `cell` | prison, cell, jail, dungeon |
| `bath` | bath, bathroom, washroom |
| `hearth` | hearth, fireplace, smoking-room |
| `shrine` | shrine, temple, chapel, altar |
| `throne` | throne, throne-room, audience-hall, court |
| `dining` | dining, dining-room, mess, mess-hall, ballroom, banquet |
| `stairs` | stairs, staircase, stairway |
| `door` | door, doorway |
| `side-door` | side-door |
| `front-door` | front-door, entrance, porch |
| `window` | window |
| `wall` | rock, mountain, wall |

Ways: `gravel` (path, road, trail, drive). A road that crosses water becomes a bridge.
