from pathlib import Path
import hashlib
from collections import defaultdict


def calculate_file_hash(path: Path) -> str:
    """Return the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with path.open("rb") as file:
            while chunk := file.read(8192):
                sha256.update(chunk)
    except OSError:
        return ""

    return sha256.hexdigest()


def group_files_by_size(files: list[Path]) -> dict[int, list[Path]]:
    """Group files that have the same size."""
    size_groups = defaultdict(list)

    for path in files:
        try:
            size = path.stat().st_size
            size_groups[size].append(path)
        except OSError:
            continue

    return size_groups


def find_duplicate_candidates(
    files: list[Path],
) -> dict[int, list[Path]]:
    """Return groups of files that share the same size."""
    size_groups = group_files_by_size(files)

    duplicate_candidates = {
        size: paths for size, paths in size_groups.items() if len(paths) > 1
    }

    return duplicate_candidates


def find_duplicates(
    files: list[Path],
) -> dict[str, list[Path]]:
    """Find files with identical contents."""
    candidates = find_duplicate_candidates(files)

    hash_groups = defaultdict(list)

    for paths in candidates.values():
        for path in paths:
            file_hash = calculate_file_hash(path)

            if file_hash:
                hash_groups[file_hash].append(path)

    duplicates = {
        file_hash: paths for file_hash, paths in hash_groups.items() if len(paths) > 1
    }

    return duplicates


def calculate_duplicate_savings(duplicates: dict[str, list[Path]]) -> int:
    """Calculate the storage that could be saved by removing duplicate copies."""
    savings = 0

    for paths in duplicates.values():
        try:
            file_size = paths[0].stat().st_size
        except OSError:
            continue

        duplicate_count = len(paths) - 1
        savings += file_size * duplicate_count

    return savings
