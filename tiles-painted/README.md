![Painted Land Tiles logo](logo.webp)

# Painted Land Tiles

A tile set for painted World maps in smooth, full colour. Grass, sand and rock blend into each other, water ripples along
soft shores, and houses light up at night. Each tile is 64 pixels, so a map stays sharp up close.

![A coast in 2.5D: rows of houses round a paved square, a lake, woods and mountains](shots/slant.webp)

*The 2.5D view.*

![One coast in the set's own colours, in autumn, in winter and at night](shots/seasons.webp)

*The four palettes: Day, Autumn, Winter and Night.*

## Installing

Admin → Packages, find **Painted Land Tiles**, review and apply. Then open a painted map on the World map page, choose
**Edit map**, pick **Painted Land** under **Tile set** in the map's settings, and apply. The map shows each choice before it is applied.

In the game:

```
&MAP`TILES Wilds=tiles-painted/land
```

## Terrain types

| Drawn as | Terrain types |
|---|---|
| `water` | water, river, lake, sea, ocean |
| `sand` | sand, beach, shore, desert |
| `grass` | grass, plains, plain, field, grassland, meadow |
| `hills` | hill, hills, highland |
| `village` | village, hamlet, settlement |
| `town` | town |
| `forest` | forest, wood, woods, jungle |
| `rock` | mountain, mountains, rock, peak |
| `cliffs` | cliff, cliffs, plateau, mesa |
| `paving` | city, street, plaza, square, paving |
| `road` | road, path, trail; a bridge over water |

A type of your own is drawn as one of these when the map's legend says so. Here `marsh` is drawn as grass:

```
&MAP`LEGEND`MARSH`TILE Wilds=grass
```

A type the set does not know stays plain.

## Palettes

`autumn`, `winter` and `night`, or none for the set's own colours. ``MAP`PALETTE`` is evaluated for each player who
looks, so a map can change with the hour:

```
&MAP`PALETTE Wilds=if(or(lt(timefmt($H),6),gte(timefmt($H),20)),night)
```

## Birds, leaves and a dragon

The set can put `gull`, `crow`, `leaf` and `dragon` in the air over a map:

```
&MAP`LAYERS`GULLS Wilds={"kind":"sky","sprite":"gull","count":4}
```

Or pick **In the air** under **Light, weather and sky** in the map's settings.

## Another arrangement

``MAP`SEED`` is a number that decides where single trees, houses and flowers stand. **New look** in the map's settings
picks another one. The land stays as it was painted.

The pictures are original to this package.

Uninstalling removes the set, and maps that used it are drawn plain.
