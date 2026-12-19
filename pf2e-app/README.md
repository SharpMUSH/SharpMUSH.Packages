![Pathfinder 2e sheets in the portal logo](logo.webp)

# Pathfinder 2e sheets in the portal

An **application package** (`kind: application`): it registers the Pathfinder 2e sheet as a portal page,
**Pathfinder Sheet**, under Play. It owns no objects. [`pf2e-portal`](../pf2e-portal/) serves the routes the page
reads, and [`pf2e`](../pf2e/) decides what each viewer sees.

![The Pathfinder sheet page in the portal](shots/portal.webp)

*The sheet at `/apps/pf2e`.*

| Address | Who | What it shows |
|---|---|---|
| `/apps/pf2e` | anyone with a character | their own sheet as `+sheet` shows it, in tabs: Sheet, Strikes, Feats and Gear |
| `/apps/pf2e/<name>` | staff with `softcode.pf2e.staff` | that character's sheet |

The sheet is read-only here; `+build` and the other commands change it.

Not published, endorsed or approved by Paizo. Pathfinder is a trademark of Paizo Inc.
