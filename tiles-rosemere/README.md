![Rosemere logo](logo.webp)

# Rosemere Tiles

A lakeside town of pastel houses, with a wedding arch, an orangery and a vineyard, and a second set for indoors: a ballroom, a restaurant, a bridal room and a tea room. Both sets go with the Romance theme and work under any other theme too.

![Rosemere by day.](shots/day.webp)

To use it, open a map on the World map page and choose **Edit map**. On the **Map** tab, open **Tile set and colours**, pick **Rosemere**, then choose **Review and apply**. For the inside of a building, pick **Rosemere Indoors**. In the game, name the set on the map:

```
&MAP`TILES <map>=tiles-rosemere/rosemere
&MAP`TILES <map>=tiles-rosemere/rosemere-indoors
```

## Town and land

`rosemere` draws land, water, streets and buildings, such as `field`, `beach`, `city` and `tower`. For a standard type it has no picture of, such as `lava` or `kitchen`, it draws the nearest one it has. Paint `road` over water and it becomes a bridge.

The garden is a ground of its own, with flower beds and rose arbours. Farmland is lavender. Two places by two of `manor` make the great house, and two by two of `ballroom` make the ballroom. One place alone gets a smaller picture.

On a map of rooms, set the terrain and what stands in the room:

```
&ENVIRONMENT here=city
&MAP`LANDMARK here=inn
```

![A map of rooms in Rosemere.](shots/rooms.webp)

### Famous places

These words draw places that suit the Romance theme. Set one as a room's landmark, or paint it on a painted map.

| Word | What it draws |
|---|---|
| `wedding` | A rose arch with rows of seats |
| `orangery` | A glass orangery |
| `academy` | The academy |
| `patisserie` | A cake shop |
| `halt` | A small railway halt |
| `vineyard` | Rows of vines |
| `healer` | A herbalist's cottage |
| `water-mill` | A water mill with its wheel |
| `riding-ring` | A riding ring with horses |
| `perfumery` | A perfume maker with a glass wing |

![The famous places of Rosemere on a map of rooms.](shots/places.webp)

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
&MAP`LANDMARK here=ballroom
```

Rooms that exits join share one roof. It comes off the building the player is in, and the rooms are drawn with `rosemere-indoors`.

![A walled town in Rosemere with one building open.](shots/buildings.webp)

### Town walls and hills

Make a room at the edge of the town a gate, and a wall goes around the whole town:

```
&ENVIRONMENT here=gatehouse
```

On a painted map, paint `wall` around the town. It can run straight or at a slant. Where a road crosses it there is a gate, where a river crosses it the water runs through an arch, and `wall-tower` adds a tower. Land with a height gets a cliff at its edge, and a road can climb it.

![A painted town in Rosemere with a wall, next to a hill.](shots/walls.webp)

### The 2.5D and 3D views

The 2.5D view shows the same pictures standing up:

![Rosemere in the 2.5D view.](shots/slant.webp)

In the 3D view you can turn the map. Buildings and town walls are solid there, with sides and a back. Trees, rocks and boats stay flat and turn towards you.

![A town in Rosemere in the 3D view, seen from a corner.](shots/solid.webp)

## Indoors

`rosemere-indoors` draws a building from its rooms: walls, doors, windows, and the furniture for each kind of room. The furniture is drawn for this setting.

![The rooms of a building in Rosemere Indoors.](shots/indoors.webp)

Set what a room is for as its terrain:

```
&ENVIRONMENT here=ballroom
```

Besides `ballroom`, `conservatory`, `tea-room` and `dressing`, it has the usual rooms, such as `bedroom`, `kitchen`, `library` and `prison`. Halls, libraries and ballrooms next to each other become one large room when an exit joins them. Bedrooms, shops and cells stay apart. A room with no terrain is an empty floor. `garden` is outside, and an exit from there to a room gets a front door.

### Rooms of this setting

| Word | What it draws |
|---|---|
| `waiting-room` | A ticket booth with a pink roof, and a bench with heart backs |
| `stable` | White horses, and saddles on a rail |
| `mill-room` | A water wheel, millstones and sacks of flour |
| `perfumery` | A copper still and shelves of bottles |
| `smithy` | A forge under an arch, and an anvil |
| `bridal-suite` | A screen, a canopy bed and roses |
| `art-gallery` | Paintings and a statue |
| `restaurant` | Laid tables and a cake trolley |
| `writing-room` | Writing desks and a sofa |

`classroom` and `stage` work in this set too. On a painted map, two places by two of `stage` make a larger picture.

![Rooms of this setting in Rosemere Indoors.](shots/inside.webp)

### Rooms for the places in town

The word for a place in town also works for the room inside it. In this set `home`, `school`, `station`, `stable`, `mill`, `tower`, `laboratory`, `healer`, `restaurant`, `factory` and `police` each draw a furnished room.

![Rooms for the places in a town in Rosemere.](shots/town-rooms.webp)

![Rosemere Indoors in the 2.5D view.](shots/indoors-slant.webp)

## Stairs

Both sets draw stairs in a room that has an exit named `Up` or `Down`. Upstairs, the places without a room are empty, so the floor below shows through.

## Palettes

In `night`, windows and lamps light up.

![Rosemere at night.](shots/night.webp)

![Rosemere Indoors at night.](shots/indoors-night.webp)

| Palette | In `rosemere` | In `rosemere-indoors` |
|---|---|---|
| `night` | Evening | Candlelight |
| `sunset` | Sunset | Sunset |
| `moonlight` | Moonlight | Moonlight |

To keep a map in one palette, name it:

```
&MAP`PALETTE <map>=night
```

Under **Light, weather and sky** on the same tab you can add butterflies and doves to the air over the map.

## Terrain types

In `rosemere`:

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
| `garden` | park, garden, gardens, rose-garden |
| `village` | town, village, settlement, hamlet |
| `house` | home, house, houses, cottage, residential, building |
| `shop` | shop, store, market, shops, florist, tearoom |
| `inn` | inn, tavern, bar, pub, hotel |
| `smithy` | smithy, forge, blacksmith, workshop |
| `chapel` | temple, church, chapel, shrine, cathedral |
| `library` | library, archive, study, museum |
| `town-hall` | hall, government, town-hall, court |
| `theatre` | theatre, opera, music-hall |
| `gatehouse` | barracks, guard, garrison, police |
| `lockup` | prison, jail, cell, dungeon |
| `rose-tower` | tower, spire |
| `stable` | stable, stables, mews |
| `manor` | castle, palace, manor, fort, fortress, keep, stronghold, villa, estate |
| `ballroom` | ballroom, dance-hall, gala |
| `gazebo` | gazebo, pavilion, bandstand |
| `maze` | maze, hedge-maze, labyrinth |
| `folly` | ruins, ruin, folly |
| `graveyard` | graveyard, cemetery, graves, crypt |
| `grotto` | cave, cavern, tunnel, underground, grotto |
| `fountain` | fountain, well, statue, monument |
| `carriage` | carriage, cab, coach |
| `landing` | harbour, harbor, port, dock, docks, pier, landing |
| `swans` | swans, swan |
| `rowing-boat` | boat, boats, ferry, ship |
| `lamps` | lamp, lamps |
| `lavender` | farmland, farm, crops, wheat, lavender |
| `house-north` | house-north |
| `house-east` | house-east |
| `house-west` | house-west |
| `patisserie` | restaurant, cafe, patisserie, bakery, tea-room |
| `academy` | school, academy, university, college |
| `orangery` | greenhouse, conservatory, orangery |
| `wedding-arch` | wedding, altar, arch, ceremony |
| `halt` | station, terminus, halt, train |
| `vineyard` | vineyard, winery, vines |
| `healer` | healer, apothecary, herbalist, hospital, clinic |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `water-mill` | mill, watermill, windmill, water-mill |
| `riding-ring` | arena, stadium, riding-ring |
| `perfumery` | laboratory, factory, perfumery |
| `town-wall` | wall, town-wall, garden-wall, rampart |
| `town-gate` | gatehouse, city-gate, gate |
| `wall-tower` | wall-tower, turret, watchtower |

Ways: `lane` (road, path, trail); `span` (road, path, trail); `bridge` (bridge); `alley` (alley); `avenue` (avenue, boulevard); `alley-bridge` (alley); `avenue-bridge` (avenue, boulevard).

In `rosemere-indoors`:

| Drawn as | Terrain types |
|---|---|
| `yard` | garden, grass, outside, plains, field, park, yard |
| `fountain` | fountain, water, pond, well |
| `maze` | maze, hedge, forest, bushes |
| `beds` | flowers |
| `hall` | inside, indoors, room, floor, corridor, hallway, passage, side-door |
| `plain-floor` | plain-floor |
| `rug` | carpet, rug |
| `tin` | tiles |
| `stone` | cobbles |
| `marble` | marble |
| `glass-tiles` | terrace |
| `bedroom` | bedroom, quarters, bedchamber, guest-room, nursery |
| `kitchen` | kitchen, scullery, pantry, galley |
| `bath` | bath, bathroom, washroom, laundry |
| `library` | library, archive, reading-room |
| `study` | study, office, police |
| `parlour` | parlour, parlor, lounge, drawing-room, sitting-room, common-room, home |
| `dining` | dining, dining-room, banquet |
| `cellar` | cellar, vault, basement, storage, storeroom, warehouse, vineyard, winery, cave |
| `prison` | prison, jail, cell, brig |
| `shop` | shop, store, market |
| `inn` | inn, tavern, bar, pub, hotel, saloon |
| `temple` | temple, chapel, church, shrine |
| `barracks` | barracks, bunkroom, dormitory, guard, garrison, fire-station |
| `infirmary` | infirmary, clinic, hospital, surgery, ward, medbay, healer, apothecary |
| `hearth` | hearth, fireplace, smoking-room |
| `stairs` | stairs, staircase, stairway, stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |
| `ballroom` | ballroom, music, music-room, dance, gala |
| `tea-room` | tea-room, cafe, bakery |
| `dressing` | dressing, dressing-room, boudoir, tailor |
| `glasshouse` | conservatory, greenhouse, winter-garden, florist |
| `bridal` | bridal-suite, honeymoon, suite, royal-bedroom |
| `picture-room` | museum, art-gallery, picture-room, exhibit |
| `restaurant` | restaurant, bistro, terrace-dining |
| `writing-room` | writing-room, letters, correspondence, tower, rose-tower |
| `classroom` | classroom, schoolroom, lecture-hall, school |
| `stage` | stage, theatre, auditorium, playhouse, arena, opera |
| `waiting-room` | waiting-room, station, halt, ticket-office |
| `stable` | stable, stables, mews |
| `mill-room` | mill, watermill, mill-room |
| `perfumery` | perfumery, laboratory, factory, still-room |
| `smithy` | smithy, forge, blacksmith, workshop |
| `foyer` | hall, foyer, lobby, gallery, entrance-hall |

Ways: `drive` (path, road, trail, drive); `runner` (path, road, trail, drive).
