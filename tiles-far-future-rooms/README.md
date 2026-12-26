![Far Future Room Tiles logo](logo.webp)

# Far Future Room Tiles

Seven pixel tile sets for the inside of buildings, ships and stations. Each one matches an outdoor set of [Far Future Tiles](../tiles-far-future/), in the same materials and colours. Neither package needs the other.

| Indoor set | Outdoor set |
|---|---|
| [Grey Reach Rooms](#grey-reach-rooms) | Grey Reach |
| [Storm Road Rooms](#storm-road-rooms) | Storm Road |
| [Proving Grounds Rooms](#proving-grounds-rooms) | Proving Grounds |
| [Quiet City Rooms](#quiet-city-rooms) | Quiet City |
| [Sleeping Stones Rooms](#sleeping-stones-rooms) | Sleeping Stones |
| [Deep Dunes Rooms](#deep-dunes-rooms) | Deep Dunes |
| [Warship Rooms](#warship-rooms) | Plotting Table |

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Guardhouse=tiles-far-future-rooms/grey-reach-rooms
```

Give each room a terrain type, and the set draws its floor and furniture. Exits get doors, and outer walls get windows:

```
&ENVIRONMENT here=quarters
```

Rooms of one kind that an exit joins become one large room. Quarters, inns, shops and prison cells stay apart.

## Terrain types

All the sets have the same types.

| Drawn as | Terrain types |
|---|---|
| `outside` | space, void, vacuum, outside |
| `floor` | corridor, passage, room, hall, plaza, street, deck, concourse |
| `soft` | quarters, cabin, bedroom, home |
| `study` | office, study, lounge |
| `clean` | medbay, infirmary, hospital, clinic |
| `machine` | workshop, engineering, engine, maintenance, industrial, smithy |
| `garden` | garden, farm, hydroponics, park, arboretum |
| `carpet` | foyer, observation |
| `tiled` | tiled-floor |
| `grating` | service, loading |
| `lab` | lab, laboratory, science |
| `library` | library, archive, school |
| `command` | command, bridge, control, operations, throne |
| `power` | power, reactor, core |
| `hangar` | hangar, bay, garage, landing |
| `assembly` | assembly, council, auditorium, theatre, court |
| `cargo` | cargo, storage, warehouse, hold |
| `mess` | mess, restaurant, cafe, galley, kitchen |
| `bar` | bar, inn, tavern, shop, market, club |
| `gate` | airlock, gate, port, dock, entrance |
| `lift` | lift, elevator, stairs |
| `brig` | prison, brig, cell, jail |
| `armoury` | armoury, armory, barracks, lockers |
| `shrine` | temple, shrine, chapel, memorial |
| `bath` | bath, washroom, showers |
| `pool` | water, pool, bay-water, canal |
| `door` | door, doorway, hatch |
| `side-door` | side-door |
| `window` | window, porthole |
| `wall` | wall, mountain, rock, bulkhead, hull |

On a painted map, these types have a large picture where four places in a square have the type: `command`, `power`, `hangar`, `assembly`. On a map of rooms, they get small furniture.

`path` draws a lit strip in the floor.

Each set has the palettes Alarm and Lights out.

## Grey Reach Rooms

Concrete and grating with yellow stripes, cage lifts and a heavy loader.

![Rooms drawn with Grey Reach Rooms.](shots/grey-reach-rooms.webp)

## Storm Road Rooms

The inside of a land ship: pale walls with a green line, bunks, a clinic and a loader.

![Rooms drawn with Storm Road Rooms.](shots/storm-road-rooms.webp)

## Proving Grounds Rooms

Team rooms in red and teal, with weapon racks and a launch pad.

![Rooms drawn with Proving Grounds Rooms.](shots/proving-grounds-rooms.webp)

## Quiet City Rooms

Halls that grass and trees have entered, with tall shelves and an old machine asleep under leaves.

![Rooms drawn with Quiet City Rooms.](shots/quiet-city-rooms.webp)

## Sleeping Stones Rooms

Slate halls cut with lines of light, with a throne, a floating crystal and a stone machine in its niche.

![Rooms drawn with Sleeping Stones Rooms.](shots/sleeping-stones-rooms.webp)

## Deep Dunes Rooms

Thick pale stone, woven carpets, cushions and jars, with a throne, a basin of water and a parked flyer.

![Rooms drawn with Deep Dunes Rooms.](shots/deep-dunes-rooms.webp)

## Warship Rooms

The inside of the warship that holds the chart table: steel, brass and red light, with a gun turret and a boiler.

![Rooms drawn with Warship Rooms.](shots/plotting-table-rooms.webp)
