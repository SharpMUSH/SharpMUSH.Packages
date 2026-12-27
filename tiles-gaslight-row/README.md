![Gaslight Row logo](logo.webp)

# Gaslight Row Tiles

A foggy city of brick terraces, with a railway terminus, a hospital and a private club, and a second set for indoors: a seance room, a laboratory and a detective's rooms. Both sets go with the Gaslight Occult theme and work under any other theme too.

![Gaslight Row by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Gaslight Row**, then choose **Review and apply**. For the inside of a building, pick **Gaslight Row Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-gaslight-row/gaslight-row
&MAP`TILES <map>=tiles-gaslight-row/gaslight-row-indoors
```

## Town and land

`gaslight-row` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The park is a ground of its own, with flower beds, lamps and a bandstand. Two places by two make the large picture of `theatre`, of `castle` (a mansion behind railings) and of `stones` (the ring). One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Gaslight Row.](shots/rooms.webp)

### Famous places

These words draw places that suit the Gaslight Occult theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `terminus` | The railway terminus with its clock |
| `hospital` | The royal hospital |
| `college` | A college with tall windows |
| `club` | A private club |
| `apothecary` | An apothecary shop |
| `laboratory` | A workshop tower that draws lightning |
| `works` | The gas works |
| `circus` | A striped circus tent |
| `fire-brigade` | The fire brigade with its watch tower |
| `counting-house` | An office with rows of windows |

![The famous places of Gaslight Row on a map of rooms.](shots/places.webp)

### Streets

An exit is an ordinary street. Set `alley` or `avenue` on it for a narrow or a wide one, and set the distance between rooms to 6 or 8 to leave space for more houses:

```
&ENVIRONMENT East=avenue
&MAP`SPACING <map>=6
```

Houses turn their fronts to the street beside them.

### Buildings you can enter

Rooms can stand inside the town. Give each one the terrain `inside`, and say what it is for as its landmark:

```
&ENVIRONMENT here=inside
&MAP`LANDMARK here=seance
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `gaslight-row-indoors`.

![A walled town in Gaslight Row with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Gaslight Row with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Gaslight Row in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Gaslight Row in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`gaslight-row-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Gaslight Row Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=seance
```

Besides `seance`, `laboratory`, `museum` and `observatory`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and museum rooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | A ticket window under an arch, and an iron bench |
| `mews` | Horses in stalls, and harness on the wall |
| `detective` | A board of clues, an armchair and a violin |
| `apothecary` | Drawers, bottles and scales |
| `relic-vault` | Sealed relics and a ritual circle |
| `club` | Billiards and cards |

`classroom`, `stage` and `armoury` work in this set too. On a painted map, two places by two of `relic-vault`, `club` and `stage` make a larger picture.

![Rooms of this setting in Gaslight Row Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `stable`, `mill`, `tower`, `laboratory`, `restaurant`, `warehouse`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Gaslight Row.](shots/town-rooms.webp)

![Gaslight Row Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

## Palettes

In `night`, windows and lamps light up.

![Gaslight Row at night.](shots/night.webp)

![Gaslight Row Indoors at night.](shots/indoors-night.webp)

| Palette | In `gaslight-row` | In `gaslight-row-indoors` |
|---|---|---|
| `night` | Night | Night |
| `fog` | Yellow fog |  |
| `ectoplasm` | Ectoplasm | Ectoplasm |
| `candlelight` |  | Candlelight |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add moths and spirits to the air over the map.

## Terrain types

In `gaslight-row`:

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, stream, lake, sea, ocean, pond |
| `sand` | sand, beach, shore, coast |
| `grass` | grass, plains, plain, field, grassland, meadow, pasture |
| `hills` | hills, hill, plateau, highland |
| `forest` | forest, wood, woods, lightforest, darkforest, thickforest, taiga |
| `rock` | mountain, mountains, peak, rock, stone, cliff, cliffs |
| `flowers` | flowers, flowerbed, wildflowers, heath |
| `bushes` | bushes, shrubs, scrub, undergrowth, heathland |
| `paving` | city, street, square, plaza, paving |
| `park` | park, garden, gardens, square-garden |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, apartments, building |
| `shop` | shop, store, market, shops |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | smithy, forge, blacksmith, workshop |
| `seance` | seance, medium, fortune-teller, occult |
| `museum` | library, archive, study, museum |
| `town-hall` | hall, government, town-hall, court |
| `constabulary` | barracks, guard, garrison, police |
| `gaol` | prison, jail, cell, asylum |
| `observatory` | tower, spire, observatory, lighthouse |
| `church` | temple, church, chapel, shrine, cathedral, abbey |
| `mews` | stable, stables |
| `underground` | cave, cavern, tunnel, underground, sewer, subway |
| `theatre` | theatre, opera, music-hall |
| `mansion` | castle, palace, manor, fort, fortress, keep, stronghold, base, estate, lodge |
| `stones` | stones, stone-circle, henge, ritual, crystal, crystals |
| `graveyard` | graveyard, cemetery, graves, barrow |
| `vault` | crypt, tomb, catacomb, mausoleum, dungeon |
| `ruins` | ruins, ruin, rubble |
| `glasshouse` | greenhouse, glasshouse, conservatory |
| `bandstand` | bandstand, pavilion |
| `fountain` | fountain, well, statue, monument |
| `cab` | cab, carriage, coach |
| `wharf` | harbour, harbor, port, dock, docks, pier |
| `barge` | boat, ferry, ship |
| `lamps` | lamp, lamps |
| `crops` | farmland, farm, crops, wheat, allotment |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `terminus` | station, terminus, railway-station, train |
| `college` | school, university, academy, college |
| `hospital` | hospital, clinic, infirmary, morgue |
| `club` | restaurant, cafe, club, chophouse |
| `apothecary` | healer, apothecary, herbalist, chemist |
| `works` | factory, works, warehouse, mill, industry |
| `laboratory` | laboratory, lab, workshop-tower |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `circus` | arena, stadium, circus, big-top |
| `fire-brigade` | fire-station, fire-brigade |
| `counting-house` | office, offices, bank, counting-house |
| `town-wall` | wall, town-wall, railings, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `street` (road, path, trail); `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `gaslight-row-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | outside, garden, grass, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers, conservatory, greenhouse |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `stars` | planetarium |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home |
| `dining` | dining, dining-room, banquet, restaurant, cafe |
| `cellar` | cellar, vault, basement, storage, storeroom, warehouse, cave |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `smithy` | smithy, workshop, forge, blacksmith, factory, mill, works |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `seance` | seance, ritual, occult |
| `laboratory` | laboratory, lab, morgue |
| `museum` | museum, exhibit, trophy-room |
| `observatory` | observatory, astronomy, tower, lighthouse |
| `detective` | detective, consulting-room, investigation, evidence, police |
| `apothecary` | apothecary, herbalist, pharmacy, chemist |
| `vault` | occult-vault, relic-vault, ritual-vault, crypt |
| `club-room` | club, clubroom, billiard-room, games-room |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena, music-hall |
| `armoury` | armoury, armory, gunsmith, weapon-room |
| `waiting-room` | waiting-room, station, terminus, ticket-office, underground |
| `mews` | stable, stables, mews |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
