#!/usr/bin/env python3
"""
File Organizer CLI
A command-line tool to organize files in a directory by their extensions.
"""

import os
import shutil
import sys
from pathlib import Path

class FileOrganizer:
    def __init__(self):
        self.extension_categories = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp'],
            'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
            'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
            'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
            'Code': ['.py', '.js', '.java', '.cpp', '.c', '.h', '.cs', '.php', '.rb', '.go', '.rs'],
            'Web': ['.html', '.css', '.scss', '.less', '.json', '.xml'],
        }

    def get_category(self, extension):
        """Get the category for a file extension."""
        extension = extension.lower()
        for category, extensions in self.extension_categories.items():
            if extension in extensions:
                return category
        return 'Others'

    def organize(self, directory, dry_run=False):
        """Organize files in the given directory."""
        directory = Path(directory).resolve()
        
        if not directory.exists():
            print(f"✗ Error: Directory '{directory}' does not exist.")
            return

        if not directory.is_dir():
            print(f"✗ Error: '{directory}' is not a directory.")
            return

        files_to_move = []
        
        # Scan directory for files
        for item in directory.iterdir():
            if item.is_file():
                extension = item.suffix
                if extension:
                    category = self.get_category(extension)
                    files_to_move.append((item, category))

        if not files_to_move:
            print("No files to organize.")
            return

        print(f"\n{'=' * 60}")
        print(f"File Organization {'(DRY RUN)' if dry_run else ''}")
        print(f"{'=' * 60}\n")

        # Group files by category
        categories = {}
        for file_path, category in files_to_move:
            if category not in categories:
                categories[category] = []
            categories[category].append(file_path)

        # Display and move files
        for category, files in sorted(categories.items()):
            print(f"\n{category}/ ({len(files)} files)")
            category_dir = directory / category
            
            if not dry_run:
                category_dir.mkdir(exist_ok=True)
            
            for file_path in files:
                destination = category_dir / file_path.name
                print(f"  → {file_path.name}")
                
                if not dry_run:
                    try:
                        shutil.move(str(file_path), str(destination))
                    except Exception as e:
                        print(f"    ✗ Error moving file: {e}")

        print(f"\n{'=' * 60}")
        if dry_run:
            print("This was a dry run. No files were moved.")
            print("Run without --dry-run to actually organize files.")
        else:
            print(f"✓ Successfully organized {len(files_to_move)} files!")
        print(f"{'=' * 60}\n")

    def list_files(self, directory):
        """List files in the directory grouped by extension."""
        directory = Path(directory).resolve()
        
        if not directory.exists():
            print(f"✗ Error: Directory '{directory}' does not exist.")
            return

        files_by_ext = {}
        
        for item in directory.iterdir():
            if item.is_file():
                ext = item.suffix if item.suffix else '(no extension)'
                if ext not in files_by_ext:
                    files_by_ext[ext] = []
                files_by_ext[ext].append(item.name)

        if not files_by_ext:
            print("No files found in the directory.")
            return

        print(f"\n{'=' * 60}")
        print(f"Files in: {directory}")
        print(f"{'=' * 60}\n")

        for ext in sorted(files_by_ext.keys()):
            files = files_by_ext[ext]
            print(f"{ext} ({len(files)} files):")
            for filename in sorted(files):
                print(f"  - {filename}")

        print(f"\n{'=' * 60}\n")

def print_help():
    """Print help message."""
    help_text = """
File Organizer CLI - Organize files by their extensions

Usage:
    python file_organizer.py organize <directory>           Organize files in directory
    python file_organizer.py organize <directory> --dry-run Preview organization without moving
    python file_organizer.py list <directory>               List files grouped by extension
    python file_organizer.py help                           Show this help message

Examples:
    python file_organizer.py organize ~/Downloads
    python file_organizer.py organize ~/Downloads --dry-run
    python file_organizer.py list ~/Desktop

File Categories:
    - Images: .jpg, .png, .gif, etc.
    - Documents: .pdf, .doc, .txt, etc.
    - Videos: .mp4, .avi, .mkv, etc.
    - Audio: .mp3, .wav, .flac, etc.
    - Archives: .zip, .rar, .7z, etc.
    - Code: .py, .js, .java, etc.
    - Web: .html, .css, .json, etc.
    - Others: Everything else
    """
    print(help_text)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    organizer = FileOrganizer()
    command = sys.argv[1].lower()

    if command == 'organize':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a directory path.")
            return
        
        directory = sys.argv[2]
        dry_run = '--dry-run' in sys.argv
        organizer.organize(directory, dry_run=dry_run)

    elif command == 'list':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a directory path.")
            return
        
        directory = sys.argv[2]
        organizer.list_files(directory)

    elif command == 'help':
        print_help()

    else:
        print(f"✗ Unknown command: {command}")
        print_help()

if __name__ == '__main__':
    main()
