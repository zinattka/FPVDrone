# FPV Drone 0.1.53 for Fallout 4

[**Download FPVDrone-0.1.53.zip**](https://github.com/zinattka/FPVDrone/releases/download/v0.1.53/FPVDrone-0.1.53.zip) · [Русский](README_RU.md) · [Installation and controls](Data/README.md) · [Release notes](RELEASE_NOTES.md)

Fly a drone from the Pip-Boy using a keyboard and mouse, an XInput gamepad or a DirectInput controller. Try the training drones from MCM first. The package includes the 3D viewmodel, launch animations and motor audio.

## Install

1. Use **Fallout 4 1.10.163** on Windows x64 with [F4SE 0.6.23](https://f4se.silverlock.org/) and [Garden of Eden 23.4+](https://www.nexusmods.com/fallout4/mods/74160). Install [MCM 1.39 for Old-Gen](https://www.nexusmods.com/fallout4/mods/21497) for device selection, bindings, training drones and diagnostics.
2. Close Fallout 4. Install **FPVDrone-0.1.53.zip** with MO2 or Vortex. Replace the previous installation completely, including any old experimental viewmodel. Enable `FPVDrone.esp` and launch through F4SE.
3. Open **MCM → FPV Drone → Diagnostics** to check the installation. For loose files, first flight, controller settings and removal, see the [user guide](Data/README.md).

The game interface is in English. This build targets Old-Gen only. Next-Gen, Anniversary Update and VR are unsupported.

## Repository layout

- [Data](Data) contains the 46 files shipped in the installable ZIP. GitHub’s automatic source archives include development materials and older files. Use the linked release ZIP for installation.
- [Legacy/0.1.40](Legacy/0.1.40) preserves the previous development snapshot, including its sources, tools, tests and original documentation. Those build scripts target 0.1.40. The current release is a compiled distribution.
- [Publication checks](PUBLICATION.md) cover file integrity, MCM configuration and Papyrus bytecode.

[MIT license](LICENSE) · [Asset licenses](Data/ASSET_LICENSE.md) · [Credits](Data/CREDITS.md)
