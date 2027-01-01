# Wikibooks manual: corrections for 2026.12

Each item gives the page, the current text, and the replacement wikitext.
Everything below was checked against master (2e351bd) or the release notes (releases/next.md), and rechecked on
master 4330fa9 (2026-12-19): no changes needed. Rechecked on 2027-01-01 against 2026.12-RC2 (6d93c0a) and master
9ad14a9: the release is now called 2026.12 (the drafts said 2026.11), the $fs minimum changed (item 11), and the
QGamepad driver was removed (item 12). The MCAD
links keep the tag 2026.11, because that is the name of MCAD's release, which OpenSCAD itself links to.
Line numbers are from the copies fetched on 2026-12-08. Some pages have been edited since (for example,
Cedar101 changed code blocks from lang="javascript" to lang="openscad" in Dec 2026); the edits seen so far keep the
line numbers, but recheck each page's lines when applying an item.

The "Deprecated" template only says "... is deprecated and will be removed in X", which is the wrong tense
for things 2026.12 has already removed, and there is no "Removed" template. So removed features get a
plain note in the same style:

```
'''[<span style="color:#A00000;">Removed:</span> NAME was removed in 2026.12. Use REPLACEMENT instead. ]'''
```

(Creating a `Template:OpenSCAD_User_Manual/Removed` with that text would be tidier; the notes below work without it.)

---

## 1. Objects: object() is no longer experimental

Page: *OpenSCAD User Manual/Objects*, line 13. Delete the line:

```
{{NOTE|Objects are currently experimental and so must be enabled in menu item <code>Edit > Preferences > Features Tab > checkbox</code>}}
```

(Line 11, `{{Requires|Dev Snapshot 2025.07.11 or later}}`, is on the retag list: it becomes `{{requires|2026.12}}`.)

## 2. Tips and Tricks: textmetrics() is no longer experimental

Page: *OpenSCAD User Manual/Tips and Tricks*, line 334. Delete:

```
Note:  Requires enabling the experimental '''textmetrics''' feature.
```

## 3. import(): filename= and layername= are removed in 2026.12

Page: *OpenSCAD User Manual/Importing Geometry/import dxf*, lines 12 and 18. Both were removed in 2026.12
(PR 7394, merged 2026-12-10), so `import()` no longer accepts them. Replace the two entries:

```
; <s>filename</s> : '''[<span style="color:#A00000;">Removed:</span> removed in 2026.12. Use <code>file</code> instead. ]'''
```
```
; <s>layername</s> : '''[<span style="color:#A00000;">Removed:</span> removed in 2026.12. Use <code>layer</code> instead. ]'''
```

## 4. import_dxf(), import_stl(), import_off(), dxf_linear_extrude(), dxf_rotate_extrude(): removed

**a) Importing Geometry**, lines 42-45: the module section's example still uses `import_dxf`. Replace

```
Read a layer of a 2D DXF file and create a 3D shape.

 linear_extrude(height = 5, center = true, convexity = 10)
 		import_dxf(file = "example009.dxf", layer = "plate");
```

with

```
Read a layer of a 2D DXF file and create a 3D shape.

 linear_extrude(height = 5, center = true, convexity = 10)
 		import(file = "example009.dxf", layer = "plate");
```

**b) Importing Geometry**, lines 98-112 (the `<s>import_dxf</s>` and `<s>import_stl</s>` sections). Replace both with:

```
== Removed import modules ==
'''[<span style="color:#A00000;">Removed:</span> import_dxf(), import_stl() and import_off() were removed in 2026.12. Use [[#import|import()]] instead. ]'''

Replace them like this:

{| class="wikitable"
! up to 2021.01 !! 2026.12 and later
|-
| import_stl("body.stl", convexity = 5); || import("body.stl", convexity = 5);
|-
| import_off("body.off"); || import("body.off");
|-
| import_dxf(file = "example009.dxf", layer = "plate"); || import(file = "example009.dxf", layer = "plate");
|-
| dxf_linear_extrude(file = "a.dxf", height = 5); || linear_extrude(height = 5) import("a.dxf");
|-
| dxf_rotate_extrude(file = "a.dxf"); || rotate_extrude() import("a.dxf");
|}
```

**c) Importing Geometry/import dxf**, line 2. Replace the Deprecated template with:

```
'''[<span style="color:#A00000;">Removed:</span> import_dxf() was removed in 2026.12. Use [[OpenSCAD User Manual/Importing Geometry#import|import()]] instead. ]'''
```

and the example at lines 23-25 (`import_dxf(file = ...)`) with `import(file = "example009.dxf", layer = "plate");`.
The parameter list on this page is really import()'s; it stays valid.

**d) Importing Geometry/import stl**, line 2. Replace with:

```
'''[<span style="color:#A00000;">Removed:</span> import_stl() was removed in 2026.12. Use [[OpenSCAD User Manual/Importing Geometry#import|import()]] instead. ]'''
```

**e) 2D Primitives**, lines 275-283 (`=== import_dxf ===` section). Replace the template line with the same note as (c), and
`import_dxf(file = "example009.dxf", layer = "plate");` with `import(file = "example009.dxf", layer = "plate");`.
(Or delete the section: import() is already documented on Importing Geometry.)

**f) INDEX**, lines 132-133. Replace

```
###[[OpenSCAD_User_Manual/2D Primitives#import_dxf|import_dxf]] - Deprecated
### [[OpenSCAD User Manual/Importing Geometry#import_stl|import_stl]] - Deprecated
```

with

```
###[[OpenSCAD_User_Manual/2D Primitives#import_dxf|import_dxf]] - Removed in 2026.12
### [[OpenSCAD User Manual/Importing Geometry#Removed import modules|import_stl]] - Removed in 2026.12
```

## 5. polyhedron(): triangles= removed

Master ignores it ("unexpected argument") and the polyhedron comes out empty.

**a) Constructed Solids**, line 5 (the first syntax line, marked `// before 2014.03`): delete it, keep the `faces =` line.
Line 13: replace

```
: {{OpenSCAD_User_Manual/Deprecated|triangles|Use <code>faces</code> parameter instead}} Vector of triangles that enclose the solid. Triangles are vectors containing three indices into the points vector.
```

with

```
: '''[<span style="color:#A00000;">Removed:</span> triangles was removed in 2026.12. Use <code>faces</code> instead. ]''' Vector of triangles that enclose the solid. Triangles are vectors containing three indices into the points vector.
```

**b) Primitive Solids**, line 158 (same `// before 2014.03` syntax line): delete. Line 166: replace

```
:: '''triangles''' {{OpenSCAD_User_Manual/Deprecated|triangles|'''faces''' parameter}}
```

with

```
:: '''triangles''' '''[<span style="color:#A00000;">Removed:</span> triangles was removed in 2026.12. Use '''faces''' instead. ]'''
```

**c) Command Glossary**, line 63. Replace

```
 polyhedron(points = [[x, y, z], ... ], triangles = [[p1, p2, p3..], ... ], convexity = N);
```

with

```
 polyhedron(points = [[x, y, z], ... ], faces = [[p1, p2, p3..], ... ], convexity = N);
```

## 6. assign() and child(): removed

**a) Conditional and Iterator Functions**, line 334. Replace

```
{{OpenSCAD_User_Manual/Deprecated|assign()|Variables can now be assigned anywhere. If you prefer this way of setting values, the new [[#Let Statement|Let Statement]] can be used}}
```

with

```
'''[<span style="color:#A00000;">Removed:</span> assign() was removed in 2026.12. Variables can be assigned anywhere; to set values for a sub-tree, use the [[#Let Statement|Let Statement]] instead. ]'''
```

Line 372: "(as opposed to the deprecated assign() statement)" becomes "(as opposed to the old assign() statement)".

**b) User-Defined Functions and Modules**, lines 322-324. Replace

```
'''Deprecated child() module'''

Up to release 2013.06 the now deprecated <code>child()</code> module was used instead. This can be translated to the new children() according to the table:
```

with

```
'''Removed child() module'''

Up to release 2013.06 the <code>child()</code> module was used instead. It was removed in 2026.12. Old code can be translated to children() according to the table:
```

## 7. Export formats

**a) Export**: replace the list (from ";3D formats:" to "* CSG which is ...") with:

```
;3D formats:
* STL (ASCII or binary)
* OFF
* OBJ {{requires|2026.12}}
* VRML (.wrl)
* 3MF {{requires|2019.05}}
* POV-Ray (.pov) {{requires|2026.12}}
;2D formats:
* DXF
* SVG {{requires|2015.03}}
* PDF {{requires|2021.01}}
;Image:
* PNG {{requires|2019.05}}
;Other:
* CSG, a simplified representation of the SCAD script
* echo, the console output of the script

AMF export was removed in 2026.12.

Since 2026.12, 3MF and PDF export have options. In the GUI an options dialog opens on export. On the command line use
<code>-O</code>, for example <code>-O export-pdf/paper-size=a3</code>; <code>openscad --help-export</code> lists them all.
PDF export can use paper sizes A6 to A3, Letter, Legal and Tabloid, portrait, landscape or automatic orientation, and
can add a grid, scale and metadata. 3MF export can include colors, units and metadata.
```

**b) STL Export** (the chapter page "STL Import and Export"/"STL Export"), line 6: replace
"export as STL, OFF, AMF, 3MF, DXF, SVG, CSG, PNG (image), or PDF." with
"export as STL, OFF, OBJ, VRML, 3MF, POV-Ray, DXF, SVG, PDF, CSG or PNG (image)."
Line 13, "There are open pull requests for SVG and AMF, which require a bit more work/testing": delete
(SVG has been importable since 2015.03, AMF is removed).

**c) INDEX**, lines 73-75 and 134. Replace

```
#  Import - STL, 3MF, OFF, AMF, DXF, SVG, CSG
#  Export - STL, 3MF, OFF, AMF, DXF, SVG, CSG, PNG
## [[OpenSCAD User Manual/Export|export - STL, OFF, AMF, 3MF, DXF, SVG, PNG, CSG]]
```

with

```
#  Import - STL, OBJ, 3MF, OFF, DXF, SVG, CSG
#  Export - STL, OBJ, 3MF, OFF, VRML, POV-Ray, DXF, SVG, PDF, CSG, PNG
## [[OpenSCAD User Manual/Export|export - STL, OBJ, OFF, 3MF, VRML, POV-Ray, DXF, SVG, PDF, PNG, CSG]]
```

**d) Print version**, line 57: "- STL, OFF, AMF, DXF, SVG, CSG, PNG" becomes "- STL, OBJ, OFF, 3MF, DXF, SVG, PDF, CSG, PNG".

## 8. Command line page

Done separately: manual-cli-page.wiki.

## 9. MCAD is no longer bundled

**a) Libraries**, line 134. Replace

```
OpenSCAD bundles the [https://github.com/openscad/MCAD MCAD library].
```

with

```
Up to 2021.01, OpenSCAD bundled the [https://github.com/openscad/MCAD MCAD library]. Since 2026.12 it is no longer
included; download it from [https://github.com/openscad/MCAD/releases/tag/2026.11 the MCAD releases page] and unpack
it as a folder named <code>MCAD</code> in your [[OpenSCAD User Manual/Libraries#Library locations|library folder]]
(File > Show Library Folder...). <code>use <MCAD/...></code> then works as before.
```

**b) MCAD**, under "== Overview of MCAD Library ==" (line 6, "Download source: github dot com/openscad/MCAD"). Replace with:

```
MCAD is not included with OpenSCAD 2026.12 and later. Download it from https://github.com/openscad/MCAD/releases/tag/2026.11
and unpack it as a folder named <code>MCAD</code> in your library folder (File > Show Library Folder...).
```

**c) Build pages**: the source tree no longer has an MCAD submodule (.gitmodules has none).
* *Building on Linux/UNIX*, line 138: delete ", including the downloading of MCAD".
* *Building on Windows*, line 163: delete the bullet "Run 'git submodule init' and 'git submodule update' to download the MCAD system ...".
* *Cross-compiling for Windows on Linux or Mac OS X*, lines 38-41: replace "Then get MCAD:" with "Then get the submodules:"
  (the `git submodule` commands are still needed for other submodules).

## 10. Ranges with start > end (not in the survey)

In 2026.12 a range whose step goes the wrong way (start > end with a positive or omitted step, or start < end with a
negative step) is empty and gives a warning. Checked on master: `[5:1]`, `[5:1:1]` and `[1:-1:5]` all give `[]` and a
warning ("begin is greater than the end, but step is positive" / "begin is smaller than the end, but step is negative").
The omitted-step case changed in 2026.12 (it used to swap start and end); I couldn't date the warning for an explicit
wrong-way step, so the text below doesn't put a version on it.

**a) General**, line 186. Replace

```
A range in the form  [<''start''>:1:<''end''>] with <''start''> greater than <''end''> does not generate a warning and is equivalent to []. {{requires|Development snapshot}} This also applies when the increment is omitted.

The <''increment''> in a range may be negative (for versions after 2014).  A start value less than the end value, with a negative increment, does not generate a warning and is equivalent to [].
```

with

```
{{requires|2026.12}} A range with <''start''> greater than <''end''> and a positive or omitted increment is equivalent to [] and generates a warning.

The <''increment''> in a range may be negative (for versions after 2014). A start value less than the end value, with a negative increment, is equivalent to []. Current versions also generate a warning.
```

**b) Ranges**, lines 15 and 17. Replace

```
{{requires|Development snapshot}} A range with ''start'' greater than ''end'' and no increment generates a warning that the increment is positive and stops.

'''Versions after 2014''': When ''start'' is less than ''end'' value, with a negative increment, no warning is generated but sets a null range, equivalent to [].
```

with

```
{{requires|2026.12}} A range with ''start'' greater than ''end'' and a positive or omitted increment is empty, equivalent to [], and generates a warning.

'''Versions after 2014''': When ''start'' is less than ''end'', with a negative increment, the range is empty, equivalent to []. Current versions also generate a warning.
```

**c) User-Defined Functions and Modules**, line 319: `children([start : end]);            step defaults to 1 or -1`
becomes `children([start : end]);            step is 1; empty if start > end`.

## 11. $fs minimum is now 0.001 (not in the survey)

Page: *OpenSCAD User Manual/Other Language Features*, section "$fa, $fs and $fn", line 47 (fetched 2027-01-01).
2026.12 lowered the smallest allowed $fs from 0.01 to 0.001 (PR 7480); the $fa minimum is still 0.01, so line 45 is
unchanged. Current text:

```
$fs is the minimum size of a line segment. The default value is 2 so very small circles have a smaller number of line segments than specified using $fa. The minimum allowed value is 0.01. Attempting to set a lower value causes a warning.
```

Replacement:

```
$fs is the minimum size of a line segment. The default value is 2 so very small circles have a smaller number of line segments than specified using $fa. The minimum allowed value is 0.001 {{requires|2026.12}} (0.01 in earlier versions). Attempting to set a lower value causes a warning.
```

## 12. The QGamepad input driver is removed (not in the survey)

Page: *OpenSCAD User Manual/Input Devices* (fetched 2027-01-01). 2026.12 removed the QGamepad driver (PR 7409; Qt 6 has
no QtGamepad module). The remaining drivers are HIDAPI, Joystick (Linux), SpaceNav and DBus, and HIDAPI only recognizes
3Dconnexion devices, so gamepads now work only on Linux, through the Joystick driver. The release notes
(releases/next.md) don't mention the removal either.

a) Line 13, the QGamepad bullet, becomes:

```
* <s>'''QGamepad'''</s> '''[<span style="color:#A00000;">Removed:</span> the QGamepad driver was removed in 2026.12. ]''' Used for cross-platform joystick support.
```

b) Lines 24-27 (section "Joystick and gamepads") become:

```
On Linux, use the native Joystick driver.

Up to 2021.01, the cross-platform QGamepad driver could also be used, including on other platforms. It was removed in 2026.12, so gamepads are only supported on Linux.
```

c) Under the heading "QGamepad driver" (line 39), before the image, add:

```
'''[<span style="color:#A00000;">Removed:</span> the QGamepad driver was removed in 2026.12. This section applies to 2021.01 and earlier. ]'''
```
