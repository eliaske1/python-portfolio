import os
import shutil
import sys
from pathlib import Path

# Define the file categories and the folders they belong to
CATEGORIES = {
    # Documents and Text
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.log'],
    # Images
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.heic'],
    # Videos
    'Videos': ['.mp4', '.mkv', '.mov', '.avi', '.wmv', '.flv', '.webm'],
    # Audio
    'Audio': ['.mp3', '.wav', '.flac', '.ogg', '.m4a'],
    # Archives/Compressed
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    # Code/Scripts
    'Code': ['.py', '.sh', '.js', '.html', '.css', '.c', '.cpp', '.java'],
    # Spreadsheets
    'Data': ['.csv', '.xlsx', '.xls'],
    # Executables/Installers
    'Programs': ['.exe', '.apk', '.deb'],
}

def organize_files(directory):
    """Organizes files in the given directory into category folders."""
    
    print(f"\n--- Starting file organization in: {directory} ---")
    files_moved = 0
    
    for item in os.listdir(directory):
        item_path = Path(directory) / item
        
        # Skip directories and the script itself
        if item_path.is_dir() or item == 'file_organizer.py':
            continue

        # Get the file extension
        extension = item_path.suffix.lower()
        
        # Determine the target category folder
        category_folder = 'Other' 
        for category, extensions in CATEGORIES.items():
            if extension in extensions:
                category_folder = category
                break
        
        # Define the target folder path
        target_dir = Path(directory) / category_folder
        
        # 1. Create the category folder if it doesn't exist
        if not target_dir.exists():
            target_dir.mkdir()
            print(f"Created folder: {category_folder}")
            
        # 2. Move the file
        try:
            shutil.move(str(item_path), str(target_dir / item))
            print(f"  Moved: {item:<30} -> {category_folder}")
            files_moved += 1
        except Exception as e:
            print(f"  ERROR moving {item}: {e}")
            
    print(f"\n--- Organization Complete: {files_moved} files moved. ---")


def undo_organization(directory):
    """
    Moves all files from category folders (except 'Other') back 
    to the main directory.
    """
    
    print(f"\n--- Starting undo operation in: {directory} ---")
    files_moved = 0
    
    # Identify all category folders that exist
    category_names = list(CATEGORIES.keys())
    
    for category_name in category_names:
        category_dir = Path(directory) / category_name
        
        # Check if the category folder exists
        if not category_dir.is_dir():
            continue
            
        print(f"Processing folder: {category_name}")

        # Loop through all items inside the category folder
        for item in os.listdir(category_dir):
            item_path = category_dir / item
            
            # Skip directories within category folders
            if item_path.is_dir():
                continue

            # Define the target path (back to the main directory)
            target_path = Path(directory) / item
            
            # Move the file back
            try:
                shutil.move(str(item_path), str(target_path))
                print(f"  Returned: {item:<30} <- {category_name}")
                files_moved += 1
            except Exception as e:
                print(f"  ERROR returning {item}: {e}")

        # After moving files, try to remove the now-empty folder
        try:
            category_dir.rmdir()
            print(f"  Removed empty folder: {category_name}")
        except OSError:
            # If the folder is not empty (e.g., contains 'Other' folder or hidden files), just skip
            pass
            
    print(f"\n--- Undo Complete: {files_moved} files returned. ---")


if __name__ == "__main__":
    # The script should operate on the current working directory
    current_directory = os.getcwd() 
    
    # Check for command line arguments
    if len(sys.argv) < 2:
        print("Usage: python file_organizer.py <organize|undo>")
        sys.exit(1)
        
    action = sys.argv[1].lower()
    
    if action == 'organize':
        organize_files(current_directory)
    elif action == 'undo':
        undo_organization(current_directory)
    else:
        print(f"Unknown command: '{action}'. Use 'organize' or 'undo'.")
        sys.exit(1)
