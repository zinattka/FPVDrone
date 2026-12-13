# Credits and licenses

## Code

FPV Drone contributors, 2026. Project code and documentation are
licensed under MIT; see LICENSE. The implementation includes substantial
AI-generated code. This distribution contains the compiled game files.

## Drone model and textures

[FPV kamikaze drone Low-poly](https://sketchfab.com/3d-models/fpv-kamikaze-drone-low-poly-87f5bbb5b08641b782bc084ddd4082a7)
by [Kvasovich](https://sketchfab.com/Kvasovich),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Adaptations: OBJ conversion to Fallout 4 NIF, orientation and scale changes,
flight/camera/static/hand variants, DDS conversion with mipmaps, BGSM material
mapping, and separate optional viewmodel components with rotation pivots.
Original UVs and normal data are retained for those components. See
ASSET_LICENSE.md for covered files. No endorsement by Kvasovich is implied.

The optional FPV charge has one curvature-aware subdivision (512 to 2048
triangles), preserving existing vertices/UV seams and its bounding dimensions.
The private `Viewmodel/charge_s.dds` is derived from the original drone specular
atlas, reducing specular strength and smoothness only around the white fuse tip.
It retains the original model's CC BY 4.0 license.

## Optional FPV material detail

[Green Metal Rust](https://polyhaven.com/a/green_metal_rust) by Rob Tuytel,
from Poly Haven, [CC0](https://polyhaven.com/license). Its fine luminance detail
is blended into the original propeller albedo, the DirectX normal map is
softened, and its specular map is paired with low smoothness derived from
the original drone atlas. These adapted assets are included in this package.

## Motor audio

`Sound/FX/FPVDrone/motor_loop.wav` is an original procedural motor and propeller
loop made for FPV Drone with OpenAI Codex. The original build synthesized the
waveform without third-party audio samples. The shipped file matches the
original build's SHA-256
`03b3084f05fb38aa22af1a1de10196674b04091b6314c757c33d968475ed8758`.

## Interface text

The English interface uses the game UI font. No private font library or
FontConfig replacement is installed.

## Dependencies installed separately

- [Fallout 4 Script Extender](https://f4se.silverlock.org/)
- [Garden of Eden Papyrus Script Extender](https://www.nexusmods.com/fallout4/mods/74160)
- [Mod Configuration Menu](https://www.nexusmods.com/fallout4/mods/21497)

Their authors retain their rights. Dependency DLLs/scripts, Bethesda game
files, compiler tools and third-party build libraries are not bundled.
