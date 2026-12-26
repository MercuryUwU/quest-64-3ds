# Quest 64 for 3DS

> **Stable, version 1.2.** Quest 64 (N64, USA) running natively on New 3DS / New 2DS XL at the game's full 30 fps. Not an emulator: the game's code is recompiled into a 3DS app (Quest64-Recomp + rt64-3ds).

![cover](images/cover.png)

## Support

Donations are very much appreciated, but never required: ☕ [ko-fi.com/mercuryuwu](https://ko-fi.com/mercuryuwu)

## Download

- [Download 1.2 (.zip, 2.8 MB)](https://github.com/MercuryUwU/quest-64-3ds/raw/main/downloads/Quest64-3DS-1.2.zip): `.cia` for FBI and `.3dsx` for the Homebrew Launcher. Also on the [Releases page](../../releases/latest).
- [Download only the .cia (2.0 MB)](https://github.com/MercuryUwU/quest-64-3ds/raw/main/downloads/Quest64Recompiled3DS.cia): a direct link, so it also works with FBI's *Remote Install* (scan a QR code of this link).

**No game is included.** You need your own Quest 64 (USA) ROM, dumped from your own cartridge. Please don't ask for ROMs or post them in issues.

## Install
Your 3DS needs custom firmware (Luma3DS).
1. Copy the `3ds` folder to the root of your SD card.
2. Put your Quest 64 (USA) ROM (.z64/.v64/.n64, any name) in `/3ds/Quest64/`.
3. Install `Quest64Recompiled3DS.cia` with FBI, or start the .3dsx from the Homebrew Launcher.

## New in 1.2
- **French Vanilla options** (quality-of-life ruleset from MERROW by Hangedman): press SELECT, open the **Mods** tab. 17 changes, each with its own row, all On by default; *French Vanilla (restart)* turns them all off or on. Changes apply the next time you start the game.
- Included: max message speed, HUD always on, fewer random battles, spell damage rebalance, 100% spell accuracy, no enemy drop limit, no boss buff removal, Wings work indoors, start with 5 Defense, 2x MP from staff hits, Dew Drop also heals 20 HP, Shamwood exit shortcut, hidden spirits revealed, clearer save text, combat EXP as a number, bosses raise max MP too, Merrow's bug fixes.
- Save states are written safely to the SD card, so they survive turning the console off.

## New in 1.0
- Save states: SELECT, Game page, top rows: State slot (1-3), Save state, Load state. Kept in `/3ds/Quest64/states/`.
- New HOME Menu icon and a spinning 3D banner.

## Fixed
- Save states could disappear after a power-off (1.2).
- Purple lines in dialogue text (font edges).
- A "5555" strip that flashed across the screen when menu pages slid in.
- The Controller Pak is detected, so in-game saving works (`/3ds/Quest64/saves/`).

## Controls

| 3DS | N64 |
|---|---|
| Circle Pad | Analog stick |
| D-Pad | D-Pad |
| A / B | A / B |
| L / R | Z / R |
| START | Start |
| X / Y / ZL / ZR | C-Up / C-Left / C-Down / C-Right |
| SELECT / touch screen | Settings on the bottom screen (Game page first: State slot, Save state, Load state) |

## Source code

The 3DS-specific code, patches and build notes are in [`source/`](source/) (see `BUILD.txt` there). No game code or data is included: the build recompiles your own ROM.

## Report a bug

Open a [bug report](../../issues/new?template=bug_report.yml) with your 3DS model, the app version and the log file `/3ds/Quest64/log.txt` or a photo of the screen.

## More 3DS ports

- [Beetle Adventure Racing! (N64)](https://github.com/MercuryUwU/beetle-adventure-racing-3ds)
- [Ogre Battle 64: Person of Lordly Caliber (N64)](https://github.com/MercuryUwU/ogre-battle-64-3ds)
- **Quest 64 (N64)** ⬅ this repo
- [Blast Corps (N64)](https://github.com/MercuryUwU/blast-corps-3ds)
- [Hybrid Heaven (N64)](https://github.com/MercuryUwU/hybrid-heaven-3ds)
- [Chase H.Q. II (Genesis)](https://github.com/MercuryUwU/chase-hq-2-3ds)
- [007 The World Is Not Enough (N64)](https://github.com/MercuryUwU/007-the-world-is-not-enough-3ds)
- [1080 Snowboarding (N64)](https://github.com/MercuryUwU/1080-snowboarding-3ds)
- [Super Robot Taisen 64 (N64)](https://github.com/MercuryUwU/super-robot-taisen-64-3ds)
- [Final Fantasy (NES)](https://github.com/MercuryUwU/final-fantasy-3ds)
- [Sonic The Hedgehog (Genesis)](https://github.com/MercuryUwU/sonic-the-hedgehog-3ds)
- [Sonic The Hedgehog 2 (Genesis)](https://github.com/MercuryUwU/sonic-the-hedgehog-2-3ds)
- [Digimon Rumble Arena (PS1)](https://github.com/MercuryUwU/digimon-rumble-arena-3ds)

## Credits and licenses

- 3DS port and testing: [MercuryUwU](https://github.com/MercuryUwU)
- [Quest64-Recomp](https://github.com/Rainchus/Quest64-Recomp) by Rainchus and contributors (GPL-3.0)
- French Vanilla ruleset from [MERROW](https://github.com/hangedmandesign/merrow) by Hangedman (MIT)
- [N64Recomp](https://github.com/N64Recomp/N64Recomp) and N64ModernRuntime by Wiseguy and contributors
- [rt64-3ds](https://github.com/oneup03/rt64-3ds) by oneup03, based on [RT64](https://github.com/rt64/rt64)
- [devkitPro](https://github.com/devkitPro), libctru and citro3d
- Icon: original artwork made for this project (no game art used)

This project is GPL-3.0 (see LICENSE); third-party parts keep their own licenses.

Quest 64 is a trademark of its owners. This is a free fan project, not made, approved or supported by Nintendo, Sega or the game's publishers. **No ROMs or game files are included or shared here.**
