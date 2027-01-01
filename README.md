# Tri Force Heroes: 2-player co-op patch (IPS)

An unofficial IPS patch for *The Legend of Zelda: Tri Force Heroes* (3DS, USA) that lets two players
play co-op. The host controls the third Link and swaps to it by tapping the third player card
on the touch screen.

**Local play and online play through Pretendo work in my testing. Download play and a full 100%
playthrough of the game have not been tested.**

> **Warning:** please do not try this patch with download play yet.

No game code, ROMs, or save data are included. You need your own copy of the game.

## Switching Links

The host taps the **top part** of the right-hand player card on the touch screen to switch between
Green Link and Red Link, and taps it again to switch back.

<img src="docs/tap_area.png" width="437" alt="Screenshot with the tap area outlined on the top part of the right-hand player card">

## Target

| | |
|---|---|
| Game version | 2.1.0 update `code.bin` |
| Size | 6,647,808 bytes |
| SHA-256 prefix | `1f8d4b15` |
| Mods folder | `load/mods/0004000000176F00/exefs/code.ips` (base title ID, also for the update) |

## Patches

| File | What it does |
|---|---|
| `patches/update_stage20_red_card.ips` | The 2-player co-op patch (latest, Stage 20) |
| `cheats.txt` | Optional emulator cheats: 99999 rupees, 10 of each material |

## Install (Azahar)

1. Copy `patches/update_stage20_red_card.ips` to
   `<Azahar user folder>/load/mods/0004000000176F00/exefs/`.
   **You must rename the copied file from `update_stage20_red_card.ips` to `code.ips`.
   The emulator will not load it under its original name.**
2. Restart the game. For co-op, install it for both players.

## Optional cheats

1. Back up your save first; values the game saves afterwards stay changed.
2. Copy `cheats.txt` to `<Azahar user folder>/cheats/0004000000176F00.txt`. If that file already exists,
   add the entries to it.
3. Turn on the entries you want in Azahar's cheat window. Both are off by default.

On a 3DS, the release zip already places the file at `luma/titles/0004000000176F00/cheats.txt`. Open
the Rosalina menu (by default L + Down + SELECT), choose **Cheats**, and turn on the entries you want.

The cheats are separate from the patch and can be used with or without it. "Materials 10" leaves one
slot unchanged. These cheat codes have **not** been tested in the game.

## Install (3DS with Luma3DS)

1. Download `tfh-2player-coop-v1.3.0-luma.zip` from the release.
2. Extract it to the root of the SD card. It places the patch at
   `luma/titles/0004000000176F00/code.ips`, already named correctly, with the optional `cheats.txt`
   next to it. If you already have a `cheats.txt` there, back it up first so it is not overwritten.
3. Turn on **Enable game patching** in the Luma3DS configuration menu (hold SELECT while booting).

The folder uses the base title ID, even with the 2.1.0 update installed. For co-op, install it on both
systems.

## Install via Universal-Updater

For a 3DS with Luma3DS. Add this store once, then install and update the patch from it.

<img src="unistore/qr-unistore.png" width="240" alt="QR code for the Universal-Updater store">

Store URL, if you cannot scan:

```text
https://raw.githubusercontent.com/nemo-0748/tfh-2player-coop-ips/main/unistore/tfh-2player-coop-ips.unistore
```

1. In Universal-Updater, open **Settings**, then **Select UniStore**, then **+**.
2. Scan the QR code (or enter the URL).
3. Select **Tri Force Heroes 2-Player Co-op** and run **Install / Update**.

Then turn on **Enable game patching** in Luma3DS settings (hold SELECT while booting). Installing or
updating replaces `code.ips` and `cheats.txt` in `luma/titles/0004000000176F00/`, so back up your own
files first. Please do not try download play yet.

## What the co-op patch changes

- Lobby, triforce pad and level vote work with two players.
- The host swaps between Links with a tap; the camera and item messages follow.
- The third Link wears the Hero's Tunic.
- Coliseum keeps working with two players.
- Disconnecting returns you to a usable lobby.
- The triforce turns the swap off, and the third start spot gets the Link that is not on a pad.
- Level endings no longer wait on the third Link; the chest room camera follows it.
- In Roulette Time on the stage screen, Red copies Green's or Blue's pick, with a 50% chance of each,
  instead of counting as the first stage. When their picks differ, each stage has an even chance of
  being chosen.
- On the roulette cards, the third player is named "Link" and shows the stage it copied.

## Reproducibility & Verification

`specs/stage20.json` holds the bytes the patch changes. `scripts/build_ips.py` applies it to your own
clean `code.bin` and packs the IPS. It needs Python 3 only. Create the `out` folder first.

```sh
python scripts/build_ips.py path/to/code.bin specs/stage20.json out/stage20.ips --compare patches/update_stage20_red_card.ips
```

The script refuses a `code.bin` with a different SHA-256, and exits with an error unless the result
matches byte for byte. Check the files with:

```sh
sha256sum --ignore-missing -c CHECKSUMS.sha256
```

(The release zip is listed too; put it next to `CHECKSUMS.sha256` to check it.) To rebuild and verify
the release zip:

```sh
mkdir -p dist
python scripts/package_release.py v1.3.0
```

To decode the patch:

```sh
python scripts/inspect_ips.py patches/update_stage20_red_card.ips --spec specs/stage20.json
```

The spec was extracted from the finished patch, so a match shows the file can be rebuilt, not that the
instructions were derived a second time.

## Self-Testing

All testing and verification were done by me, extensively and hands-on, on Azahar. Versions up to
v1.2.0 have also been tested on 3DS systems. The Roulette Time changes in v1.3.0 have been checked on
Azahar only: the third card shows "Link" and the copied stage.

**Local play and online play through Pretendo work in my testing. Download play and a full 100%
playthrough of the game have not been tested.**

> **Warning:** please do not try this patch with download play yet.

Testing on Azahar covered:

- Byte-for-byte rebuild matches from the specs.
- Matching installed `code.ips` hash prefixes on both emulators.
- Lobby and level-vote bypasses.
- Link switching.
- Camera and start-placement hooks.

Also not tested: the cheats in `cheats.txt`, three real players, and the roulette cards on screens
other than the campaign stage screen. The chest room and level-end fixes
were tested with a temporary level shortcut; a full four-stage run on the final patch has not been
reported.

## Acknowledgments & AI Assistance

Claude (an AI model by Anthropic) helped diagnose problems, understand areas of the code, and suggest
patches. All testing and verification were done by me, on Azahar and on 3DS systems.

## Bugs and Feedback

This patch may still have bugs. Please report them by
[opening an issue](https://github.com/nemo-0748/tfh-2player-coop-ips/issues). Include your Azahar
version, the level or screen, what each player was doing, and whether you had swapped Links.

## Disclaimer

The screenshot shows game artwork that belongs to Nintendo.

A fan project, not affiliated with or endorsed by Nintendo. *The Legend of Zelda* is a trademark of
Nintendo.
