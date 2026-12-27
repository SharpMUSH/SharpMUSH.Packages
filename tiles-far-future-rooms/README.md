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

## Grey Reach Rooms

Concrete and grating with yellow stripes, folding bunks, tool cages and a heavy loader.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/grey-reach-objects.webp)

| Object | Terrain types |
|---|---|
| A drilling rig | drill, mine, quarry, excavation |
| A zipline tower | zipline, cable-station, line-tower |
| A conveyor belt with a sorting arm | conveyor, sorting-line, parcel-line |
| A bank of batteries | battery-bank, battery, power-store |
| A survey drone on its pad | drone-bay, drone, survey-drone |
| A crane with a grab | crane-hall, claw-crane, loading-crane |

![Rooms drawn with Grey Reach Rooms.](shots/grey-reach-rooms.webp)

## Storm Road Rooms

The inside of a land ship: pale walls, folding tables, padded machines and a crawler that carries a cabin.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/storm-road-objects.webp)

| Object | Terrain types |
|---|---|
| A black crystal in a glass column | containment, crystal, quarantine |
| The wheel that drives the tracks | track-room, drive-room, great-wheel |
| A storm siren | storm-watch, siren, alarm-room |
| A game of chess | chess, strategy-game, quiet-room |
| Courier bags on hooks | courier, mail-room, messenger |
| A quarantine tent | decontamination, quarantine-tent, ward |

![Rooms drawn with Storm Road Rooms.](shots/storm-road-rooms.webp)

## Proving Grounds Rooms

Team rooms with hexagon tables, lit in orange and blue, with weapon racks and a launch pad.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/proving-grounds-objects.webp)

| Object | Terrain types |
|---|---|
| A point for teams to capture | objective, capture-point, arena |
| A jump pad | jump-pad, bounce, launch-ring |
| A gun turret | turret, defence-post, sentry |
| A drop pod | drop-pod, spawn-room, start-line |
| The winners' trophies | winners, medal-stand, victory |
| The commentators' desk | commentary, broadcast, studio |

![Rooms drawn with Proving Grounds Rooms.](shots/proving-grounds-rooms.webp)

## Quiet City Rooms

Halls that grass and trees have entered, with worn sofas, old shop fronts and a machine asleep under leaves.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/quiet-city-objects.webp)

| Object | Terrain types |
|---|---|
| A train left in its station | subway, metro, train, railway-station |
| A telephone box | telephone, phone-box, exchange |
| A carousel horse | carousel, fairground, merry-go-round |
| Ticket gates | turnstile, ticket-hall, ticket-gate |
| An old upright piano | music-hall, concert-hall, old-piano |
| Shop dummies | dress-shop, mall, shop-window |

![Rooms drawn with Quiet City Rooms.](shots/quiet-city-rooms.webp)

## Sleeping Stones Rooms

Slate halls cut with lines of light. Beds and tables are carved from stone, and a stone machine sits in its niche.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/sleeping-stones-objects.webp)

| Object | Terrain types |
|---|---|
| A stone where sleepers wake | awakening, resurrection, puzzle, trial |
| A model of the planets | orrery, star-chamber, planets |
| A pressure plate with its weight | pressure-plate, weight-stone, riddle |
| A lens that turns a beam of light | light-beam, lens, mirror-puzzle |
| The hand of a fallen statue | statue-hall, colossus, stone-hand |
| The camp of earlier travellers | travellers-camp, camp, resting-place |

![Rooms drawn with Sleeping Stones Rooms.](shots/sleeping-stones-rooms.webp)

## Deep Dunes Rooms

Thick pale stone, woven carpets, low cushions, jars and hanging lamps, with a winged flyer on its pad.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/deep-dunes-objects.webp)

| Object | Terrain types |
|---|---|
| A still that gathers water | still, water-store, well, cistern |
| A shell from an ancient sea, in stone | fossil, sea-shell, old-sea |
| A hawk on its perch | aviary, falconry, hawk-loft |
| A sand skiff | skiff, sand-skiff, skiff-shed |
| A ring of drums | drum-room, drums, dancing |
| An incense burner | incense, prayer, vigil |

![Rooms drawn with Deep Dunes Rooms.](shots/deep-dunes-rooms.webp)

## Warship Rooms

The inside of the warship that holds the chart table: dark decks, brass, red light, hammocks and lockers, with a gun turret and a boiler.

Six objects that only this set has:

![The six objects, in the order of the table.](shots/plotting-table-objects.webp)

| Object | Terrain types |
|---|---|
| Torpedoes on their racks | torpedo-room, magazine, munitions |
| The ship's wheel | helm, wheelhouse, steering |
| A figurehead from an older ship | figurehead, ship-museum, gallery |
| A gun at its port | gun-deck, broadside, cannon |
| A signal lamp | signals, signal-lamp, flag-deck |
| A gramophone | wardroom, gramophone, officers-club |

![Rooms drawn with Warship Rooms.](shots/plotting-table-rooms.webp)
