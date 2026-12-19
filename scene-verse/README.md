![Scene verse and canon logo](logo.webp)

# Scene verse and canon

Two scene details for games that run more than one setting: the **verse** a scene is set in, and the **canon** it
draws on. Players find scenes by verse, and every scene says where it belongs.

![The verses played now, and the active scenes with their verse](shots/verse.webp)

*`+scene/verses`, and the scene list showing each scene's verse.*

![The scene archive in the portal with verse tags on each scene](shots/scenes.webp)

*The portal's scene archive, with the verses in its sidebar.*

- `+scene/set verse=<verse>` sets the setting or universe a scene takes place in.
- `+scene/set canon=<work>|<work>` lists the source works it draws on.
- `+scene/verses` shows the verses of the scenes running now, and how many each has.
- `+scene/list verse=<verse>` lists the scenes running now in one verse; `+scene/old verse=<verse>` the finished
  ones.

The verse follows the scene's title in `+scene`, and both show on its card and at the top of its log. The package
fills the scene package's `scene/details` and `scene/topics` slots, so `+help scene verse` comes with it. Needs the
`scene` package that ships with SharpMUSH.
