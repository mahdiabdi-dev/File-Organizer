from pathlib import Path
import argparse
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z"],
}


def get_category(suffix):
    """Return the category name for a file extension."""
    for category, extensions in CATEGORIES.items():
        if suffix.lower() in extensions:
            return category
    return "Others"


def organize(folder, apply=False):
    folder = Path(folder)
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    count = 0
    for item in folder.iterdir():
        if not item.is_file():
            continue

        target_dir = folder / get_category(item.suffix)
        target = target_dir / item.name

        if target.exists():
            print(f"Skipped (already exists): {item.name}")
            continue

        print(f"{item.name} -> {target_dir.name}/")
        if apply:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        count += 1

    mode = "Moved" if apply else "Would move"
    print(f"\n{mode} {count} file(s).")


def main():
    parser = argparse.ArgumentParser(description="Organize files by type.")
    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument("--apply", action="store_true",
                        help="Actually move the files (default is preview only)")
    args = parser.parse_args()
    organize(args.folder, args.apply)


if __name__ == "__main__":
    main()