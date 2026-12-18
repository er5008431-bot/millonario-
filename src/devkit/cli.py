import argparse
from pathlib import Path

from devkit import __version__
from devkit.scanner import find_large_files, find_markers, project_summary


def format_size(size):
    units = ("B", "KB", "MB", "GB", "TB")
    value = float(size)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} TB"


def existing_directory(value):
    path = Path(value).expanduser()
    if not path.exists() or not path.is_dir():
        raise argparse.ArgumentTypeError(f"not a directory: {value}")
    return path.resolve()


def command_summary(args):
    data = project_summary(args.directory)
    print("DevKit project summary")
    print(f"Root: {data['root']}")
    print(f"Files scanned: {data['files']}")
    print(f"Total size: {format_size(data['bytes'])}")
    print("\\nFile types:")
    for extension, count in data["extensions"].most_common():
        print(f"  {extension:<18} {count:>5}")


def command_todos(args):
    results = find_markers(args.directory)
    if not results:
        print("No TODO, FIXME, or XXX markers found.")
        return
    print(f"Found {len(results)} marker(s):")
    for item in results:
        print(f"{item['path']}:{item['line']}: [{', '.join(item['markers'])}] {item['text']}")


def command_large_files(args):
    minimum_bytes = int(args.min_size * 1024 * 1024)
    results = find_large_files(args.directory, minimum_bytes)
    if not results:
        print(f"No files at or above {args.min_size:g} MB found.")
        return
    print(f"Files at or above {args.min_size:g} MB:")
    for path, size in results:
        print(f"{format_size(size):>10}  {path.relative_to(args.directory)}")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="devkit",
        description="A lightweight toolkit for inspecting software projects.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary = subparsers.add_parser("summary", help="summarize files and project size")
    summary.add_argument("directory", nargs="?", type=existing_directory, default=Path(".").resolve())
    summary.set_defaults(func=command_summary)

    todos = subparsers.add_parser("todos", help="find TODO, FIXME, and XXX markers")
    todos.add_argument("directory", nargs="?", type=existing_directory, default=Path(".").resolve())
    todos.set_defaults(func=command_todos)

    large = subparsers.add_parser("large-files", help="find files above a size threshold")
    large.add_argument("directory", nargs="?", type=existing_directory, default=Path(".").resolve())
    large.add_argument("--min-size", type=float, default=1.0, help="minimum size in MB")
    large.set_defaults(func=command_large_files)
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    if getattr(args, "min_size", 0) < 0:
        parser.error("--min-size must be zero or greater")
    args.func(args)


if __name__ == "__main__":
    main()
