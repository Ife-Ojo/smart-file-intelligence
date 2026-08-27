import json
from pathlib import Path


def create_report(
    output_path: Path,
    total_files: int,
    total_size: int,
    extension_counts: dict[str, int],
    largest_files: list[tuple[Path, int]],
    old_files: list[tuple[Path, object]],
    very_old_files: list[tuple[Path, object]],
    duplicates: dict[str, list[Path]],
    duplicate_savings: int,
    average_file_size: float,
    duplicate_files: int,
    duplicate_groups: int,
    duplicate_percentage: float,
    storage_recovery_percentage: float,
    most_common_file_type: str,
    most_common_file_count: int,
    largest_file_type: str,
    largest_file_type_size: int,
):
    report = {
        "total_files": total_files,
        "total_size": total_size,
        "average_file_size": average_file_size,
        "extension_counts": extension_counts,
        "most_common_file_type": {
            "extension": most_common_file_type,
            "count": most_common_file_count,
        },
        "largest_storage_category": {
            "extension": largest_file_type,
            "size": largest_file_type_size,
        },
        "duplicate_files": duplicate_files,
        "duplicate_groups": duplicate_groups,
        "duplicate_percentage": duplicate_percentage,
        "storage_recovery_percentage": storage_recovery_percentage,
        "largest_files": [
            {"name": path.name, "path": str(path), "size": size}
            for path, size in largest_files
        ],
        "old_files": [
            {
                "name": path.name,
                "path": str(path),
                "modified": modified_time.isoformat(),
            }
            for path, modified_time in old_files
        ],
        "very_old_files": [
            {
                "name": path.name,
                "path": str(path),
                "modified": modified_time.isoformat(),
            }
            for path, modified_time in very_old_files
        ],
        "duplicates": {
            file_hash: [path.name for path in paths]
            for file_hash, paths in duplicates.items()
        },
        "potential_storage_savings": duplicate_savings,
    }

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)