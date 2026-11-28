# Smart Folder Organizer

A lightweight, zero-dependency Python CLI tool that organizes cluttered folders by sorting files into categorized subfolders while preventing accidental overwrites.

## Features
- Groups files into **Images**, **Documents**, **Archives**, **Audio_Video**, **Code**, and **Others**.
- Safely renames duplicate files (`file_1.pdf`, `file_2.pdf`) instead of overwriting existing ones.
- Supports `--dry-run` mode to preview moves before modifying files.
- Uses only Python's standard library.

## Usage

Preview changes without moving any files:
```bash
python organizer.py ~/Downloads --dry-run
