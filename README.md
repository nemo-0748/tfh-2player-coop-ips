# Tri Force Heroes: 2-player local co-op patch (IPS)

An unofficial IPS patch for *The Legend of Zelda: Tri Force Heroes* (3DS, USA) that lets two players
play local co-op. The host controls the third Link and swaps to it by tapping the third player card
on the touch screen.

No game code, ROMs, or save data are included. You need your own copy of the game.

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
| `patches/update_stage17_placement.ips` | The 2-player co-op patch (latest, Stage 17) |
| `patches/max_ruppees_v2.1.0.ips` | Standalone: 99999 rupees |
| `patches/materials_10_v2.1.0.ips` | Standalone: 10 of each material |

The emulator loads one `code.ips` at a time, so these three cannot be installed together as they are.
The standalone patches change what the game holds in memory; back up your save before using them.

## Install (Azahar)

1. Copy the patch you want to `<Azahar user folder>/load/mods/0004000000176F00/exefs/code.ips`.
2. Restart the game. For co-op, install it for both players.

## What the co-op patch changes

- Lobby, triforce pad and level vote work with two players.
- The host swaps between Links with a tap; the camera and item messages follow.
- The third Link wears the Hero's Tunic.
- Coliseum keeps working with two players.
- Disconnecting returns you to a usable lobby.
- The triforce turns the swap off, and the third start spot gets the Link that is not on a pad.
- Level endings no longer wait on the third Link; the chest room camera follows it.

## Reproducibility & Verification

Each patch has a JSON spec in `specs/` holding the bytes it changes. `scripts/build_ips.py` applies a
spec to your own clean `code.bin` and packs the IPS. It needs Python 3 only.

```sh
python scripts/build_ips.py path/to/code.bin specs/stage17.json out/stage17.ips --compare patches/update_stage17_placement.ips
python scripts/build_ips.py path/to/code.bin specs/max_ruppees.json out/max_ruppees.ips --compare patches/max_ruppees_v2.1.0.ips
python scripts/build_ips.py path/to/code.bin specs/materials_10.json out/materials_10.ips --compare patches/materials_10_v2.1.0.ips
```

Create the `out` folder first. The script refuses a `code.bin` with a different SHA-256, and exits
with an error unless the result matches byte for byte. Check the downloaded files with:

```sh
sha256sum --ignore-missing -c CHECKSUMS.sha256
```

(`ips-patches.zip` is attached to the release; put it next to `CHECKSUMS.sha256` to check it.) To decode a patch:

```sh
python scripts/inspect_ips.py patches/update_stage17_placement.ips --spec specs/stage17.json
```

The specs were extracted from the finished patches, so a match shows the files can be rebuilt, not
that the instructions were derived a second time.

## Self-Testing

All testing and verification were done by me on Azahar, extensively and hands-on, through the latest
stage:

- Byte-for-byte rebuild matches from the specs.
- Matching installed `code.ips` hash prefixes on both emulators.
- Lobby and level-vote bypasses.
- Link switching.
- Camera and start-placement hooks.
- The standalone rupees and materials patches.

Not tested: real 3DS hardware, online play (including Pretendo), and three real players. The chest
room and level-end fixes were tested with a temporary level shortcut; a full four-stage run on the
final patch has not been reported.

## Acknowledgments & AI Assistance

Claude (an AI model by Anthropic) helped diagnose problems, understand areas of the code, and suggest
patches. All testing and verification were done by me on Azahar.

## Disclaimer

A fan project, not affiliated with or endorsed by Nintendo. *The Legend of Zelda* is a trademark of
Nintendo.
