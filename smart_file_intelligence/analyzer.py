from pathlib import Path
from datetime import datetime, timedelta


def find_files(folder: Path) -> list[Path]:
    """Return all accessible files found recursively inside a directory."""
    files = []

    try:
        paths = folder.rglob("*")

        for path in paths:
            try:
                if path.is_file():
                    files.append(path)
            except OSError:
                continue

    except OSError:
        pass

    return files


def calculate_total_size(files: list[Path]) -> int:
    """Return the combined size of all files in bytes."""
    total_size = 0

    for path in files:
        try:
            total_size += path.stat().st_size
        except OSError:
            continue

    return total_size


def count_extensions(files: list[Path]) -> dict[str, int]:
    """Return the number of files for each extension."""
    extension_counts = {}

    for path in files:
        extension = path.suffix.lower()

        if extension in extension_counts:
            extension_counts[extension] += 1
        else:
            extension_counts[extension] = 1

    return extension_counts


def find_largest_files(files: list[Path], limit: int = 5) -> list[tuple[Path, int]]:
    """Return the largest files and their sizes."""
    file_sizes = []

    for path in files:
        try:
            file_sizes.append((path, path.stat().st_size))
        except OSError:
            continue

    sorted_files = sorted(
        file_sizes,
        key=lambda item: item[1],
        reverse=True,
    )

    return sorted_files[:limit]


def find_old_files(files: list[Path], days: int = 365) -> list[tuple[Path, datetime]]:
    """Return files older than the given number of days."""
    cutoff_date = datetime.now() - timedelta(days=days)

    old_files = []

    for path in files:
        try:
            modified_time = datetime.fromtimestamp(path.stat().st_mtime)
        except OSError:
            continue

        if modified_time < cutoff_date:
            old_files.append((path, modified_time))

    return old_files
