from pathlib import Path
from rich.console import Console
from rich.panel import Panel

from smart_file_intelligence.display import (
    show_analytics,
    show_storage_bars,
    show_file_type_bars,
    show_duplicates,
    show_largest_files,
    show_review_summary,
)

from smart_file_intelligence.reporter import create_report

console = Console()


def show_menu():
    """Display the main analysis menu."""
    console.print(
        Panel(
            "[bold]What would you like to analyse?[/bold]\n\n"
            "1. Full analysis\n"
            "2. Storage\n"
            "3. File types\n"
            "4. Duplicates\n"
            "5. Largest files\n"
            "6. Old files\n"
            "7. Generate report\n"
            "8. Exit",
            title="SMART FILE INTELLIGENCE",
            expand=False,
        )
    )


def get_menu_choice():
    """Get a valid menu choice from the user."""
    while True:
        choice = input("\nSelect an option [1-8]: ").strip()

        if choice in {"1", "2", "3", "4", "5", "6", "7", "8"}:
            return choice

        console.print("[red]Invalid choice. Please enter a number from 1 to 8.[/red]")


def run_menu(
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
    total_files,
):
    """Run the main interactive analysis menu."""

    while True:
        show_menu()
        choice = get_menu_choice()

        if choice == "1":
            show_analytics(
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
            )

            show_storage_bars(storage_by_extension)

            show_file_type_bars(
                extension_counts,
                total_files,
            )

            show_largest_files(largest_files)

            show_review_summary(
                old_files,
                very_old_files,
                duplicate_savings,
            )

            show_duplicates(duplicates)

        elif choice == "2":
            show_analytics(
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
            )

            show_storage_bars(storage_by_extension)

        elif choice == "3":
            show_file_type_bars(
                extension_counts,
                total_files,
            )

        elif choice == "4":
            show_duplicates(duplicates)

        elif choice == "5":
            show_largest_files(largest_files)

        elif choice == "6":
            show_review_summary(
                old_files,
                very_old_files,
                duplicate_savings,
            )

        elif choice == "7":
            create_report(
                Path("report.json"),
                total_files,
                total_size,
                extension_counts,
                largest_files,
                old_files,
                very_old_files,
                duplicates,
                duplicate_savings,
                average_file_size,
                duplicate_files,
                duplicate_groups,
                duplicate_percentage,
                storage_recovery_percentage,
                most_common_file_type,
                most_common_file_count,
                largest_file_type,
                largest_file_type_size,
            )

            console.print("\n[green]Report generated successfully: report.json[/green]")

        elif choice == "8":
            console.print("\nGoodbye!")
            break

        console.print()
