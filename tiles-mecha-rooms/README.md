![Mecha Room Tiles logo](logo.webp)

# Mecha Room Tiles

Eight pixel tile sets for the inside of buildings, ships and stations. Each one matches an outdoor set of [Mecha Tiles](../tiles-mecha/), in the same materials and colours. Neither package needs the other. The rooms of [Mecha Street Tiles](../tiles-mecha-streets/) are drawn by the sets in this one.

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

## Rust Marches Rooms

Brick, planks and iron, with a boiler, a map table and a walking machine under repair.

Only this set has a salvage yard: `salvage`, `scrap`, `scrapyard`, `junk`.

![Rooms drawn with Rust Marches Rooms.](shots/rust-marches-rooms.webp)

## Titan Bay Rooms

A bright institute in white, blue and red, with a giant robot on its stand.

Only this set has a laboratory for captured monsters: `monster-lab`, `specimen`, `containment`.

![Rooms drawn with Titan Bay Rooms.](shots/titan-bay-rooms.webp)

## World Powers Rooms

Government rooms with checked stone floors and red carpet, a map table, and two robots in their bay.

Only this set has a map room with the flags of the powers: `map-room`, `embassy`, `ministry`, `parliament`.

![Rooms drawn with World Powers Rooms.](shots/world-powers-rooms.webp)

## Colony Rooms

Light rooms with wooden floors and wide windows on the stars, and a heavy rover in the garage.

Only this set has an amusement arcade: `arcade`, `games`, `amusement`.

![Rooms drawn with Colony Rooms.](shots/colony-interior-rooms.webp)

## High Orbit Rooms

Steel decks, sleeping pods and warning stripes, with two robots in the hangar.

Only this set has a room for putting on space suits: `suit-room`, `ready-room`, `spacewalk`.

![Rooms drawn with High Orbit Rooms.](shots/high-orbit-rooms.webp)

## Near Side Rooms

Grey concrete rooms cut into the Moon, with sleeping pods and a rover.

Only this set has the loading end of the mass driver: `mass-driver`, `launcher`, `catapult`.

![Rooms drawn with Near Side Rooms.](shots/near-side-rooms.webp)

## Ice Moon Rooms

Pale panels and warm orange lamps, with a pumping station for the water under the ice.

Only this set has a window on the sea under the ice: `undersea`, `sea-view`, `aquarium`.

![Rooms drawn with Ice Moon Rooms.](shots/ice-moon-rooms.webp)

## Red Plains Rooms

Red brick and green cloth under the domes, with palms in the garden and two robots in the bay.

Only this set has a plant that makes air: `air-plant`, `terraforming`, `life-support`.

![Rooms drawn with Red Plains Rooms.](shots/red-plains-rooms.webp)
