from pathlib import Path


def calculate_average_file_size(
    files: list[Path],
    total_size: int,
) -> float:
    """Return the average file size in bytes."""
    if not files:
        return 0

    return total_size / len(files)


def count_duplicate_files(
    duplicates: dict[str, list[Path]],
) -> int:
    """Return the total number of files involved in duplicate groups."""
    return sum(len(paths) for paths in duplicates.values())


def count_duplicate_groups(
    duplicates: dict[str, list[Path]],
) -> int:
    """Return the number of duplicate groups."""
    return len(duplicates)


def calculate_duplicate_percentage(
    total_files: int,
    duplicate_files: int,
) -> float:
    """Return the percentage of files involved in duplicate groups."""
    if total_files == 0:
        return 0

    return (duplicate_files / total_files) * 100


def find_most_common_file_type(
    extension_counts: dict[str, int],
) -> tuple[str, int]:
    """Return the most common file extension and its count."""
    if not extension_counts:
        return "", 0

    return max(
        extension_counts.items(),
        key=lambda item: item[1],
    )


def calculate_storage_by_extension(
    files: list[Path],
) -> dict[str, int]:
    """Return the total storage used by each file extension."""
    storage_by_extension = {}

    for path in files:
        extension = path.suffix.lower()

        if extension not in storage_by_extension:
            storage_by_extension[extension] = 0

        try:
            storage_by_extension[extension] += path.stat().st_size
        except OSError:
            continue

    return storage_by_extension


def find_largest_file_type(
    storage_by_extension: dict[str, int],
) -> tuple[str, int]:
    """Return the file extension using the most storage."""
    if not storage_by_extension:
        return "", 0

    return max(
        storage_by_extension.items(),
        key=lambda item: item[1],
    )


def calculate_storage_recovery_percentage(
    total_size: int,
    duplicate_savings: int,
) -> float:
    """Return the percentage of total storage that could be recovered."""
    if total_size == 0:
        return 0

    return (duplicate_savings / total_size) * 100
