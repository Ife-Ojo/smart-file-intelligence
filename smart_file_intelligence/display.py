from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

from smart_file_intelligence.utils import format_size


def show_header():
    """Display the application title."""
    console.print(
        Panel(
            "[bold]SMART FILE INTELLIGENCE[/bold]\n"
            "File analysis and duplicate detection tool",
            expand=False,
        )
    )


def show_summary(
    total_files: int,
    duplicate_savings: int,
    old_files: int,
    very_old_files: int,
):
    """Display a summary of the analysis."""
    console.print("\n[bold]SUMMARY[/bold]")
    console.print(f"Files scanned:              {total_files}")
    console.print(f"Potential duplicate savings: {duplicate_savings}")
    console.print(f"Older than 1 year:          {old_files}")
    console.print(f"Older than 2 years:         {very_old_files}")


def show_largest_files(largest_files):
    """Display the largest files in a table."""
    table = Table(title="Largest Files")

    table.add_column("#", justify="right")
    table.add_column("File")
    table.add_column("Size", justify="right")

    for index, (path, size) in enumerate(largest_files, start=1):
        table.add_row(
            str(index),
            path.name,
            format_size(size),
        )

    console.print(table)


def show_review_summary(old_files, very_old_files, duplicate_savings):
    """Display file review and storage information."""
    table = Table(title="Storage Review")

    table.add_column("Category")
    table.add_column("Count", justify="right")

    table.add_row("Older than 1 year", str(len(old_files)))
    table.add_row("Older than 2 years", str(len(very_old_files)))

    console.print(table)

    console.print(
        Panel(
            f"Potential storage savings: {format_size(duplicate_savings)}",
            title="Storage",
        )
    )


def show_duplicates(duplicates):
    """Display duplicate files in a table."""
    if not duplicates:
        console.print(
            Panel(
                "No duplicates found.",
                title="Duplicates",
            )
        )
        return

    table = Table(title="Duplicate Files")

    table.add_column("Group", justify="right")
    table.add_column("Files")

    for index, paths in enumerate(duplicates.values(), start=1):
        filenames = "\n".join(path.name for path in paths)

        table.add_row(
            str(index),
            filenames,
        )

    console.print(table)


def show_file_types(extension_counts):
    """Display file types, counts, and percentage of total files."""
    table = Table(title="File Types")

    table.add_column("Extension")
    table.add_column("Files", justify="right")
    table.add_column("Percentage", justify="right")

    total_files = sum(extension_counts.values())

    for extension, count in sorted(
        extension_counts.items(),
        key=lambda item: item[1],
        reverse=True,
    ):
        if extension == "":
            extension = "No extension"

        percentage = (count / total_files) * 100 if total_files else 0

        table.add_row(
            extension,
            str(count),
            f"{percentage:.1f}%",
        )

    console.print(table)


def show_analytics(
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
):
    """Display analytical insights from the file scan."""
    table = Table(title="Analytics & Insights")

    table.add_column("Metric")
    table.add_column("Value", justify="right")

    table.add_row(
        "Total storage",
        format_size(total_size),
    )

    table.add_row(
        "Average file size",
        format_size(average_file_size),
    )

    table.add_row(
        "Most common file type",
        f"{most_common_file_type} ({most_common_file_count} files)",
    )

    table.add_row(
        "Largest storage category",
        f"{largest_file_type} ({format_size(largest_file_type_size)})",
    )

    table.add_row(
        "Duplicate files",
        str(duplicate_files),
    )

    table.add_row(
        "Duplicate groups",
        str(duplicate_groups),
    )

    table.add_row(
        "Duplicate percentage",
        f"{duplicate_percentage:.1f}%",
    )

    table.add_row(
        "Storage recovery potential",
        f"{storage_recovery_percentage:.1f}%",
    )

    console.print(table)

    console.print(
        Panel(
            f"Potential duplicate storage savings: "
            f"{format_size(duplicate_savings)}",
            title="Storage Opportunity",
        )
    )


def show_storage_bars(storage_by_extension):
    """Display storage usage by file extension as terminal bars."""
    if not storage_by_extension:
        return

    console.print("\n[bold]Storage by Extension[/bold]\n")

    sorted_storage = sorted(
        storage_by_extension.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    max_size = max(storage_by_extension.values())

    for extension, size in sorted_storage[:10]:
        if extension == "":
            extension = "No extension"

        bar_length = int((size / max_size) * 25)

        bar = "█" * bar_length

        console.print(f"{extension:<15} {bar:<30} {format_size(size)}\n")


def show_file_type_bars(extension_counts, total_files):
    """Display file type distribution as terminal bars."""
    if not extension_counts or total_files == 0:
        return

    console.print("\n[bold]File Type Distribution[/bold]\n")

    sorted_extensions = sorted(
        extension_counts.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    for extension, count in sorted_extensions[:10]:
        if extension == "":
            extension = "No extension"

        percentage = (count / total_files) * 100

        bar_length = int((percentage / 100) * 25)

        bar = "█" * bar_length

        console.print(f"{extension:<15} {bar:<30} {percentage:.1f}%\n")
