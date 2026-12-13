# Model and texture license

The drone model, meshes and material/texture adaptations
are derived from **FPV kamikaze drone Low-poly** by **Kvasovich** and retain
**Creative Commons Attribution 4.0 International (CC BY 4.0)**.

- Original: https://sketchfab.com/3d-models/fpv-kamikaze-drone-low-poly-87f5bbb5b08641b782bc084ddd4082a7
- Author: https://sketchfab.com/Kvasovich
- License: https://creativecommons.org/licenses/by/4.0/

Covered files are under `Meshes/FPVDrone`, `Materials/FPVDrone`,
and `Textures/FPVDrone`, including the bundled viewmodel assets.
Changes include format conversion, orientation/scale, material-map conversion,
separation of viewmodel components around their rotation pivots, and a single
curvature-aware subdivision of the optional FPV charge. The launch-only mesh
also separates the original four propellers at their motor pivots and adds
procedural swept-disc geometry and constant-color material textures. The
inventory weapon model has a generated convex Havok collision hull.
The private `Textures/FPVDrone/Viewmodel/charge_s.dds` also derives from the
original atlas, with reduced specular/smoothness channels at the white fuse tip.

The propeller maps under `Textures/FPVDrone/Viewmodel` incorporate
**Green Metal Rust** by **Rob Tuytel**, from Poly Haven, under **CC0**:

- Source: https://polyhaven.com/a/green_metal_rust
- License: https://polyhaven.com/license

`paint_n.dds` softens the CC0 normal map. `paint_d.dds` combines its luminance
detail with the original albedo atlas, and `paint_s.dds` combines the CC0
specular map with smoothness derived from the original specular atlas.
The maps that incorporate the original atlas retain its CC BY 4.0 attribution.

Retain attribution, the license link and an indication of changes when sharing
these assets. No endorsement by the model's author is implied. The root MIT
license covers the project's code and documentation; it does not replace this
asset license or license Fallout 4 or third-party dependencies. See CREDITS.md.
