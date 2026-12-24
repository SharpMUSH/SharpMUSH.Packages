![Cavern Tiles logo](logo.webp)

# Cavern Tiles

A tile set for caves and dungeons on painted World maps, in the pixel art style of sixteen-bit role-playing games.
Torches flicker, lava and crystals glow, and bats cross the dark.

![A cavern from the south at a slant: torches along a path, crystals by a pool, and a bat with its shadow](shots/slant.webp)

*The 2.5D view.*

![The whole cavern from above: torches, a lake of lava, glowing mushrooms and crystals](shots/map.webp)

*The same cavern from above.*

## Installing

Admin → Packages, find **Cavern Tiles**, review and apply. Then open a painted map on the World map page, choose
**Edit map**, pick **Cavern** under **Tile set** in the map's settings, and apply. The map shows each choice before it is applied.

In the game:

```
&MAP`TILES Deep=tiles-cavern/cavern
```

## Terrain types

| Drawn as | Terrain types |
|---|---|
| `chasm` | chasm, pit, abyss, void |
| `lava` | lava, magma; gives off light |
| `pool` | water, pool, lake, river, stream |
| `floor` | cave, floor, cavern, tunnel, ground |
| `torch` | torch, camp, campfire; gives off light |
| `mushrooms` | mushroom, mushrooms, fungus; give off light |
| `crystals` | crystal, crystals, gem, gems; give off light |
| `stalagmites` | stalagmite, stalagmites, rubble |
| `rock` | rock, wall, stone |
| `path` | path, road, trail; planks over water, lava and chasms |

A type of your own is drawn as one of these when the map's legend says so:

```
&MAP`LEGEND`SHRINE`TILE Deep=crystal
```

A type the set does not know stays plain.

## Darkness and bats

The set is not dark by itself. Add layers under **Light, weather and sky** in the map's settings, or in the game:

```
&MAP`LAYERS`GLOOM Deep={"kind":"dark","strength":60}
&MAP`LAYERS`BATS Deep={"kind":"sky","sprite":"bat","count":7}
&MAP`LAYERS`DRIPS Deep={"kind":"sky","sprite":"drop","count":4}
```

Torches, lava, mushrooms and crystals open the darkness around them.

On a map with levels, `"levels":":-1"` keeps a layer to those below ground.

The pictures are original to this package.

Uninstalling removes the set, and maps that used it are drawn plain.
