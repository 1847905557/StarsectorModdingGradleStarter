import subprocess
from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SKIP_DIRS = {".git", "graphics", "sounds", "__pycache__"}


def iter_paths(java_only: bool) -> Iterator[Path]:
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    )
    for name in names.decode("utf-8").split("\0"):
        if not name:
            continue
        relative = Path(name)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        if java_only and (relative.parts[0] == "tools" or relative.suffix.lower() != ".java"):
            continue
        path = ROOT / relative
        if path.is_file() and not path.is_symlink():
            yield relative


def iter_text_files(*, java_only: bool = False) -> Iterator[tuple[Path, bytes, bytes]]:
    names = b"".join(path.as_posix().encode("utf-8") + b"\0" for path in iter_paths(java_only))
    output = subprocess.check_output(
        ["git", "check-attr", "-z", "--stdin", "text", "eol"],
        cwd=ROOT,
        input=names,
    )

    # Git returns a path, attribute and value for each requested attribute
    fields = output.decode("utf-8").split("\0")[:-1]
    for i in range(0, len(fields), 6):
        name, _, text, _, _, eol = fields[i:i + 6]
        if text == "unset":
            continue

        path = ROOT / name
        content = path.read_bytes()
        if text != "set" and b"\0" in content:
            continue

        ending = b"\r\n" if eol == "crlf" else b"\n"
        yield path, content, ending
