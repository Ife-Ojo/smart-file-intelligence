def format_size(size: int) -> str:
    """Convert a size in bytes into a human-readable string."""
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"
