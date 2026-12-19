# OpenSCAD manual vs. 2026.11: page-by-page list

Source: the raw wikitext of all 104 non-redirect pages under "OpenSCAD User Manual/" on en.wikibooks.org, fetched 2026-12-09, compared with releases/next.md and the behaviour of master (444a80e).

Pages under the old dated titles (OBS2015, LABoyd2, 150919, ...) are ignored.

## A. Retag only: already documented, still marked as "Development snapshot"

Replace `{{requires|Development snapshot}}` (and the variants below) with `{{requires|2026.11}}`. Where the page says "Before Development snapshot ... In Development snapshot ...", reword to "Before 2026.11 ... Since 2026.11 ...".

| Page | Line(s) | Feature |
|---|---|---|
| 2D to 3D Extrusion | 15, 27, 28, 33 | `linear_extrude` `v=`, `h=`, `segments=` |
| 2D to 3D Extrusion | 162, 230, 234 | `rotate_extrude` `start=`; line 230 "For the development snapshot, if angle is 360 ..." needs rewording |
| General | 105, 186, 203, 438 | 105 and 438: check what each marks; 186: reversed ranges are empty; 203: hex constants vs. digit-leading names ("Before Development snapshot ... In Development snapshot ...") |
| Ranges | 15 | reversed ranges |
| Mathematical Operators | 39 | bitwise operators |
| Conditional and Iterator Functions | 45 | (check what it marks) |
| Importing Geometry | 13, 19, 29, 33, 34, 117 | OBJ import, JSON import, `center=`, `$fa`/`$fs`, import() as a function |
| Importing Geometry/SVG Import | 9, 20, 22, 24, 26, 28 | `$fn`/`$fa`/`$fs`, `id=`, `layer=` |
| Importing Geometry/import dxf | 17, 19-21 | uses the variant `{{OpenSCAD_User_Manual/Requires|devsnap}}` |
| Text | 27, 132 | `em=`, textmetrics()/fontmetrics() |
| Transformations | 784 | (probably fill() or the color list; check) |
| Type Test Functions | 131 | (probably is_object(); check) |
| Tips and Tricks | 332 | textmetrics example |
| Objects | 11, 209 | marked `{{Requires|Dev Snapshot 2025.07.11 or later}}`, should be 2026.11 |
| Data Types Values Constants | 12 | `{{Requires|2025.07.11}}` for objects, should be 2026.11 |
| Input Devices | 19 | "The input driver is currently part of the current development snapshots and nightly builds", now in a release |

## B. Wrong for 2026.11: needs correcting

1. **Objects**, line 13: "Objects are currently experimental and so must be enabled in Edit > Preferences > Features". `object()` is no longer experimental (it isn't in master's `--enable` list). Remove the note.
2. **Tips and Tricks**, line 334: "Requires enabling the experimental textmetrics feature". It's no longer experimental. Remove.
3. **Importing Geometry**, "filename" and "layername" are marked `goneafter=dev snapshot`. They have **not** been removed: master still accepts them, with a deprecation warning. Either drop `goneafter=` or remove them in the code first (see the deprecations comment on the release checklist).
4. **Importing Geometry**, `import_dxf` / `import_stl` sections (lines 98-111) and the subpages **Importing Geometry/import stl** and **Importing Geometry/import dxf**: these modules are removed. Mark them as removed in 2026.11, or delete them. The subpages already use the template's `goneafter=dev snapshot`; that should become `goneafter=2021.01` or whatever value the template expects for "last release that had it".
5. **Constructed Solids** (polyhedron): `triangles=` is still described as deprecated. It's removed; mark it with `goneafter=` like the import pages.
6. **Conditional and Iterator Functions**, line 334: `assign()` is marked deprecated. It's removed; mark it with `goneafter=` like the import pages. Same for `child()` if it's mentioned anywhere (I didn't find it).
7. **Export**: lists AMF, which is removed. It's missing OBJ, VRML (.wrl), POV-Ray (.pov) and the 3MF/PDF export options. PDF is no longer "A4 size only": paper size (A6 to A3, Letter, Legal, Tabloid) and orientation are export options (`-O export-pdf/paper-size=...`).
8. **Using OpenSCAD in a command line environment**:
   - The `--help` dump is from "DEV/nightly 2025.08.17". It still shows `--animate_sharding`, `-s`/`-x` and `amf` in the format list, and lacks `--animate-sharding`, `--import-unlimit` and `--reset-window-settings`. Replace it with the 2026.11 output (I can generate it from master).
   - Line 221: "Some versions use -s/-d/-o to determine the output file format" (`-s`/`-x` are removed).
   - Line 223: "Multiple output files are not supported". Several `-o` options are supported now.
   - Line 237: "--render ... to output the full render, with CGAL". The backend is Manifold by default now; `--render=force` and `--backend` aren't explained.
9. **MCAD**: MCAD is no longer bundled; it must be downloaded separately (https://github.com/openscad/MCAD/releases/tag/2026.11). The Libraries and Include Statement pages, and the build pages that mention MCAD, may say it ships with OpenSCAD; check.

## C. Missing: new text needed

Language and geometry:
- **Breaking change: extra commas** (`[1,,2]`, `foo(1,,2)`) are now errors. Nothing in the manual mentions this. Suggest a line in General (syntax) or in a "Changes in 2026.11" note.
- **Import paths**: imported files are no longer looked up in the document root as a fallback. Not mentioned (Importing Geometry, Include Statement).
- **surface()**: 16-bit PNG heightmaps keep full precision. Not mentioned (Importing Geometry/Surface Module).
- **Non-ASCII identifiers** (Unicode Annex 31): Characters Strings and Named Objects mention Annex 31, but the General page's naming rules should say identifiers may be non-ASCII; please check.
- **New warnings**: malformed string escapes, `offset()` with both `r=` and `delta=`, children passed to modules that don't take any, `rotate_extrude()` with odd `$fn` and no `angle=`. Each belongs on its feature's page. Only the rotate_extrude one is covered.

Command line (Using OpenSCAD in a command line environment):
- `--render=force`, `--backend`, `--summary`/`--summary-file`, `--enable-all`, `-O`, `--reset-window-settings`, `--animate-sharding`: only the help dump mentions them, and that dump is outdated. Short explanations are needed for at least `--backend`, `--render=force`, `--summary` and `-O`.
- `$vpr`/`$vpt`/`$vpd`/`$vpf` are set when run from the command line (Other Language Features, lines 171-180, could say so).
- Linux: PNG output without X11/GLX.

GUI: the user-interface pages (The OpenSCAD User Interface, /Advanced; /Menus is a stub) mention none of these:
- File > Save a Copy; open the folder of the current tab; "Close all but this tab"
- Window menu clean-up and Ctrl+J "Jump To"
- Color list window (only Transformations mentions it)
- Interactive measurement
- Send to a local slicer, and the multiple 3D print services (which can be enabled or disabled)
- Viewport control widget (mentioned on /Advanced), the improved animation UI, gradient backgrounds, the Nord color schemes, the indicator when the CGAL backend is active
- Preferences: console font, customizer font, auto-clear console, swap mouse buttons, configurable mouse behaviour, application font, configurable 2D/3D toolbar
- Export uses the F6 geometry of the current tab; exporting from another tab asks for a new render
- PDF and 3MF export dialogs
- Translations: Turkish, Georgian, Swedish, Brazilian Portuguese, Galician

Customizer page: "Major rework", negative numbers and sliders fixed, a plain /* */ comment no longer ends a group, and large vectors can no longer be edited. Check against the page; it's marked `{{requires|2019.05}}` and probably predates the rework.

## Not checked

- Whether every bugfix in the release notes changes something the manual describes (e.g. relative includes, `$` variables as module parameters).
- Screenshots of the GUI.
