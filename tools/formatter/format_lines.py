import argparse

from common import ROOT, iter_text_files


def format_lines(content: bytes, line_ending: bytes) -> bytes:
    normalized = content.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return normalized.replace(b"\n", line_ending)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--line-ending", choices=("auto", "lf", "crlf"), default="auto")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    changed = []
    for path, content, ending in iter_text_files():
        if args.line_ending != "auto":
            ending = b"\r\n" if args.line_ending == "crlf" else b"\n"
        converted = format_lines(content, ending)
        if converted != content:
            if not args.check:
                path.write_bytes(converted)
            changed.append((path, ending))

    for path, ending in changed:
        label = "CRLF" if ending == b"\r\n" else "LF"
        print(f"[{label}] {path.relative_to(ROOT)}")
    action = "needed" if args.check else "converted"
    print(f"Line endings {action}: {len(changed)}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
