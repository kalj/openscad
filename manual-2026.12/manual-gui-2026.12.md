# Wikibooks manual: GUI features for 2026.12

Part 4 of the manual work. Everything here was checked against the GUI source on master (2e351bd): MainWindow.ui,
MainWindow.cc, TabManager.cc, Preferences.ui/.cc, the input, export and print dialogs, and Measurement.cc. Not checked
in a running GUI: there is no Qt build in this container. Rechecked against master 4330fa9 (2026-12-19): only the
Color List text changed (normalized RGB values, PR 7401). Close All Tabs (PR 7393) was not merged, so the tab menu is
unchanged. Rechecked on 2027-01-01 against 2026.12-RC2 (6d93c0a) and master 9ad14a9: renamed to 2026.12, and
Japanese added to the languages (PR 7491); the other GUI changes since then (gamepad driver removal, console style,
a Preferences label) don't touch anything described here. Release builds are assumed, so experimental-only items
(the AI Chat window and AI preferences, the Experimental preferences tab) and Python-only items (File > Python) are
left out.

---

## 1. The OpenSCAD User Interface/Menus (replace the stub)

The page currently has only the six headings. Full replacement:

```
This page lists the menus of OpenSCAD 2026.12. On macOS, use Cmd instead of Ctrl, and ''Preferences'' and ''Quit'' are in the application menu.

===File Menu ===
{| class="wikitable"
! Item !! Shortcut !! Description
|-
| New File || Ctrl+N || Open a new, empty tab.
|-
| Open File... || Ctrl+O || Open a file in a new tab.
|-
| Recent Files || || Reopen a recently used file. ''Clear Recent'' empties the list.
|-
| Examples || || Open one of the bundled example files.
|-
| Reload || Ctrl+R || Reload the current tab from disk.
|-
| New Window || || Open a new OpenSCAD window.
|-
| Open in New Window || || Open a file in a new window.
|-
| Close || Ctrl+W || Close the current tab.
|-
| Save || Ctrl+S || Save the current tab.
|-
| Save As... || Ctrl+Shift+S || Save the current tab under a new name. The tab then refers to the new file.
|-
| Save a Copy... {{requires|2026.12}} || || Save the content of the current tab to another file, without changing which file the tab refers to. The suggested name is ''name''_copy.scad.
|-
| Save All || || Save all modified tabs.
|-
| Export || || Export the last rendered (F6) geometry. See [[OpenSCAD User Manual/Export|Export]] and [[#Exporting|Exporting]] below.
|-
| Show Library Folder || || Open the user library folder in the file manager, creating it if it doesn't exist. See [[OpenSCAD User Manual/Libraries|Libraries]].
|-
| Quit || Ctrl+Q || Close all windows and quit.
|}

The Export submenu has: STL (ASCII), STL (binary), OBJ, POV, OFF, WRL (VRML), 3MF, DXF, SVG, CSG, PDF and Image (PNG). 3MF
is only shown when OpenSCAD is built with lib3mf.

===Edit Menu ===
{| class="wikitable"
! Item !! Shortcut
|-
| Undo / Redo || Ctrl+Z / Ctrl+Shift+Z
|-
| Cut / Copy / Paste || Ctrl+X / Ctrl+C / Ctrl+V
|-
| Indent / Unindent || Ctrl+I / Ctrl+Shift+I
|-
| Comment / Uncomment || Ctrl+D / Ctrl+Shift+D
|-
| Move Line Up / Move Line Down || Ctrl+Alt+Up / Ctrl+Alt+Down
|-
| Convert Tabs to Spaces ||
|-
| Toggle Bookmark || Ctrl+F2
|-
| Jump to Next Bookmark / Previous Bookmark || F2 / Shift+F2
|-
| Show Next Tab / Show Previous Tab || Ctrl+Tab / Ctrl+Shift+Tab
|-
| Copy Viewport Image || Ctrl+Shift+C
|-
| Copy Viewport Translation || Ctrl+T
|-
| Copy Viewport Rotation, Distance, FOV ||
|-
| Find... / Find and Replace... || Ctrl+F / Ctrl+Alt+F
|-
| Find Next / Find Previous || Ctrl+G / Ctrl+Shift+G
|-
| Use Selection for Find || Ctrl+E
|-
| Jump to Next Error || Ctrl+Alt+E
|-
| Increase Font Size / Decrease Font Size || Ctrl++ / Ctrl+-
|-
| Preferences ||
|}

The ''Copy Viewport'' items copy the current camera values as text, ready to paste into a script as <code>$vpt</code>,
<code>$vpr</code>, <code>$vpd</code> or <code>$vpf</code>.

===Design Menu ===
{| class="wikitable"
! Item !! Shortcut !! Description
|-
| Automatic Reload and Preview || || Reload and preview whenever the file changes on disk.
|-
| Reload and Preview || F4 || Reload the file from disk and preview it.
|-
| Preview || F5 || Preview the design (OpenCSG).
|-
| Render || F6 || Render the full geometry. Export, 3D print and measurement use this geometry.
|-
| 3D Print || F8 || Send the rendered geometry to a slicer or print service. See [[#3D Printing|3D Printing]].
|-
| Measure Distance {{requires|2026.12}} || D || See [[#Measuring|Measuring]].
|-
| Measure Angle {{requires|2026.12}} || A || See [[#Measuring|Measuring]].
|-
| Check Validity || || Check whether the rendered geometry is a valid closed solid.
|-
| Display AST || || Show the parsed script.
|-
| Display CSG Tree || || Show the CSG tree, as in a .csg export.
|-
| Display CSG Products || || Show the CSG products used by the preview.
|-
| Flush Caches || || Clear the geometry caches, so the next render starts from scratch.
|}

===View Menu ===
{| class="wikitable"
! Item !! Shortcut
|-
| Preview || F9
|-
| Thrown Together || F12
|-
| Show Edges || Ctrl+1
|-
| Show Axes || Ctrl+2
|-
| Show Scale Markers ||
|-
| Show Crosshairs || Ctrl+3
|-
| Top, Bottom, Left, Right, Front, Back || Ctrl+4 ... Ctrl+9
|-
| Diagonal || Ctrl+0
|-
| Center || Ctrl+Shift+0
|-
| View All || Ctrl+Shift+V
|-
| Reset View ||
|-
| Zoom In / Zoom Out || Ctrl+] / Ctrl+[
|-
| Perspective / Orthogonal ||
|-
| Hide Editor Toolbar / Hide 3D View Toolbar ||
|}

===Window Menu ===
{{requires|2026.12}} The Window menu was reorganized:
* ''Next Window'' (Ctrl+K) and ''Previous Window'' (Ctrl+H) switch between OpenSCAD windows.
* ''Jump To'' (Ctrl+J) opens a small menu of the panes (Editor, Console, Customizer, Error Log, Animate, Font List, Color List, Viewport Control). Choosing one shows it and moves the keyboard focus to it, so you can move between panes without the mouse.
* One checkable item per pane shows or hides it: Editor, Console, Customizer, Error Log, Animate, Font List, Color List and Viewport Control.

===Help Menu===
* About
* OpenSCAD Homepage
* Documentation, and Offline Documentation (when installed)
* Cheat Sheet, and Offline Cheat Sheet (when installed)
* Library Info: versions of the libraries OpenSCAD was built with, and the library search paths. Useful in bug reports.

===Tab context menu===
Right-click an editor tab for:
* ''Copy file name'' and ''Copy full path''
* ''Open Folder'' {{requires|2026.12}}: open the folder containing the file in the file manager
* ''Close Tab''
* ''Close All But This Tab'' {{requires|2026.12}}
```

(The "#Exporting", "#3D Printing" and "#Measuring" links point at sections in part 2 below. Either put those sections on
this page, or change the links to point at the Advanced page.)

## 2. The OpenSCAD User Interface/Advanced: new sections

The page has empty headings "The Rest of the UI Features", "Animation Control Pane", "Customizer Pane" and "Viewport
Control Pane". Fill them, and add new sections before "The Rest of the UI Features".

### Measuring (new section)

```
== Measuring ==
{{requires|2026.12}}
After a render (F6) with the Manifold backend, you can measure the model in the 3D view. Measuring is not available
after a preview (F5), or with the CGAL backend.

* '''Design > Measure Distance''' (key D): click two points or edges of the model. A menu shows the distance and the
  difference vector (Δ). For edges it also shows the perpendicular distance to the (infinite) line through the edge,
  and the distances to its end points.
* '''Design > Measure Angle''' (key A): click two edges, an edge and a point, or three points. For three points, the
  angle is measured at the second point.

The results are also written to the console. Click a line in the result menu to copy its value to the clipboard.
Choose the menu item again to cancel a measurement.
```

### Exporting (new section)

```
== Exporting ==
Export uses the geometry of the last render (F6), not the preview. {{requires|2026.12}} If you have several tabs, export
from the tab that was rendered. Exporting from another tab shows a message asking you to switch to the rendered tab or
to render the current one first. If the tab was changed after its last render, OpenSCAD asks whether to export the
previous render anyway.

Export dialogs {{requires|2026.12}}:
* '''PDF''': paper size (A6 to A3, Letter, Legal, Tabloid), orientation (portrait, landscape or automatic), whether
  to add the file name, a scale ruler with its explanation, and a grid of a chosen size, fill and stroke color and stroke
  width, and document metadata (title, author, subject, keywords).
* '''3MF''': colors (from the model and color scheme, one selected color for all objects, or none), how colors are
  stored (color or base material), unit (micron to foot; millimeter is the default), decimal precision, and metadata
  (title, designer, description, copyright, license terms, rating).
* '''SVG''': fill and stroke, with their colors and the stroke width.

The PDF and 3MF dialogs have an ''Always show dialog'' check box. When it is off, the last used options are applied
without asking; switch it back on in Preferences > Dialogs. The same options can be given on the command line with
<code>-O</code>, see [[OpenSCAD User Manual/Using OpenSCAD in a command line environment|command line]].
```

### 3D Printing (new section)

```
== 3D Printing ==
'''Design > 3D Print''' (F8) sends the rendered (F6) model to a slicer or a print service. A dialog asks where to send
it and in which file format:
* '''Run local Application''' {{requires|2026.12}}: export to a temporary file and open it in a program on your computer,
  such as a slicer. Set the program, its command line arguments and the temporary folder in Preferences > 3D Print >
  Local Application. The arguments can use placeholders for the output file, its folder and extension, and the main
  .scad file and its folder.
* '''OctoPrint''': upload to an OctoPrint server, and optionally slice and print it there. Set the server URL and API
  key in Preferences > 3D Print > OctoPrint. The API key is stored unencrypted in the settings.
* '''Remote print services''' {{requires|2026.12}}: upload the model to an online 3D printing service and continue the
  order in your web browser. The list of services is downloaded from openscad.org, so this needs network access. These
  services are off by default; turn them on with ''Enable remote print services'' in the dialog or in Preferences >
  3D Print.

Preferences > 3D Print also sets the default service. Untick ''Always show dialog'' to skip the dialog and use the
default; switch it back on in Preferences > Dialogs.
```

### Color List (new section)

```
== Color List ==
{{requires|2026.12}}
'''Window > Color List''' shows all color names that <code>[[OpenSCAD User Manual/Transformations#color|color()]]</code>
accepts, with a sample of each. You can filter the list (plain text, wildcard or regular expression), sort it
alphabetically, by color, by warmth or by lightness, and preview the colors as text or background color against a
color you choose. Click a color to select it: its name, its hex value (#rrggbb) and its red, green and blue values on
the 0 to 1 scale that color() uses are shown, with buttons to copy the name or the hex value.
```

### Animation Control Pane (fill the empty heading)

```
==Animation Control Pane==
{{requires|2026.12}}
The Animate pane (Window > Animate) has:
* ''Time'': the current value of <code>$t</code>.
* ''FPS'' and ''Steps'': frames per second and the number of steps per cycle. Animation runs as soon as both are set.
* Buttons to pause and resume, step one frame forward or back, and jump to the first or last frame.
* ''Dump Pictures'': save each frame as a PNG image in the folder of the .scad file.
See [[OpenSCAD User Manual/Animation|Animation]] for how <code>$t</code> is used.
```


### Viewport Control Pane (fill the empty heading)

```
== Viewport Control Pane==
{{requires|2026.12}}
'''Window > Viewport Control''' shows the camera's translation, rotation, distance and field of view (the values of
<code>$vpt</code>, <code>$vpr</code>, <code>$vpd</code> and <code>$vpf</code>), and lets you type new values. It also
shows the size of the 3D view in pixels. You can set a width and height or an aspect ratio, and lock it, for example to
get an exact image size for ''File > Export > Image''.
```

(Keep the existing text under that heading, about Top/Bottom/... and Perspective/Orthogonal, after this.)

### Status bar: CGAL indicator

Add to the section about the backend (Advanced page, "Render modes", or Preferences below):

```
{{requires|2026.12}} When the 3D backend is set to CGAL instead of the default Manifold (Preferences > Advanced > 3D
Rendering > Backend), the status bar shows "CGAL" next to the version number, as a reminder that rendering is slower and
measuring is not available.
```

## 3. Preferences (Advanced page, or a new "Preferences" section)

The manual has no page for the Preferences dialog. Proposed new section, only the parts that are new in 2026.12:

```
== Preferences ==
'''Edit > Preferences''' (on macOS: ''OpenSCAD > Preferences'') has these pages: 3D View, Editor, 3D Print, Axes,
Buttons, Mouse, Advanced and Dialogs. Builds with the update checker also have an Update page.

New in 2026.12:
* '''3D View''': new color schemes, including ''Nord Dark'' and ''Nord Light''. Some schemes, such as ''Clear Sky'', use a
  gradient background.
* '''Editor''': autocompletion can include your own modules, functions and variables.
* '''3D Print''': see [[#3D Printing|3D Printing]].
* '''Mouse''': choose what each mouse button does in the 3D view, alone or with Shift, Ctrl or both: rotate, pan, zoom
  or nothing. Presets: OpenSCAD, OpenSCAD (Mac OS), Blender and Fusion; choose ''Custom'' to set each one yourself.
* '''Advanced''':
** ''3D Rendering > Backend'': Manifold (default) or CGAL.
** ''User Interface > Font'': the font of the whole application.
** ''Console'': ''Clear console before Preview/Render'', the maximum number of lines to keep, and the console font.
** ''Customizer > Font'': the font and size of the Customizer pane.
** ''Render Summary'': which extra information to print after a render: camera, bounding box, area.
** ''Export Features'': which export formats the 3D and 2D export buttons on the 3D view toolbar use.
** ''Network'': custom CA certificates, used for OctoPrint and print services.
* '''Dialogs''': whether to always show the Welcome screen and the PDF export, 3MF export and Print Service dialogs.

The user interface is available in more languages, including Japanese, Turkish, Georgian, Swedish, Brazilian Portuguese
and Galician. It follows the system language when ''Enable user interface localization'' (Advanced) is on.
```

Notes:
* The swap-mouse-buttons option no longer exists; the Mouse page with its presets replaced it. The release notes were
  corrected accordingly in PR 7400, so the text above doesn't mention it.
* The main UI page's "Navigation" section (line 32) describes mouse buttons. Add one line there:
  "{{requires|2026.12}} The mouse buttons can be changed in Preferences > Mouse, including presets that work like
  Blender or Fusion."

## 4. Customizer page

* Line 7: "use the menu toggle '''Window > Hide customizer'''" is outdated. Replace with
  "use '''Window > Customizer''' to show it".
* Creating Tabs, after "/* [Tab Name] */": add
  "{{requires|2026.12}} Only a comment with a name in square brackets starts a new tab. A plain <code>/* ... */</code>
  comment between parameters no longer ends the current tab." (Tested with a .param export: a parameter after
  `/* just a note */` stays in the previous group.)
* "Supported Variables" says lists of up to four numbers are supported. That matches 2026.12, which removed editing of
  longer vectors. Add: "{{requires|2026.12}} Longer lists are not shown in the Customizer."
  (I haven't checked whether 2021.01 showed longer lists. Drop the version tag if it didn't.)
* The page's header is `{{requires|2019.05}}`, which is fine. The screenshots are from 2017-2019 builds and won't match
  the reworked panel; new screenshots would need a GUI build.
```

## Not covered

* Screenshots. There's no Qt in this container. Building the GUI takes over an hour here, after which I could take
  screenshots on Xvfb.
* The editor improvements (call tips, syntax colors, autocompletion details) in the release notes. They're small and
  the Editor preferences page shows them.
