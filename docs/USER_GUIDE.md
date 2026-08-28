# BLISS User Guide

BLISS is a lightweight IDE for Euphoria, built on a shared PyQt6 shell. This guide covers everything in the interface — the menus, the editor, running your code, and how to make BLISS look and feel the way you want.

## The window
- **File browser** (left) — navigate your filesystem, bookmark folders you
  come back to often, and open files by double-clicking.
- **Editor** (center) — tabbed, one per open file.
- **Console** (below the editor by default) — where your code's output
  appears, and where you can type input for a running program.
- **Documentation pane** (far right, hidden until you open it) — a reference
  reader for whatever you stage in this project's `docs/` folder (this
  guide is staged there, which is how you're reading it in-app).

Every pane except the editor tabs can be resized by dragging its border, or
hidden entirely from the **View** menu.

## File menu
| Action | Shortcut |
|---|---|
| New | Ctrl+N |
| Open... | Ctrl+O |
| Save | Ctrl+S |
| Save As... | Ctrl+Shift+S |
| Exit | Ctrl+Q |

## Edit menu
| Action | Shortcut | What it does |
|---|---|---|
| Undo / Redo | Ctrl+Z / Ctrl+Shift+Z | Standard undo/redo |
| Cut / Copy / Paste | Ctrl+X / Ctrl+C / Ctrl+V | Standard clipboard ops |
| Find / Replace... | Ctrl+F | Search and replace in the active file |
| Indent Selection | Ctrl+] (or Tab with a selection) | Indents every selected line |
| Dedent Selection | Ctrl+[ (or Shift+Tab) | Un-indents every selected line |
| Comment Selection | Ctrl+/ | Toggles a `#` comment on every selected line |
| Preferences... | Ctrl+, | Opens the Preferences dialog (see below) |

Pressing **Enter** inside the editor auto-indents the new line to match the
line above it. Tab, with text selected, indents the whole selection instead
of inserting a tab character; Shift+Tab dedents it.

## View menu
- **Toggle File Browser** — show/hide the left panel
- **Toggle Console** — show/hide the console
- **Console Below Editor** / **Console on Right** — where the console docks
- **Toggle Documentation** — show/hide the documentation pane (see below)

## Running your code
Click **Run** to execute the toolbar's **Command:** field against your current file. Requires a Euphoria interpreter on your `PATH` — edit the Command field if yours isn't the default.

## The file browser
- Click the back/forward/up/home/refresh buttons, or type a path directly
  into the address bar and press Enter.
- **★** bookmarks the current folder. Bookmarks show just the folder's own
  name (not the full path) — hover one to see the full path in a tooltip.
- Right-click a bookmark to remove it.
- Right-click anywhere in the file tree for **New File...**, **New
  Folder...**, **Rename...**, and **Delete**.
- Double-clicking a file opens it; double-clicking a folder navigates into
  it.

## The documentation pane
Open **View → Toggle Documentation** (or double-click a file inside this
project's `docs/` folder) to open the panel on the right. It automatically
loads every plain text (`.txt`), Markdown (`.md`/`.markdown`), or HTML
(`.html`/`.htm`) file already staged in `docs/` — you don't have to open
them one at a time. If `docs/` is empty, BLISS tells you so instead of
opening a blank panel.

Stage whatever reference material is useful for what you're building —
language notes, API references, design docs — and it's one click away
without leaving the editor.

## Themes
The **Theme** menu lists every theme currently installed — 16 ship with
BLISS out of the box, covering popular editor palettes (Dracula, Nord,
Monokai, Gruvbox, Solarized, and more) alongside the built-in Dark, Light,
Grey, and High Contrast themes.

Themes are plain JSON files, not compiled in, so adding your own is just
dropping a file: put a `<name>.json` in `~/.config/bliss_ide/themes/`.
Any color you don't specify falls back to the Dark theme's value, so a
custom theme can be as small as a few overridden colors. The Theme menu
picks it up next launch.

## Preferences
**Edit → Preferences...** (Ctrl+,) opens a tabbed settings dialog:

- **Editor** — font family/size, tab width, word wrap, line numbers,
  current-line highlight, auto-indent
- **Console** — font family/size, and optional text/background color
  overrides (independent of the active theme)
- **Theme** — the same theme picker as the Theme menu
- **Shortcuts** — a reference list of every keyboard shortcut in the app

Changes apply immediately to every open tab and are saved automatically.

## Keyboard shortcuts reference
| Shortcut | Action |
|---|---|
| Ctrl+N | New file |
| Ctrl+O | Open file |
| Ctrl+S | Save |
| Ctrl+Shift+S | Save As |
| Ctrl+Q | Exit |
| Ctrl+Z / Ctrl+Shift+Z | Undo / Redo |
| Ctrl+X / Ctrl+C / Ctrl+V | Cut / Copy / Paste |
| Ctrl+F | Find / Replace |
| Ctrl+] / Ctrl+[ | Indent / Dedent selection |
| Ctrl+/ | Comment selection |
| Ctrl+, | Preferences |
