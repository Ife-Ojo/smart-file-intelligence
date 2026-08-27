import argparse
from pathlib import Path

from smart_file_intelligence.menu import run_menu

from smart_file_intelligence.analyzer import (
    calculate_total_size,
    count_extensions,
    find_files,
    find_largest_files,
    find_old_files,
)

from smart_file_intelligence.duplicates import (
    calculate_duplicate_savings,
    find_duplicates,
)

from smart_file_intelligence.analytics import (
    calculate_average_file_size,
    count_duplicate_files,
    count_duplicate_groups,
    calculate_duplicate_percentage,
    find_most_common_file_type,
    calculate_storage_by_extension,
    find_largest_file_type,
    calculate_storage_recovery_percentage,
)

from smart_file_intelligence.display import show_header


def positive_int(value: str) -> int:
    """Return a positive integer or raise an argparse error."""
    number = int(value)

    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")

    return number


def main():
    parser = argparse.ArgumentParser(description="Analyze files in a directory")

    parser.add_argument("path", help="Path to the directory you want to analyze")

    parser.add_argument(
        "--largest",
        type=positive_int,
        default=5,
        help="Number of largest files to display",
    )

    args = parser.parse_args()

    folder = Path(args.path)

    if not folder.exists():
        print("Error: the specified path does not exist.")
        raise SystemExit(1)

    if not folder.is_dir():
        print("Error: the specified path is not a directory.")
        raise SystemExit(1)

    show_header()

    files = find_files(folder)
    total_size = calculate_total_size(files)
    extension_counts = count_extensions(files)
    largest_files = find_largest_files(files, limit=args.largest)
    old_files = find_old_files(files, days=365)
    very_old_files = find_old_files(files, days=730)
    duplicates = find_duplicates(files)
    duplicate_savings = calculate_duplicate_savings(duplicates)

    storage_recovery_percentage = calculate_storage_recovery_percentage(
        total_size,
        duplicate_savings,
    )

    average_file_size = calculate_average_file_size(files, total_size)

    duplicate_files = count_duplicate_files(duplicates)
    duplicate_groups = count_duplicate_groups(duplicates)

    duplicate_percentage = calculate_duplicate_percentage(
        len(files),
        duplicate_files,
    )

    most_common_file_type, most_common_file_count = find_most_common_file_type(
        extension_counts
    )

    storage_by_extension = calculate_storage_by_extension(files)

    largest_file_type, largest_file_type_size = find_largest_file_type(
        storage_by_extension
    )

    run_menu(
        total_size,
        average_file_size,
        duplicate_files,
        duplicate_groups,
        duplicate_percentage,
        duplicate_savings,
        storage_recovery_percentage,
        most_common_file_type,
        most_common_file_count,
        largest_file_type,
        largest_file_type_size,
        storage_by_extension,
        extension_counts,
        largest_files,
        old_files,
        very_old_files,
        duplicates,
        len(files),
    )


if __name__ == "__main__":
    main()
