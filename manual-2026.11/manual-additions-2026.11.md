# Wikibooks manual: missing language and command-line items for 2026.11

Part 3 of the manual work (section C of the survey, except the GUI items). Each item gives the page, where it goes,
and the wikitext. Behaviour was tested on master (2e351bd) unless noted, and rechecked on master 4330fa9 (2026-12-19).
Item 8: `$preview` is false for STL, OFF, OBJ, 3MF and SVG export, true for CSG, AST and echo output (not geometry).

---

## 1. Extra commas are errors, trailing commas are allowed

Tested: `[1,,2]` and `f(1,,2)` are parser errors ("syntax error"); `[1,2,]`, `let(a=1,)`, `function f(a,b,)` and
`f(1,2,)` all work.

**General**, section "Vectors", after "Vectors are created by writing the list of elements, separated by commas, and
enclosed in square brackets. Variables are replaced by their values." (line 341). Add:

```
A trailing comma after the last element is allowed: <code>[1, 2, 3,]</code> is the same as <code>[1, 2, 3]</code>.
The same goes for argument and parameter lists and <code>let()</code>. {{requires|2026.11}} Empty elements, as in
<code>[1,,2]</code> or <code>f(1,,2)</code>, are a syntax error. Versions up to 2021.01 silently ignored them.
```

**Vectors**, line 26: the same text after the same sentence.

## 2. Identifiers: Unicode allowed, leading digits deprecated

**General**, section "Variables", line 201. The sentence "Valid identifiers are composed of simple characters and
underscores [a-zA-Z0-9_]. High_ASCII and Unicode characters are not allowed." is wrong now. Replace it with:

```
See [[OpenSCAD User Manual/Named Objects|Named Objects]] for which names are valid. {{requires|2026.11}} Names may
contain non-ASCII letters, following Unicode Standard Annex #31, for example <code>größe = 3;</code>. Up to 2021.01 only
<code>[a-zA-Z0-9_]</code> were allowed.
```

Line 203 ("'''Before Development snapshot''', variable names can begin with digits. In '''Development snapshot''', ...").
Replace with:

```
'''Up to 2021.01''', variable names can begin with digits. {{requires|2026.11}} Names starting with <code>0x</code>
followed by hexadecimal digits are hexadecimal constants, and other names beginning with a digit are deprecated and
give a warning. They will stop working in a future release.
```

(Named Objects and Characters Strings already describe Annex 31 and the deprecation correctly; nothing to change there.)

## 3. Malformed string escapes give a warning

Tested: `"\q"`, `"\x80"`, `"\x4"` (too few digits) and `"\u12"` each give "WARNING: Undefined escape sequence". The
backslash is dropped and the rest is kept (`"\x80"` becomes `x80`). `\x00` and `\u0000` still become a space.

**General**, section "Strings", after the list of escape sequences (after the `\U01f600` line, 154). Add:

```
Any other character after a backslash is an undefined escape sequence. The backslash is dropped and the character is
kept, so <code>"\q"</code> is <code>"q"</code>. {{requires|2026.11}} This gives a warning, as does a <code>\x</code>,
<code>\u</code> or <code>\U</code> escape with too few or invalid digits, or a <code>\x</code> escape above
<code>\x7f</code>.
```

**Characters Strings**, line 13 ("When that character is ''not'' recognized as a code with special meaning the backslash
is just deleted and the character is passed to the output untouched."). Append:

```
{{requires|2026.11}} This gives an "Undefined escape sequence" warning.
```

Line 19 ("... escaped codes \x80 and greater are rendered as literal text."). Replace with:

```
As seen in this image, ASCII (NUL), the null character, is drawn as a space ("&nbsp;"). Escaped codes \x80 and greater
are not supported: the backslash is dropped and the rest is shown as literal text (<code>"\x80"</code> becomes
<code>x80</code>). {{requires|2026.11}} This gives a warning.
```

## 4. offset() with both r and delta

Tested: `offset(r=1, delta=1)` gives `WARNING: Ignoring "delta" argument as "r" is defined too.` and uses r.

**Transformations**, offset parameters, after the "delta specifies ..." bullet (line 735). Add:

```
:Give either r or delta, not both. If both are given, r is used and delta is ignored. {{requires|2026.11}} This gives a warning.
```

## 5. Children passed to modules that don't take any

Tested: `cube(1) sphere(1);` gives `WARNING: module cube() does not support child modules`. A user-defined module that
never calls children() does *not* warn; its children are silently ignored, as before.

**User-Defined Functions and Modules**, section "Children" (line 296), at the end of the section's introduction. Add:

```
Children given to a module that doesn't use them are ignored. {{requires|2026.11}} For built-in modules that take no
children, such as <code>cube()</code> or <code>sphere()</code>, this gives a warning, e.g.
<code>cube(1) sphere(1);</code> warns "module cube() does not support child modules". User-defined modules that never
call children() don't warn.
```

## 6. Import paths: no fallback to the main file's folder

Release notes: "Imported files (e.g. via import() or surface()) are no longer looked up in the document root as a
fallback; paths are resolved relative to the file that references them". Tested: `top.scad` does
`include <sub/imp.scad>`, and `sub/imp.scad` does `import("s.stl")` with `s.stl` next to `top.scad`. Master looks only
for `sub/s.stl` and warns "Can't open import file".

**Importing Geometry**, line 26. The last sentence is wrong now. Replace

```
Note that when using <code>include<></code> with a script that uses <code>import()</code>, this is relative to the script doing the <code>include<></code>.
```

with

```
This is the file that contains the <code>import()</code> call, even when that file is included or used by another
file. {{requires|2026.11}} Up to 2021.01, if the file wasn't found there, OpenSCAD also looked in the folder of the
main file. That fallback is gone; use a path relative to the file containing the <code>import()</code>.
```

**Importing Geometry/Surface Module**, line 30 (filename parameter). Append:

```
A relative path is resolved relative to the file that contains the <code>surface()</code> call. {{requires|2026.11}}
There is no longer a fallback to the main file's folder.
```

## 7. surface(): 16-bit PNG precision

**Importing Geometry/Surface Module**, section "Image Base Height Maps", after line 90 ("... further scaled to the range
[0:100]."). Add:

```
8-bit and 16-bit PNG images are supported. {{requires|2026.11}} 16-bit images keep their full precision (65536 gray
levels). Earlier versions reduced them to 8 bits (256 levels), which gives visible steps on smooth height maps.
```

## 8. $vpr, $vpt, $vpd and $vpf on the command line

Tested: with `--camera=1,2,3,10,20,30,500` they are `[10,20,30]`, `[1,2,3]`, 500, 22.5; with the vector camera
`--camera=0,0,100,0,0,0` they are `[0,0,0]`, `[0,0,0]`, 100. Without `--camera` they are the default view
`[55,0,25]`, `[0,0,0]`, 140, 22.5. This holds for every export format, not only PNG.

**Other Language Features**, section "Viewport: $vpr, ...", after the list (line 172). Add:

```
{{requires|2026.11}} When run from the command line, they are set from <code>--camera</code> (both camera types), or
to the default view if <code>--camera</code> is not given. This applies to every export format, so a script can, for
example, echo or adapt to the camera used for a PNG export.
```

Line 234 (`$preview` on the command line): "It is false when generating STL, DXF and SVG files with CGAL." becomes
"It is false when generating STL, DXF, SVG and other geometry files." (the backend is Manifold by default now).

## 9. PNG export on Linux without X11

Not tested: this container's build has EGL support compiled in, but there is no EGL driver here.

Release notes: "Linux: Can render files to PNG without X11/GLX". OpenSCAD builds with EGL support when EGL is available
at build time, and then uses EGL for PNG export by default.

**Using OpenSCAD in a command line environment**, section "Camera and image output", at the end. Add:

```
{{requires|2026.11}} On Linux, PNG export no longer needs an X server: OpenSCAD uses EGL to render off-screen, so
<code>xvfb-run</code> is not needed on headless machines. This needs a working EGL driver, such as Mesa's. Older
versions needed a display, for example <code>xvfb-run openscad -o out.png model.scad</code>.
```

---

## 10. color(): invalid arguments give a warning

Merged in 7386 (Dec 18). Tested on master 7267780: `color([0.5])`, `color([1,0])`, `color([1,0,0,1,1])`,
`color([1,"x",0])`, `color([])`, `color([0/0,0,0])` and `color([1/0,0,0])` warn and leave the color unset (before,
short lists were padded with 1.0, so `color([0.5])` gave `[0.5, 1, 1, 1]`). `color(0.5)`, `color(true)` and
`color([0:1])` warn. `alpha="x"`, `alpha=[0.5]` and `alpha=0/0` warn and are ignored. Values outside 0..1 still give
the existing range warnings.

**Transformations**, section "color", after the parameter descriptions (after the `alpha` entry). Add:

```
{{requires|2026.11}} If <code>c</code> is a list that is not 3 or 4 numbers (for example <code>[0.5]</code> or
<code>[1, "x", 0]</code>), or contains <code>nan</code> or <code>inf</code>, OpenSCAD gives a warning and leaves the color
unchanged, the same as for an unknown color name. Up to 2021.01 short lists were padded with 1.0, so
<code>color([0.5])</code> gave a light cyan. A <code>c</code> that is neither a string nor a list, and an
<code>alpha</code> that is not a finite number, also give a warning and are ignored.
```

## Found along the way: release-notes typo (fixed)

The `--enable-all` typo and the missing `area` in the `--summary` list were fixed in releases/next.md by PR 7400.
