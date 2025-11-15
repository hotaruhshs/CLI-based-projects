# File Organizer CLI

A command-line tool to automatically organize files in a directory by their extensions.

## Features

- Organize files into categorized folders (Images, Documents, Videos, etc.)
- Preview organization with dry-run mode
- List files grouped by extension
- Supports multiple file categories

## Usage

```bash
# Organize files in a directory
python file_organizer.py organize /path/to/directory

# Preview organization without moving files
python file_organizer.py organize /path/to/directory --dry-run

# List files grouped by extension
python file_organizer.py list /path/to/directory

# Show help
python file_organizer.py help
```

## File Categories

- **Images**: .jpg, .png, .gif, .bmp, .svg, etc.
- **Documents**: .pdf, .doc, .txt, .xlsx, .ppt, etc.
- **Videos**: .mp4, .avi, .mkv, .mov, etc.
- **Audio**: .mp3, .wav, .flac, .aac, etc.
- **Archives**: .zip, .rar, .7z, .tar, etc.
- **Code**: .py, .js, .java, .cpp, etc.
- **Web**: .html, .css, .json, .xml, etc.
- **Others**: All other file types

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)
