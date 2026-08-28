# BLISS

![BLISS banner](bliss_banner.svg)

A lightweight PyQt6 IDE for Euphoria, built on the Base IDE skeleton.

## Features
- Top menu bar (File, Edit, View, Theme, Help)
- Toolbar, including an editable **Command:** field for the run invocation
- Left file browser with bookmarks (shown by folder name, not full path; right-click to remove) and a right-click New File/New Folder/Rename/Delete menu on the tree
- Tabbed editor area with line numbers, current-line highlight, and Euphoria syntax highlighting
- Full Edit menu: Undo, Redo, Cut, Copy, Paste, Find/Replace (Ctrl+F), Indent/Dedent Selection,
  Comment Selection, and Preferences (Ctrl+,) for editor, console, and theme settings
- Console/terminal panel running the configured command, with an input line
  wired to the running process's stdin
- Status bar with cursor position
- Generic open/save workflow with error dialogs on failure
- Documentation pane (View → Toggle Documentation) for reference docs staged in `docs/`, and 16 built-in themes (Theme menu or Preferences → Theme)
- Window size, splitter layout, theme, and the run command persisted across restarts

## Requirements
Euphoria's own interpreter, `exu`. A working copy is already bundled in this
repo's sibling language directory:

```
LANGUAGES/euphoria/bin/exu
```

The default **Command:** field points straight at that binary, so running a
script works out of the box with no PATH setup. If you have your own
Euphoria install (per `LANGUAGES/euphoria/install.doc`), edit the Command
field to just `exu {file}` and it'll use your system copy instead —
`{file}` is replaced with the script's temp file path; everything else in
the field is passed through as-is, and the change is saved automatically
with no code edits needed.

Euphoria's standard library (`get.e`, `machine.e`, `sequence.e`, ...) is
found via the `EUDIR` environment variable, not relative to the
interpreter. If `EUDIR` isn't already set in your shell, the provider sets
it to the bundled `LANGUAGES/euphoria` directory automatically so
`include` statements resolve correctly either way.

## Run
```bash
cd "/home/chuck/Dropbox/Programming/Languages_and_Code/Programming_Projects/Programming_Tools/IDES/IDE_Suite 2/BLISS"
./run.sh
```
`run.sh` creates `venv/` and installs requirements automatically (via
`setup.sh`) on first run, then launches the app. Run `./setup.sh` directly
if you just want to (re)provision the environment without launching.

## Build a standalone binary
```bash
source venv/bin/activate
python build.py
```
Produces a self-contained app in `dist/BLISS/` via PyInstaller (see
`build.py` and the generated `BLISS.spec`). This only bundles the IDE
itself — the end user still needs a Euphoria interpreter installed (or the
Command field pointed at one).

## Euphoria support
`app/euphoria_language.py`'s `EuphoriaLanguageProvider`:
- `create_highlighter` — `EuphoriaHighlighter` (plain `RuleBasedHighlighter`,
  since Euphoria's `--` comment is single-line only): keywords and builtins
  taken verbatim from `LANGUAGES/euphoria/bin/keywords.e` (the same table
  the bundled `ed` editor and `eprint` pretty-printer use), `'...'`/`"..."`
  strings, decimal numbers (with optional exponent), and `#`-prefixed
  hexadecimal numbers.
- `file_extensions` — `.ex`, `.exw`, `.exu`, `.e`, `.ew`.
- `create_toolbar_widget` — the editable "Command:" field described above.
- `run` — `shlex.split()`s the command template, substitutes the literal
  `{file}` token with the temp script path as a single argument (avoiding
  shell-quoting issues), sets `EUDIR` when the environment doesn't already
  define one, and spawns it via `QProcess`. A `FailedToStart` error
  produces a clear message rather than a silent failure.

## Examples
`examples/basics/` has a few small `.ex` scripts (hello world, arithmetic,
loops and functions) to try via **Run** once the IDE is open.

## Documentation pane
A tabbed, "DOCUMENTATION"-labeled reader sits at the far right of the
window, always full height, independently resizable, toggled from
**View → Toggle Documentation**. It loads every plain text, Markdown, or
HTML file already staged in `docs/` automatically the first time it's
shown, so there's nothing to hunt for; double-clicking a specific one in
the file browser opens (or focuses) just that tab instead of an editor
tab. If `docs/` is empty, a dialog says so instead of opening a blank
panel.

## Themes
Themes are JSON files in `themes/`, picked from the Theme menu or Edit →
Preferences → Theme. Drop your own `<name>.json` into
`~/.config/bliss_ide/themes/` to add a custom one — any color field you
don't specify falls back to the Dark theme's value.

## License
MIT — see [LICENSE](LICENSE).
