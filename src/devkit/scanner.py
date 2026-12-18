from collections import Counter
from pathlib import Path

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "node_modules",
    "__pycache__", ".mypy_cache", ".pytest_cache", "dist", "build",
}
MARKERS = ("TODO", "FIXME", "XXX")


def iter_files(root: Path):
    root = root.resolve()
    for path in root.rglob("*"):
        if path.is_file():
            try:
                relative = path.relative_to(root)
            except ValueError:
                continue
            if not any(part in SKIP_DIRS for part in relative.parts):
                yield path


def project_summary(root: Path):
    counts = Counter()
    total_bytes = 0
    total_files = 0
    for path in iter_files(root):
        try:
            size = path.stat().st_size
        except OSError:
            continue
        counts[path.suffix.lower() or "[no extension]"] += 1
        total_bytes += size
        total_files += 1
    return {
        "root": str(root.resolve()),
        "files": total_files,
        "bytes": total_bytes,
        "extensions": counts,
    }


def looks_like_text(path: Path):
    try:
        sample = path.read_bytes()[:8192]
    except OSError:
        return False
    return b"\\0" not in sample


def find_markers(root: Path):
    results = []
    for path in iter_files(root):
        if not looks_like_text(path):
            continue
        try:
            with path.open("r", encoding="utf-8", errors="replace") as handle:
                for line_number, line in enumerate(handle, start=1):
                    found = [marker for marker in MARKERS if marker in line]
                    if found:
                        results.append({
                            "path": str(path.relative_to(root.resolve())),
                            "line": line_number,
                            "markers": found,
                            "text": line.strip(),
                        })
        except OSError:
            continue
    return results


def find_large_files(root: Path, minimum_bytes: int):
    results = []
    for path in iter_files(root):
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size >= minimum_bytes:
            results.append((path, size))
    return sorted(results, key=lambda item: item[1], reverse=True)
