![Far Future Room Tiles logo](logo.webp)

# Far Future Room Tiles

Seven pixel tile sets for the inside of buildings, ships and stations. Each one matches an outdoor set of [Far Future Tiles](../tiles-far-future/), in the same materials and colours. Neither package needs the other. The rooms of [Far Future Street Tiles](../tiles-far-future-streets/) are drawn by the sets in this one.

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

Rooms of one kind that an exit joins become one large room. Quarters, inns, shops and prison cells stay apart. Furniture stands along the walls, so the middle of a room is free for the people in it.

An exit to a room on another level of the map is drawn as stairs.

## Terrain types

All the sets have these types. Each has one more of its own, listed with its picture below.

| Drawn as | Terrain types |
|---|---|
| `outside` | space, void, vacuum, outside |
| `floor` | corridor, passage, room, hall, plaza, street, deck, concourse, side-door |
| `soft` | quarters, cabin, bedroom, home, dormitory |
| `study` | office, study, registry |
| `clean` | medbay, infirmary, hospital, clinic |
| `machine` | workshop, engineering, engine, maintenance, industrial, smithy, garage-floor |
| `garden` | garden, farm, hydroponics, park, arboretum |
| `carpet` | foyer, observation |
| `tiled` | tiled-floor |
| `grating` | service, loading |
| `command-floor` | command-floor |
| `power-floor` | power-floor |
| `hangar-floor` | hangar-floor |
| `assembly-floor` | assembly-floor |
| `lab` | lab, laboratory, science |
| `library` | library, archive, school, records |
| `command` | command, bridge, control, operations, throne, castle, government, headquarters |
| `power` | power, reactor, core |
| `hangar` | hangar, bay, garage, landing |
| `assembly` | assembly, council, auditorium, theatre, court |
| `cargo` | cargo, storage, warehouse, hold |
| `mess` | mess, restaurant, cafe, dining, canteen |
| `bar` | bar, inn, tavern, shop, market, club |
| `gate` | airlock, gate, port, dock, entrance |
| `lift` | lift, elevator, stairs |
| `brig` | prison, brig, cell, jail |
| `armoury` | armoury, armory, barracks, lockers |
| `shrine` | temple, shrine, chapel, memorial |
| `bath` | bath, washroom, showers |
| `cockpit` | cockpit, simulator, pilot-room |
| `classroom` | classroom, briefing, academy, training-room |
| `factory` | factory, foundry, production, refinery, assembly-line |
| `training` | training, gym, range, dojo, practice |
| `vault` | vault, treasury, bank, safe |
| `observe` | observatory, lookout, viewing-room, tower |
| `notices` | hiring-hall, contracts, guild, office-hall, reception, lobby |
| `kitchen` | kitchen, galley, bakery, pantry |
| `lounge` | lounge, living-room, common-room, parlour, apartment |
| `pool` | water, pool, bay-water, canal |
| `door` | door, doorway, hatch |
| `window` | window, porthole |
| `wall` | wall, mountain, rock, bulkhead, hull |
| `steps-up` | stairs-up, upstairs |
| `steps-down` | stairs-down, downstairs |

On a painted map, these types have a large picture where four places in a square have the type: `command`, `power`, `hangar`, `assembly`. On a map of rooms, they get small furniture.

`path` draws a lit strip in the floor.

Each set has the palettes Alarm and Lights out.

## Grey Reach Rooms

Concrete and grating with yellow stripes, cage lifts and a heavy loader.

Only this set has a drilling rig: `drill`, `mine`, `quarry`, `excavation`.

![Rooms drawn with Grey Reach Rooms.](shots/grey-reach-rooms.webp)

## Storm Road Rooms

The inside of a land ship: pale walls with a green line, bunks, a clinic and a loader.

Only this set has a store for the black crystals: `containment`, `crystal`, `quarantine`.

![Rooms drawn with Storm Road Rooms.](shots/storm-road-rooms.webp)

## Proving Grounds Rooms

Team rooms in red and teal, with weapon racks and a launch pad.

Only this set has a point for teams to capture: `objective`, `capture-point`, `arena`.

![Rooms drawn with Proving Grounds Rooms.](shots/proving-grounds-rooms.webp)

## Quiet City Rooms

Halls that grass and trees have entered, with tall shelves and an old machine asleep under leaves.

Only this set has a train left in its station: `subway`, `metro`, `train`, `railway-station`.

![Rooms drawn with Quiet City Rooms.](shots/quiet-city-rooms.webp)

## Sleeping Stones Rooms

Slate halls cut with lines of light, with a throne, a floating crystal and a stone machine in its niche.

Only this set has a stone where sleepers wake: `awakening`, `resurrection`, `puzzle`, `trial`.

![Rooms drawn with Sleeping Stones Rooms.](shots/sleeping-stones-rooms.webp)

## Deep Dunes Rooms

Thick pale stone, woven carpets, cushions and jars, with a throne, a basin of water and a parked flyer.

Only this set has a still that gathers water: `still`, `water-store`, `well`, `cistern`.

![Rooms drawn with Deep Dunes Rooms.](shots/deep-dunes-rooms.webp)

## Warship Rooms

The inside of the warship that holds the chart table: steel, brass and red light, with a gun turret and a boiler.

Only this set has a torpedo room: `torpedo-room`, `magazine`, `munitions`.

![Rooms drawn with Warship Rooms.](shots/plotting-table-rooms.webp)
