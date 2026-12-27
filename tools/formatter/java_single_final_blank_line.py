import argparse

from common import ROOT, iter_text_files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    changed = []
    for path, content, ending in iter_text_files(java_only=True):
        converted = content.rstrip(b"\r\n") + ending
        if converted != content:
            if not args.check:
                path.write_bytes(converted)
            changed.append(path)

    for path in changed:
        print(f"[JAVA EOF] {path.relative_to(ROOT)}")
    action = "needed" if args.check else "normalized"
    print(f"Java EOF {action}: {len(changed)}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
