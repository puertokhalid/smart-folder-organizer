import argparse
import shutil
from pathlib import Path

EXTENSION_MAP: dict[str, list[str]] = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".csv", ".xlsx", ".pptx", ".md"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Audio_Video": [".mp3", ".wav", ".mp4", ".mkv", ".avi", ".mov"],
    "Code": [".py", ".php", ".js", ".html", ".css", ".json", ".sql", ".tex"],
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return category
    return "Others"


def resolve_target_path(target_dir: Path, filename: str) -> Path:
    candidate = target_dir / filename
    if not candidate.exists():
        return candidate

    stem = Path(filename).stem
    suffix = Path(filename).suffix
    counter = 1
    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = target_dir / new_name
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder_path: Path, dry_run: bool = False) -> None:
    if not folder_path.exists() or not folder_path.is_dir():
        raise FileNotFoundError(f"Directory does not exist or is not a folder: {folder_path}")

    moved_count = 0

    for item in folder_path.iterdir():
        if not item.is_file():
            continue

        category = get_category(item.suffix)
        category_dir = folder_path / category
        destination = resolve_target_path(category_dir, item.name)

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name}  -->  {category}/{destination.name}")
        else:
            category_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
            print(f"[MOVED] {item.name}  -->  {category}/{destination.name}")

        moved_count += 1

    print(f"\nDone. Total files processed: {moved_count}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Automatically organize files in a folder by extension."
    )
    parser.add_argument(
        "path",
        type=str,
        help="Path to the target folder (e.g., ~/Downloads)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file moves without making any changes",
    )

    args = parser.parse_args()
    organize_folder(Path(args.path).expanduser().resolve(), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
