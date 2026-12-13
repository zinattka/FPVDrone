# FPV Drone 0.1.53

Consumable combat and training FPV drones for Fallout 4. Supports keyboard and
mouse, XInput gamepads, and DirectInput controllers such as DualShock 4.

## Requirements

- Fallout 4 **1.10.163**, Windows x64; no DLC required.
  This build does not support Next-Gen, Anniversary Update or VR.
- [F4SE **0.6.23**](https://f4se.silverlock.org/), including its Data scripts.
- [Garden of Eden Papyrus Script Extender **23.4+**](https://www.nexusmods.com/fallout4/mods/74160),
  with DLLs and scripts compatible with Fallout 4 1.10.163. Tested with 23.4.
- [Mod Configuration Menu **1.39, Old-Gen**](https://www.nexusmods.com/fallout4/mods/21497)
  for controller selection, bindings, training drones and diagnostics.
  Basic keyboard and mouse flight is available without MCM.

Install dependencies separately. Address Library, HUDFramework, FallUI and MCM
Helper are not required by FPV Drone.

## Installation

Close the game before installing or updating. The archive root is the Data root:
`FPVDrone.esp`, `F4SE`, `Scripts`, `Meshes` and other resources belong at the top
level, without an enclosing Data or FPV Drone folder.

- **MO2:** install the archive as a mod, enable it in the left pane and enable
  `FPVDrone.esp` in the right pane. Launch F4SE through the intended MO2 profile.
- **Vortex:** install from file, enable the mod, deploy and enable `FPVDrone.esp`.
  Launch through F4SE.
- **Manual:** extract into `Fallout 4\Data`, preserving directories, and activate
  `FPVDrone.esp`. Start `f4se_loader.exe` from the game directory.

Enable loose assets in the active `Fallout4Custom.ini`:

```ini
[Archive]
bInvalidateOlderFiles=1
sResourceDataDirsFinal=
```

For MO2 profiles with separate INIs, use the profile INI editor. Otherwise the
file is under `Documents\My Games\Fallout4`. Update an existing Archive section
instead of adding a duplicate. When upgrading, replace the old FPV Drone mod
directory completely and enable only one copy.

## First flight

1. Craft FPV Drone at a Chemistry station under Mines and equip it in the
   grenade slot. MCM can also grant training drones.
2. Hold and release the game's grenade control. The drone is released, the
   Pip-Boy opens, and the view transitions into FPV.
3. Default keyboard controls: W/S throttle, A/D yaw, mouse roll/pitch,
   left mouse button detonate, F10 cancel. Change bindings in MCM.

Released drones are consumed, including on cancellation. Training drones do
not deal explosion damage. There is no flight timer limit; collisions, received
damage and signal loss can still end flight. The package includes the FPV
viewmodel, launch visuals, materials and motor audio.

## Controllers

A connected controller has priority by default; keyboard and mouse are used
when one is unavailable. Choose keyboard priority in MCM to keep using them
with a controller connected. Controller settings apply to the next flight.

Use **Preferred device** to select a controller and **Refresh devices** after
connecting or disconnecting one. Previously listed disconnected devices remain
marked as disconnected, so a saved selection is retained for reconnection.

MCM provides axis selection, inversion, dead zone, throttle modes and bindings.
**Gamepad round-stick compensation** is optional and off by default. Enable it
for circular gamepad sticks; leave it off for raw FPV transmitter channels.
It affects the assigned throttle/yaw axes and preserves inversion and dead zones.

The interface is English only and uses the game's UI font.

## Troubleshooting

Run **MCM → FPV Drone → Diagnostics**, or enter
`cqf FPVDroneQuest Diagnose` in the game console. The report is written to
`Data\F4SE\FPVDrone.diagnostics.txt`, usually in MO2's Overwrite.
Restart Fallout 4 after replacing DLLs.

Emergency camera return: `cqf FPVDroneQuest AbortFlight`.
Player preferences are stored in `Data\MCM\Settings\FPVDrone.ini`; the bundled
`MCM\Config\FPVDrone\settings.ini` contains author defaults. Runtime caches,
requests and logs are generated automatically and are not part of this archive.

Pip-Boy replacements and animation mods need separate compatibility testing.
An animation-handler conflict is known with Addictol / Custom Scale;
compatibility with its default settings is not claimed.

## Removal

Finish flight, run `cqf FPVDroneQuest Shutdown`, save and exit. Remove the mod
through the mod manager, or remove the files installed from this archive.
Keep a separate pre-install save. To enable the mod again in the same save,
use `cqf FPVDroneQuest EnableMod`.

## Credits and licenses

Code and documentation: MIT, see [LICENSE](LICENSE).
Model, texture and audio credits: [CREDITS.md](CREDITS.md).
Asset license terms: [ASSET_LICENSE.md](ASSET_LICENSE.md).
