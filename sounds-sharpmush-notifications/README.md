# SharpMUSH Notification Sounds

A sound pack package: notification sounds made for SharpMUSH from code, for the notification sounds in Play and the
client, in two sections of the sound picker, **SharpMUSH Notifications** and **Sharpie**.

**SharpMUSH Notifications**

| Sound | Length | What it is |
|---|---|---|
| Arrive | 1.1 s | G5 then C6, a fourth up, on a struck bar |
| Glass ping | 0.9 s | One glass bar at A6 |
| Triad | 0.9 s | C6, E6, G6 in quick succession |
| Knock | 0.3 s | Two soft knocks on wood |
| Droplet | 0.2 s | A sine bending up, like a water drop |
| Chirp | 0.3 s | Two small rising bird chirps |
| Sent | 0.9 s | E6 then B5, a fourth down |
| Bell | 1.4 s | A small bell at E6 with its shimmer |
| Bubble | 0.2 s | A sine falling fast, like a bubble |
| Pluck | 0.4 s | A plucked string, D6 then G6 |

**Sharpie**, the SharpMUSH cat

| Sound | Length | What it is |
|---|---|---|
| Chirp meow | 0.6 s | A rolled "mrr" opening into a meow |
| Meow | 0.8 s | A plain meow: up a little, open, then closing slowly |
| Chatter | 0.5 s | Six quick "ek"s, each a fast rattle of tiny jaw clicks with a faint squeak, like chattering at birds through a window |
| Squeaker | 0.8 s | Five quick, high squeaks |
| Mew | 0.4 s | A kitten's small, high mew |
| Trill | 0.4 s | A rolled "brrp?" that rises at the end |
| Trill, clean | 0.5 s | The same trill, built harmonic by harmonic |
| Mrrow | 0.7 s | A low, grumpy "mrrow" |
| Purr | 0.9 s | A short, soft purr |

The tones follow what popular notification sounds have in common: notes between about 700 Hz and 2.7 kHz, an instant
attack, a decay to a tenth of the peak within 150 to 400 ms, rising intervals for something arriving and falling ones
for something leaving, all under a second and a half. Sharpie's meows are built harmonic by harmonic after
measurements of well-rated CC0 cat recordings on Freesound: a voice around 600 Hz (a kitten's near 1 kHz) with nearly
all its sound in the first three or four harmonics, the second leading while the mouth opens and the fundamental as it
closes. The Trill and the Purr come from a small buzz-and-mouth voice instead. A
small, short room reverb puts every sound in a space.

## Making the sounds

`tools/sounds/make-sharpmush-sounds.py`, at the top of this repository, synthesizes every file in `sounds/` with
numpy and encodes it with ffmpeg (libvorbis). To change a sound, edit its line in `SOUNDS` there and run:

```
python3 tools/sounds/make-sharpmush-sounds.py
```

## Installing

Admin → Packages, find **SharpMUSH Notification Sounds**, review and apply. Each player then finds the sounds under
**SharpMUSH Notifications** and **Sharpie** in Game preferences › Play › Notification sounds, for pages, channel messages or
everything else.

A new version of the package replaces the sounds. Uninstalling removes them, and a player who chose one hears the
usual sound instead.

Needs SharpMUSH 1.2.3 or later (package format 1.30).

## Licence

CC0 1.0 (`License.txt`): the sounds are made from code in this repository and may be used for anything.
