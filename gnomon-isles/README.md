![The Gnomon Isles logo](logo.webp)

# The Gnomon Isles

A world to walk. One crescent of islands lies round a bay, and in the middle of the bay stands the Gnomon, a sundial as large as a hill. Its shadow leads to other ages. In the Coral Age people live in giant shells. In the Salt Age the bay is dry, and you can walk across it to the wrecks. In the High Gardens the land hangs in the sky.

![The Gnomon in its bay, in each of the six ages.](shots/cover.webp)

You get:

- a World map of 60 by 42 places on six levels, one for each age, with a tile set, a description and place names for every age
- the town of **Merrow**, six rooms in each age, on a map of its own
- walking by direction exits over the whole land

The words, the land and the pictures are free to change. To add rooms, buildings or a story, use **Edit map** on the World map page, or build in the game as usual.

## Places that change

Some places are there in every age, but never the same:

| Where | Coral | Orchard | Brass | Salt | Lantern | High Gardens |
|---|---|---|---|---|---|---|
| The Mere, south of the bay | A lagoon | A lake, with the village of Merefold | Drained to a river, and Merefold is a factory town | A dry bed with a stranded ferry | A larger lake, with roofs above the water | A pool in the sky |
| Hythe, on the north coast | A mushroom wood | A fishing village | A port | Ruins | Drowned; New Hythe stands inland | A last floating rock |
| Newcross, in the south-west | Hills | A chapel | A railway town | Ruins | Two broken arches in the woods | A village in rose gardens |
| Candle Isle, in the south-east | A giant clam | An island with a chapel | Joined to the land by a railway bridge | A hill in the salt, with a beacon | An island again, past the drowned bridge | Adrift in the air |
| The crater, in the east | A volcano | A lake in the hills | Mines | A camp | Crystals | A pool that falls over the edge |

![Four places, a row each, in each of the six ages.](shots/places.webp)

High ground with rock faces stays where it is from the Coral Age to the Lantern Age.

## Connect it to your game

Find the room at the great stone, then open an exit to it from your grid. Use the number that `@find` shows:

```
@find The Gnomon, Orchard Age
@open Gnomon Isles;isles=#827
```

A way back is an exit from that room to yours:

```
@tel #827
@open Back to town;back=<your room>
```

## Walk about

| Type | To |
|---|---|
| `north`, `southeast`, ... | Walk to the next place |
| `+map` | See the land round you |
| `later`, `earlier` | Go to the next age or the one before, at the Gnomon |
| `enter`, `leave` | Go into Merrow at its quay, and out again |

![The Orchard Age, with the Gnomon in the bay and Merrow on its west side.](shots/orchard-age.webp)

![The Salt Age, with wrecks and bones on the dry bed of the bay.](shots/salt-age.webp)

The sea, rivers, mountains and open sky are closed to walkers. The map's legend says so, in one lock for each terrain type. To open one, clear its lock on the map, by the number that `@find The Gnomon Isles` shows:

```
&MAP`LEGEND`WATER`LOCK #816=
```

Every room in Merrow has the terrain `city`, and its landmark says what stands there, such as a market, a temple or a dock:

```
&MAP`LANDMARK here=market
```

![Merrow in the Orchard Age: six rooms joined by streets, with houses between them.](shots/merrow.webp)

## Six ages on one map

The ages are the levels of one map, so the World map page shows them one at a time, or all six in 3D.

![The six levels of the map in 3D, one over the other.](shots/six-ages.webp)

Each level names its own tile set in ``MAP`LEVEL`<n>`TILES``. The descriptions are on the map, by age and terrain type: ``AGE`1`FOREST`` is the text for woods in the Orchard Age, which is level 1. All places without a room of their own take their description from there.

The package paints the land once, when it is installed. An update leaves it as it is, so what you paint over it stays.
