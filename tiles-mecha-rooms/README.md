![Mecha Room Tiles logo](logo.webp)

# Mecha Room Tiles

Eight pixel tile sets for the inside of buildings, ships and stations. Each one matches an outdoor set of [Mecha Tiles](../tiles-mecha/), in the same materials and colours. Neither package needs the other.

| Indoor set | Outdoor set |
|---|---|
| [Rust Marches Rooms](#rust-marches-rooms) | Rust Marches |
| [Titan Bay Rooms](#titan-bay-rooms) | Titan Bay |
| [World Powers Rooms](#world-powers-rooms) | World Powers |
| [Colony Rooms](#colony-rooms) | Colony Interior |
| [High Orbit Rooms](#high-orbit-rooms) | High Orbit |
| [Near Side Rooms](#near-side-rooms) | Near Side |
| [Ice Moon Rooms](#ice-moon-rooms) | Ice Moon |
| [Red Plains Rooms](#red-plains-rooms) | Red Plains |

To use a set, open a map on the World map page, choose **Edit map**, pick the set under **Tile set** in the map's settings, and apply. In the game, name the set on the map:

```
&MAP`TILES Guardhouse=tiles-mecha-rooms/rust-marches-rooms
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

## Rust Marches Rooms

Brick, planks and iron, with a boiler, a map table and a walking machine under repair.

![Rooms drawn with Rust Marches Rooms.](shots/rust-marches-rooms.webp)

## Titan Bay Rooms

A bright institute in white, blue and red, with a giant robot on its stand.

![Rooms drawn with Titan Bay Rooms.](shots/titan-bay-rooms.webp)

## World Powers Rooms

Government rooms with checked stone floors and red carpet, a map table, and two robots in their bay.

![Rooms drawn with World Powers Rooms.](shots/world-powers-rooms.webp)

## Colony Rooms

Light rooms with wooden floors and wide windows on the stars, and a heavy rover in the garage.

![Rooms drawn with Colony Rooms.](shots/colony-interior-rooms.webp)

## High Orbit Rooms

Steel decks, sleeping pods and warning stripes, with two robots in the hangar.

![Rooms drawn with High Orbit Rooms.](shots/high-orbit-rooms.webp)

## Near Side Rooms

Grey concrete rooms cut into the Moon, with sleeping pods and a rover.

![Rooms drawn with Near Side Rooms.](shots/near-side-rooms.webp)

## Ice Moon Rooms

Pale panels and warm orange lamps, with a pumping station for the water under the ice.

![Rooms drawn with Ice Moon Rooms.](shots/ice-moon-rooms.webp)

## Red Plains Rooms

Red brick and green cloth under the domes, with palms in the garden and two robots in the bay.

![Rooms drawn with Red Plains Rooms.](shots/red-plains-rooms.webp)
