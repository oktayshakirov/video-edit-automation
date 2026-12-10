# Sound-therapy album tracks: used and unused

Every track on the tinnitushelp.me zen albums (`~/Coding/tinnitus-blog/content/zen/*.mdx`),
and which session video has already used it. **Check this before building a
session, and add a row the moment a dropped file goes into a build** - a track
used twice makes the channel's sessions sound like one video.

A track counts as used when it is the bed of a session (long form and its
Short together). Pick the next one from the unused rows.

## Fetching the next track (from 2026-11-18)

**A session build fetches its own bed from DistroKid; it does not wait for
the editor to drop a file.** The masters live at
`https://distrokid.com/mymusic/` (the editor's account, signed in in Chrome).
That list mixes the sound-therapy albums with the editor's music releases
(GTA FLU, Indica, Mask Off, Genesis and the rest) - **only the ten releases
in the table below are sound therapy.** Several are released under a
different name from the album page on the site, so go by this table, not by
the name.

1. **Pick the track here first**, from "Unused" below, before opening the
   browser: E25 and the session queue in `tinnitus.md` decide which kind of
   sound comes next (a named noise, a theme), and the measurement decides
   whether the copy can call it masking.
2. **Open the release** (Claude in Chrome; the uuid is in the table) and
   take the vault id for the track: each track row has a "Download" link to
   `https://distrokid.com/vault/download/?id=<id>`. Check the id sits in the
   row of the track you picked - the links carry no name.
3. **Navigate the tab to that vault URL.** Clicking the link through the
   extension did nothing on 2026-11-18; navigating to it downloads. The
   browser saves to **`~/Desktop`** (not Downloads), which is where every
   session script reads its bed from. Close the tab after.
   - **Give it several minutes before deciding it failed** (2026-11-20,
     2026-11-22): Rain took about sixty seconds to appear; Ethereal
     Resonance took over six, and the browser's `downloads` table showed
     nothing for it until the file landed. The tab snaps back to the
     album page either way, so that is no sign of failure. Navigate once,
     then poll the Desktop in the background for up to ten minutes. Poll the Desktop for up to two minutes, or read
     the browser's own record (the connected browser is Brave:
     `~/Library/Application Support/BraveSoftware/Brave-Browser/Default/History`,
     table `downloads`, copied first since the browser holds it open).
   - **The file is named after what was uploaded, not the track title**:
     `CloudscapeSerenity.mp3` and `Rain.mp3`, but Ambient Fan arrived as
     `2fan.mp3`. Look for the newest MP3 on the Desktop, not a name.
   - **Not every track is ten minutes or 48 kHz**: Ambient Fan is twenty
     minutes at 44.1 kHz. ffprobe it before planning the trim.
4. **Measure it** (`band_energy` per 30s window, the near-silent share,
   self-correlation, the first and last seconds for a fade) and write the
   numbers into the long form's docstring.
5. **Move the track to "Used" in the same commit as the build.**

| site album (`/zen/...`) | DistroKid release | albumuuid |
| --- | --- | --- |
| White Noise Therapy (`white-noise`) | **Infinite Horizons** | `4DEDA6DC-01F3-46F4-ABF73B43E89EF495` |
| Quiet Universe (`quiet-universe`) | Quiet Universe | `B56AE14E-DC30-4AB1-983FEFC3E4C04F3F` |
| Jungle Stillness (`jungle-stillness`) | Jungle Stillness | `E840920D-5BD2-4147-A98EBC39693CA449` |
| Fireside Harmony (`fire-sounds`) | **Fireside Comfort** | `EA1B53A5-195E-48D2-AD42BC41D7C0E8A5` |
| Purring Melodies (`cat-purr-sounds`) | **Purrfect Calm** | `19EDA37A-64A9-4277-81DDCE17CB04FED4` |
| Feathered Tunes (`bird-sounds`) | Feathered Tunes | `E077F302-6111-43E9-99EEC594A6F69738` |
| Water Sound Therapy (`water-sounds`) | **Aqua Rhapsody** | `570842A9-87B4-4A31-ACF4ABF84A9B466A` |
| Nature Inspired Sound Therapy (`nature-sounds`) | **Earth's Lullaby** | `B27DAF52-E86F-4F52-BB776B447AA3A6C2` |
| Notched Sound Therapy (`notched-sounds`) | **Pitch Perfection** | `A43F3236-F018-4C6C-AD54E46ADCE0F6CE` |
| Morning Ritual Ambiance (`morning-sounds`) | **Morning Unfolding** | `9C3F7C3B-45AE-4F4B-BE56AF67DBC51332` |
| Background Blur (`evening-sounds`) | Background Blur | `9BF3AA67-70C9-4F16-A0517B8E9EF9D128` |
| Colors of Calm (`noise-colors`) | Colors of Calm | not recorded yet; generated, so it is rendered, not fetched (below) |

Release URL: `https://distrokid.com/dashboard/album/?albumuuid=<uuid>`.
Track lists match the site except **Background Blur**, whose DistroKid tracks
3-5 are "Lofi, Rain & Fireplace", "Stillness" and "A Quiet Goodnight" where
the site lists Cozy Lo-fi Shelter, Hearthside Hours and Deep Resonance. Name
the DistroKid title in the ledger and the site's in the description.

## Used

| album | track | session (long form + Short) | built |
| --- | --- | --- | --- |
| White Noise Therapy | Spaceship Ambience | `masking-breathing-5min` + `masking-breathing-1min` (layered with Nebula Pulse) | before 2026-10 |
| White Noise Therapy | Nebula Pulse | `masking-breathing-5min` (layered); `nebula-pulse-478-breathing` (on its own) | 2026-10-22 |
| Jungle Stillness | Waterfall Birds | `jungle-waterfall-478-breathing` | 2026-10 |
| Jungle Stillness | Nature's Chorus | `forest-chorus-box-breathing` | 2026-10 |
| Jungle Stillness | Wild Echoes | `wild-echoes-478-breathing` (1 hour) | 2026-11 |
| Feathered Tunes | one track, name not recorded (supplied as `1.wav`) | `bird-chirps-55-breathing` | 2026-10-28 |
| Purring Melodies | one track, name not recorded (supplied as `1.wav`) | `cat-purr-comfort` | 2026-10 |
| Quiet Universe | Low Gravity | `low-gravity-box-breathing` (1 hour) | 2026-11-07 |
| Quiet Universe | Soft Orbit | `soft-orbit-6666-breathing` (1 hour) | 2026-11-08 |
| White Noise Therapy | Tranquil Zenith | `tranquil-zenith-21-breathing` (1 hour) | 2026-11-11 |
| Fireside Harmony | Soft Flames & Breezes | `soft-flames-66-breathing` (1 hour) | 2026-11-17 |
| White Noise Therapy | Cloudscape Serenity (fetched from DistroKid) | `brown-noise-478-breathing` (1 hour) | 2026-11-18 |
| Nature Inspired Sound Therapy | Rain | `rain-masking-20min` (supplied as `Rain.mp3`; identified 2026-11-20, when a fresh download measured exactly as that script's docstring) | before 2026-10 |
| Background Blur | Ambient Fan (fetched from DistroKid as `2fan.mp3`) | `fan-noise-444-breathing` (1 hour) | 2026-11-20 |
| Colors of Calm | Rose Haze (pink noise; rendered from the album spec at 61 minutes) | `pink-noise-box-breathing` (1 hour) | 2026-11-21 |
| White Noise Therapy | Ethereal Resonance (fetched from DistroKid as `EtherealResonance.mp3`) | `white-noise-sigh-breathing` (1 hour) | 2026-11-22 |
| Colors of Calm | Green Meadow (green noise; rendered from the album spec at 61 minutes) | `green-noise-46-breathing` (1 hour) | 2026-11-25 |
| Nature Inspired Sound Therapy (Earth's Lullaby) | River (track 2) | `river-sounds-55-breathing` (1 hour + Short, 5-5 breathing) | 2026-11-28 |
| Colors of Calm | Deep Brown | `deep-brown-46-breathing` (1 hour + Short) | 2026-11-30 |
| Nature Inspired Sound Therapy (Earth's Lullaby) | Crickets (track 4, fetched as `Crickets.mp3`; vault id `dbv0r`) | `crickets-21-breathing` (1 hour + Short, 2:1 on the clock) | 2026-12-02 |
| Colors of Calm | Silver Veil (white noise; rendered from the album spec at 61 minutes) | `soft-white-noise-66-breathing` (1 hour + Short, 6-6 on the ring) | 2026-12-04 |
| Water Sound Therapy (Aqua Rhapsody) | Harmonious Waves (track 2, fetched as `3.mp3`; vault id `d2cK4`; 30 min, tiled to the hour) | `ocean-waves-box-breathing` (1 hour + Short, box 4-4-4-4 on the clock) | 2026-12-07 |
| Colors of Calm | Grey Balance (grey noise; rendered from the album spec at 61 minutes) | `grey-noise-478-breathing` (1 hour + Short, 4-7-8 on the path) | 2026-12-10 |

**Not album tracks** (no row above takes them off the list):
`478-breathing-white-noise` is generated white noise (`soundbed.Bed`);
`waterfall-478-breathing` (`waterfall-pads.mp3`) is a recording whose album
was not noted at build. If it came from Water Sound Therapy or Nature
Inspired Sound Therapy, move that track up here. **Before building on a
track that sounds like an old session's bed, compare the measurement with
that session's docstring** - that is how Rain was found to be used.

## Unused

| album | site page | tracks not yet used |
| --- | --- | --- |
| Quiet Universe | `/zen/quiet-universe` | Gentle Cosmos, Weightless Journey, Interstellar Calm, Zero Pressure |
| Jungle Stillness | `/zen/jungle-stillness` | Wildlife Whisper, Quiet Creatures, Moonlight Calm, Flowing Night |
| White Noise Therapy | `/zen/white-noise` | none - **all five used** |
| Feathered Tunes | `/zen/bird-sounds` | four of Morning Songbirds, Tree Top Tunes, Wings of Calm, Chirps & Tweets, Sky Echoes (one is used, name unknown) |
| Purring Melodies | `/zen/cat-purr-sounds` | four of Deep Sleep Purr, Violin Purr Serenade, Dreamy Purrs, Gentle Night Purr, Purr Therapy (one is used, name unknown) |
| Fireside Harmony | `/zen/fire-sounds` | Flickering Quiet, Twilight Musicbox, Breezy Warmth |
| Background Blur | `/zen/evening-sounds` | Crackle Lo-fi, Cozy Lo-fi Shelter, Hearthside Hours, Deep Resonance |
| Morning Ritual Ambiance | `/zen/morning-sounds` | **Skipped - do not build sessions on this album** (the editor, 2026-12-02: "lets skip morning unfolding the whole album"). Tracks for the record: Peaceful Start, Refreshing Shower, Hair Dryer Breeze, The Breakfast Flame, Laundry Background, Drying Serenity |
| Water Sound Therapy | `/zen/water-sounds` | Zen Flow, Serenity Stream, Dreamy Lagoon, Mystic Brook (vault ids `d2cK3`, `d2cK5`, `d2cK6`, `d2cK7`) |
| Nature Inspired Sound Therapy | `/zen/nature-sounds` | Waterfall, Crickets2 |
| Notched Sound Therapy | `/zen/notched-sounds` | Tranquilify 5000 Hz, Harmonics 6000 Hz, Resonance 7000 Hz, Harmonics 8000 Hz, Tranquilify 9000 Hz - **whole album unused** |
| Colors of Calm | `/zen/noise-colors` | Velvet Night. Released 2026-11. Generated, not recorded, so **render the track at the session's length, do not fetch or tile it** (below). Its spec's docstring has every track's measured bands |

**A generated album track is rendered at full length, not fetched
(2026-11-21).** Colors of Calm's 10-minute masters were gone from the
Desktop by the first session built on it, and they are not needed:
`~/Coding/create-song-automation/zen/albums/colors_of_calm.py` holds each
track's colour, seed and drift, and `zen.album.master` gives the release's
-18 LUFS. Render the one track at 61 minutes with that repo's venv (51s
for Rose Haze, 645 MB WAV) and the hour is a single take with no tiling
seam; `pink-noise-box-breathing-60min.py`'s `rose_haze()` does it when the
file is missing, so the build re-renders anywhere. The render measured to
the decimal as the spec's docstring - check that before writing the copy,
since a re-render is "the same sound, not byte-identical samples".

**Measure before you plan the copy.** A track's album description is not its
spectrum: Low Gravity and Soft Orbit are both sold as "for tinnitus masking"
and both measured as comfort beds (almost nothing above 1 kHz). Tranquil Zenith went the other way: sold as "pure,
perfectly balanced white noise", it measured as a hiss with 84-89% of its
energy at 4-8 kHz and ~53 short pings a minute near 5 kHz on top - a
masking bed, but not a pure one. Soft Flames & Breezes, sold as "a pleasant and natural masking effect",
measured 59% at 200 Hz-1 kHz and 0.6% at 4-8 kHz: a comfort bed.
Cloudscape Serenity, on the "white noise" album, is a deep broadband noise
(flatness ~0.56, 75% below 200 Hz, 0.2% at 1-4 kHz, centroid 144 Hz) - close
to generated brown noise (96 / 3.1 / 0.6%), so it was titled "Brown Noise"
under E25 with comfort copy. Ambient Fan (Background Blur) is a motor hum:
80% below 200 Hz, 65% in one 40-80 Hz octave at flatness 0.03 (a tone),
0.03% at 4-8 kHz - titled "Fan Noise" under E25, comfort copy. Ethereal
Resonance, sold as white noise "with a deep, resonant quality", has no
depth at all: nothing below 2 kHz, 78% at 4-8 kHz and 22% above 8 kHz,
peak near 5.3 kHz, ~39 soft pings a minute - band-passed white noise,
titled "High Frequency White Noise" with masking copy. Green Meadow
(green noise) re-rendered to the spec's numbers (18 / 55 / 26 / 0.5 / 0.0,
centroid 775 Hz): a soft mid-range noise with nothing above 4 kHz, so a
comfort bed, titled "Green Noise" with comfort copy. Crickets (Earth's
Lullaby) is a dense chorus, always on: 62% at 1-4 kHz (peak 3.3 kHz), 29%
above 8 kHz, 1% at 4-8 kHz, 0.18% of 100ms windows below -50 dB (all in
its fade-in) - a masking bed, titled "Cricket Sounds" with partial-masking
copy and no claim on a high whistle. Silver Veil (white noise)
re-rendered to the spec's numbers (1.7 / 6.6 / 24.9 / 32.2 / 34.5), never
below -28 dB in any 100ms window: a masking bed, titled "Soft White Noise". Harmonious Waves (Water Sound
Therapy) is a bright surf hiss, not a rumble: 66-84% at 4-8 kHz, 14-25%
above 8 kHz, under 2% below 200 Hz, always on (0.07% of 100ms windows below
-70 dB, all in its fades); a masking bed, titled "Ocean Waves". Its crests
are sharp, so it went in at `bed_lufs=-24` with `bed_peak=-6`. Grey Balance
(grey noise) re-rendered to the spec's numbers (15.7 / 6.9 / 7.8 / 13.3 /
56.3, centroid ~8.2 kHz, quietest 100ms -28.9 dB): bright and always on,
a masking bed, titled "Grey Noise". It went in at the default bed level
(body -20.0 LUFS, peak -9.5 dBFS) and was approved that way. Run
`band_energy` and the near-silent-window share on the file
(`projects/tinnitus.md`, "A comfort session is not a masking session").
