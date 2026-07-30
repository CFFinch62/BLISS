"""Euphoria LanguageProvider: syntax highlighting and script execution for Bliss IDE.

Runs via `exu`, the Euphoria interpreter's non-interactive back end
(verified working: `exu file.ex` executes the script and exits with the
script's output on stdout/stderr). The run command is exposed as an
editable "Command:" toolbar field, same as Apple IDE's APL provider, so
switching interpreters (e.g. a newer OpenEuphoria `eui`) is a text-field
edit rather than a code change.

The bundled Euphoria 3.1 interpreter looks for its standard include
library (get.e, machine.e, ...) via the EUDIR environment variable
rather than relative to argv[0] — its compiled-in fallback
(~/euphoria/include) doesn't exist on this machine, so `include`
statements fail without it (verified: "can't find machine.e"). The
provider sets EUDIR to the bundled euphoria/ directory whenever the
surrounding environment doesn't already define one, so a real
system-wide Euphoria install (per euphoria/install.doc) still takes
precedence.

Keyword/builtin lists are taken verbatim from euphoria/bin/keywords.e,
the same table the bundled `ed` editor and `eprint` pretty-printer use
for syntax coloring.
"""

from __future__ import annotations

import re
import shlex
import tempfile
from pathlib import Path
from typing import List, Optional

from PyQt6.QtCore import QProcess, QProcessEnvironment, QSettings
from PyQt6.QtGui import QTextDocument
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QWidget

from app.language import LanguageProvider
from app.syntax import HighlightRule, RuleBasedHighlighter, keyword_rule
from app.themes import SyntaxColors

# The Euphoria 3.1 distribution this IDE targets; see
# LANGUAGES/euphoria/install.doc for why EUDIR matters.
EUPHORIA_ROOT = Path(
    "/home/chuck/Dropbox/Programming/Languages_and_Code/Programming_Projects/"
    "Programming_Tools/LANGUAGES/euphoria"
)
EUPHORIA_EXU = EUPHORIA_ROOT / "bin" / "exu"

DEFAULT_COMMAND_TEMPLATE = f"{EUPHORIA_EXU} {{file}}"

# From euphoria/bin/keywords.e
EUPHORIA_KEYWORDS = [
    "if", "end", "then", "procedure", "else", "for", "return",
    "do", "elsif", "while", "type", "constant", "to", "and", "or",
    "exit", "function", "global", "by", "not", "include",
    "with", "without", "xor",
]

EUPHORIA_BUILTINS = [
    "length", "puts", "integer", "sequence", "position", "object",
    "append", "prepend", "print", "printf",
    "clear_screen", "floor", "getc", "gets", "get_key",
    "rand", "repeat", "atom", "compare", "find", "match",
    "time", "command_line", "open", "close", "trace", "getenv",
    "sqrt", "sin", "cos", "tan", "log", "system", "date", "remainder",
    "power", "machine_func", "machine_proc", "abort", "peek", "poke",
    "call", "sprintf", "arctan", "and_bits", "or_bits", "xor_bits",
    "not_bits", "pixel", "get_pixel", "mem_copy", "mem_set",
    "c_proc", "c_func", "routine_id", "call_proc", "call_func",
    "poke4", "peek4s", "peek4u", "profile", "equal", "system_exec",
    "platform", "task_create", "task_schedule", "task_yield",
    "task_self", "task_suspend", "task_list",
    "task_status", "task_clock_stop", "task_clock_start", "find_from",
    "match_from",
]


def _euphoria_rules() -> List[HighlightRule]:
    return [
        keyword_rule(EUPHORIA_KEYWORDS, "keyword"),
        keyword_rule(EUPHORIA_BUILTINS, "builtin"),
        HighlightRule(re.compile(r"-?#[0-9A-Fa-f]+"), "number"),
        HighlightRule(re.compile(r"\b\d+\.?\d*(?:[eE][+-]?\d+)?\b"), "number"),
        HighlightRule(re.compile(r'"(?:\\.|[^"\\])*"'), "string"),
        HighlightRule(re.compile(r"'(?:\\.|[^'\\])*'"), "string"),
        HighlightRule(re.compile(r"--.*"), "comment"),
    ]


class EuphoriaHighlighter(RuleBasedHighlighter):
    def __init__(self, document: QTextDocument, syntax_colors: SyntaxColors):
        super().__init__(document, syntax_colors, _euphoria_rules())


class EuphoriaLanguageProvider(LanguageProvider):
    """Runs Euphoria scripts with a user-editable interpreter command."""

    def __init__(self):
        self._settings = QSettings("BlissIDE", "Bliss IDE")
        self._command_template = self._settings.value("euphoria/command", DEFAULT_COMMAND_TEMPLATE)
        self._process: Optional[QProcess] = None
        self._temp_path: Optional[Path] = None

    @property
    def name(self) -> str:
        return "Euphoria"

    @property
    def file_extensions(self) -> List[str]:
        return [".ex", ".exw", ".exu", ".e", ".ew"]

    def create_highlighter(self, document: QTextDocument, syntax_colors: SyntaxColors) -> EuphoriaHighlighter:
        return EuphoriaHighlighter(document, syntax_colors)

    def create_toolbar_widget(self, parent: QWidget) -> QWidget:
        container = QWidget(parent)
        layout = QHBoxLayout(container)
        layout.setContentsMargins(8, 0, 0, 0)
        layout.setSpacing(4)
        layout.addWidget(QLabel("Command:"))

        field = QLineEdit(container)
        field.setText(self._command_template)
        field.setMinimumWidth(260)
        field.setToolTip("Run command template. {file} is replaced with the script's temp path.")
        field.editingFinished.connect(lambda: self._set_command(field.text()))
        layout.addWidget(field)
        return container

    def _set_command(self, text: str) -> None:
        text = text.strip() or DEFAULT_COMMAND_TEMPLATE
        self._command_template = text
        self._settings.setValue("euphoria/command", text)

    def run(self, source: str, terminal) -> None:
        self._stop_process()

        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".ex", delete=False, encoding="utf-8")
        tmp.write(source)
        tmp.close()
        self._temp_path = Path(tmp.name)

        try:
            tokens = shlex.split(self._command_template)
        except ValueError as exc:
            terminal.write(f"[error] Invalid command template: {exc}")
            return
        if not tokens:
            terminal.write("[error] Command field is empty")
            return

        args = [str(self._temp_path) if tok == "{file}" else tok for tok in tokens[1:]]

        process = QProcess()
        process.setProgram(tokens[0])
        process.setArguments(args)
        process.setProcessEnvironment(self._build_environment())
        process.readyReadStandardOutput.connect(lambda: self._forward_output(process, terminal))
        process.readyReadStandardError.connect(lambda: self._forward_error(process, terminal))
        process.finished.connect(lambda code, _status: self._on_finished(code, terminal))
        process.errorOccurred.connect(lambda _err: self._on_process_error(process, terminal))
        self._process = process
        process.start()

    def _build_environment(self) -> QProcessEnvironment:
        # exu locates its standard include/ library via EUDIR; default to
        # the bundled Euphoria distribution when the shell hasn't already
        # exported one for a real system install (see install.doc).
        env = QProcessEnvironment.systemEnvironment()
        if not env.contains("EUDIR"):
            env.insert("EUDIR", str(EUPHORIA_ROOT))
        return env

    def _on_process_error(self, process: QProcess, terminal) -> None:
        if process.error() == QProcess.ProcessError.FailedToStart:
            terminal.write(
                f"[error] Could not start '{process.program()}' — check that the "
                "bundled Euphoria interpreter is present, or fix the Command field above."
            )
        else:
            terminal.write(f"[error] {process.errorString()}")

    def handle_input(self, text: str, terminal) -> None:
        if self._process is not None and self._process.state() == QProcess.ProcessState.Running:
            self._process.write((text + "\n").encode("utf-8"))
        else:
            terminal.write("[No running process to receive input]")

    def _forward_output(self, process: QProcess, terminal) -> None:
        data = bytes(process.readAllStandardOutput().data())
        if data:
            terminal.write(self._decode(data))

    def _forward_error(self, process: QProcess, terminal) -> None:
        data = bytes(process.readAllStandardError().data())
        if data:
            terminal.write(self._decode(data))

    def _decode(self, data: bytes) -> str:
        return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")

    def _on_finished(self, exit_code: int, terminal) -> None:
        terminal.write(f"\n[Process exited with code {exit_code}]")
        self._cleanup_temp_file()
        self._process = None

    def _stop_process(self) -> None:
        if self._process is not None:
            self._process.kill()
            self._process.waitForFinished(1000)
            self._process = None
        self._cleanup_temp_file()

    def _cleanup_temp_file(self) -> None:
        if self._temp_path is not None and self._temp_path.exists():
            self._temp_path.unlink(missing_ok=True)
        self._temp_path = None
