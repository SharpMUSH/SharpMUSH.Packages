# Sharpie Sounds

A sound pack package: nine sounds of Sharpie, the SharpMUSH cat, made from code, for the notification sounds in Play
and the client, in one section of the sound picker, **Sharpie**.

![The Sharpie section of the sound picker: Chirp meow, Meow, Chatter, Squeaker, Mew, Trill, Trill clean, Mrrow and Purr](shots/picker.webp)

| Sound | Length | What it is |
|---|---|---|
| Chirp meow | 0.6 s | A rolled "mrr" opening into a meow |
| Meow | 0.8 s | A plain meow: up a little, open, then closing slowly |
| Chatter | 0.5 s | Six quick "ek"s, each a tiny meow rattled by the jaw's clicks, like chattering at birds through a window |
| Squeaker | 0.8 s | Five quick, high squeaks |
| Mew | 0.4 s | A kitten's small, high mew |
| Trill | 0.4 s | A rolled "brrp?" that rises at the end |
| Trill, clean | 0.5 s | The same trill, built harmonic by harmonic |
| Mrrow | 0.7 s | A low, grumpy "mrrow" |
| Purr | 0.9 s | A short, soft purr |

Sharpie's meows are built harmonic by harmonic after measurements of well-rated CC0 cat recordings on Freesound
(110011, 333916, 362652, 412017, 436541, 448084): a voice around 600 Hz (a kitten's near 1 kHz) with nearly all its
sound in the first three or four harmonics, the second leading while the mouth opens and the fundamental as it closes.
The Chatter follows recordings of cats chattering at birds (568242, 850108, 850110): each "ek" is a fast, uneven
rattle of jaw clicks. The Trill, the Squeaker's breath and the Purr come from a small buzz-and-mouth voice. No
recording is part of the package; only measurements of them shaped the code. A small, short room reverb puts every
sound in a space.

## Making the sounds

`tools/sounds/make-sharpmush-sounds.py`, at the top of this repository, synthesizes every file in `sounds/` with
numpy and encodes it with ffmpeg (libvorbis). To change a sound, edit its line in `CAT_SOUNDS` there and run:

```
python3 tools/sounds/make-sharpmush-sounds.py
```

## Installing

Admin → Packages, find **Sharpie Sounds**, review and apply. Each player then finds the sounds under **Sharpie** in
Game preferences › Play › Notification sounds, for pages, channel messages or everything else.

A new version of the package replaces the sounds. Uninstalling removes them, and a player who chose one hears the
usual sound instead.

Needs SharpMUSH 1.2.3 or later (package format 1.30).

## Licence

CC0 1.0 (`License.txt`): the sounds are made from code in this repository and may be used for anything.
