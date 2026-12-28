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

Most furniture is solid in the 2.5D and 3D views, so when you turn a 3D map you see its sides and back. The largest pieces, and deep ones that stand by a wall, are flat pictures that always face you.

## Terrain types

All the sets have these types, and each draws them with furniture of its own. Each set also has six objects that no other set has. They are listed with its picture below.

| Drawn as | Terrain types |
|---|---|
| `outside` | space, void, vacuum, outside |
| `floor` | corridor, passage, room, hall, plaza, street, deck, concourse, side-door |
| `soft` | quarters, cabin, bedroom, home, dormitory |
| `study` | office, study, registry |
| `clean` | medbay, infirmary, hospital, clinic, healer |
| `machine` | workshop, engineering, engine, maintenance, industrial, smithy, garage-floor |
| `garden` | garden, farm, hydroponics, park, arboretum, field, forest, flowers, bushes |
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
| `assembly` | assembly, council, auditorium, theatre, court, stage |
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

On a painted map, these types have a large picture where four places in a square have the type: `command`, `power`, `hangar`, `assembly`. On a map of rooms, the picture is smaller, and small furniture stands round it.

`path` draws a lit strip in the floor.

Each set has the palettes Alarm and Lights out.

## Rust Marches Rooms

Brick, planks and iron. Soldiers sleep on camp beds, the map lies on trestles between sandbags, and a walking machine is under repair.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/rust-marches-objects.webp)

| Object | Terrain types |
|---|---|
| A heap of salvage | salvage, scrap, scrapyard, junk |
| A field gun | gun-pit, artillery, field-gun |
| A field tent | camp, tent, bivouac |
| A spare track and road wheels | track-store, motor-pool, spares |
| A motorcycle with a sidecar | motorcycle, dispatch-rider, motor-yard |
| Rifles and helmets set up for the fallen | war-graves, remembrance, fallen |

![Rooms drawn with Rust Marches Rooms.](shots/rust-marches-rooms.webp)

## Titan Bay Rooms

A bright institute in white, blue and red, with egg-shaped beds, a round control deck and a giant robot on its stand.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/titan-bay-objects.webp)

| Object | Terrain types |
|---|---|
| A captured monster in a tank | monster-lab, specimen, containment |
| The chute pilots slide down to their robot | scramble, launch-chute, pilot-chute |
| A great switch with a red ball on top | activation, great-switch, reactor-switch |
| A spare robot fist | weapons-bay, giant-fist, arm-store |
| A red telephone under a glass dome | hotline, director, red-telephone |
| The claw of a beaten monster | trophy, trophy-room, monster-claw |

![Rooms drawn with Titan Bay Rooms.](shots/titan-bay-rooms.webp)

## World Powers Rooms

Government rooms with checked stone floors and red carpet, four-poster beds, a round table for talks, and two robots in their bay.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/world-powers-objects.webp)

| Object | Terrain types |
|---|---|
| A globe and a wall map | map-room, embassy, ministry, parliament |
| A grand piano | music-room, salon, ballroom |
| A throne | throne-room, audience, coronation |
| A marble fireplace under a portrait | fireside, drawing-room, hearth |
| A speaker's stand between two flags | press-room, treaty, podium |
| A billiard table | games-room, billiards, card-room |

![Rooms drawn with World Powers Rooms.](shots/world-powers-rooms.webp)

## Colony Rooms

Light rooms with wooden floors, bright quilts and potted trees, wide windows on the stars, and a tram in its depot.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/colony-interior-objects.webp)

| Object | Terrain types |
|---|---|
| Arcade machines | arcade, games, amusement |
| Cots with hanging toys | nursery, creche, baby-room |
| A fish tank | pet-shop, fish-tank, aquarium |
| Washing machines | laundry, launderette, wash-room |
| Drums and a guitar | band-room, stage, concert |
| A slide and climbing frame | playroom, playground, kindergarten |

![Rooms drawn with Colony Rooms.](shots/colony-interior-rooms.webp)

## High Orbit Rooms

Steel decks and warning stripes. Beds and benches fold out of the walls, and a small fighter waits on its launching rail.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/high-orbit-objects.webp)

| Object | Terrain types |
|---|---|
| Space suits in lockers | suit-room, ready-room, spacewalk |
| An escape pod | escape-pod, lifeboat |
| A spinning arm that trains pilots | centrifuge, spin-room, gravity-trainer |
| A satellite being put together | satellite-bay, assembly-bay, probe-room |
| A drum of tether cable | tether, winch, cable-drum |
| A ball court for play without weight | ball-court, free-fall, sports |

![Rooms drawn with High Orbit Rooms.](shots/high-orbit-rooms.webp)

## Near Side Rooms

Grey concrete rooms cut into the Moon, with rounded beds, rows of mission desks and a rover.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/near-side-objects.webp)

| Object | Terrain types |
|---|---|
| The loading end of the mass driver | mass-driver, launcher, catapult |
| An open moon buggy | rover-garage, buggy |
| The first footprints and their flag | landing-site, first-footprints, museum |
| A tank where ice melts to water | ice-works, water-plant, ice-store |
| A mirror that brings sunlight down a shaft | mirror-room, sun-trap, light-well |
| An old space suit on show | suit-museum, old-suit, exhibition |

![Rooms drawn with Near Side Rooms.](shots/near-side-rooms.webp)

## Ice Moon Rooms

Pale panels and warm orange lamps. Beds are built into wooden cupboards, and a pumping station draws up the water under the ice.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/ice-moon-objects.webp)

| Object | Terrain types |
|---|---|
| A window on the sea under the ice | undersea, sea-view, aquarium |
| A small submarine | submarine, sub-dock, diving-bay |
| A motor sled | sled, snow-scooter, sled-shed |
| A sauna stove with hot stones | sauna, steam-room, hot-stones |
| The skull of a sea beast | bone-hall, sea-beast, trophy-hall |
| A figure carved in ice | ice-garden, ice-carving, sculpture |

![Rooms drawn with Ice Moon Rooms.](shots/ice-moon-rooms.webp)

## Red Plains Rooms

Red brick and green cloth under the domes, with clay ovens, garden columns and an airship at its mast.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/red-plains-objects.webp)

| Object | Terrain types |
|---|---|
| Tanks that make air | air-plant, terraforming, life-support |
| Beehives | apiary, beehives, honey-room |
| An orange tree in a round bed | courtyard, orchard, orange-tree |
| A tiled well | well-house, cistern, well |
| A sand yacht | yacht-shed, sand-yacht, sail-loft |
| A sundial in a mosaic floor | sundial, mosaic, noon-court |

![Rooms drawn with Red Plains Rooms.](shots/red-plains-rooms.webp)
