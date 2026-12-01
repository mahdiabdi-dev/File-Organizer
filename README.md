# File Organizer

A small Python script that sorts the files in a folder into subfolders by type
(Images, Documents, Videos, Audio, Archives, Others).

By default it only **previews** what it would do. Nothing is moved until you
add `--apply`.

## Features
- Sorts files by extension, case-insensitive (`.PNG` and `.png` are treated the same)
- Safe preview mode (dry run) by default
- Skips a file instead of overwriting one with the same name
- No external libraries, only Python's standard library

## Requirements
- Python 3

## Usage

Preview only (nothing is moved):

```bash
python organizer.py "path/to/folder"
```

Actually move the files:

```bash
python organizer.py "path/to/folder" --apply
```

## Example

Before:

![Before](screenshots/before.png)

Preview (nothing is moved yet):

![Preview](screenshots/preview.png)

After running with `--apply`:

![After](screenshots/after.png)

## How it works
The script maps file extensions to categories (see `CATEGORIES` in
`organizer.py`), creates the category folders when needed, and moves each
file into the right one. Unknown extensions go to `Others`.

## Customizing
To add or change categories, edit the `CATEGORIES` dictionary at the top of
`organizer.py`.

## Author
Mahdi, [GitHub](https://github.com/mahdiabdi-dev)# File-Organizer