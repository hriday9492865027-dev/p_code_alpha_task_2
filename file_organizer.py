import os
import shutil
import logging
from automation_utils import print_status

def organize_files(source_dir, extension, dest_dir):
    """
    Moves all files with a specific extension from source_dir to dest_dir.
    
    Args:
        source_dir (str): The directory to scan.
        extension (str): The file extension to look for (e.g., '.jpg').
        dest_dir (str): The directory to move files to.
    """
    if not os.path.exists(source_dir):
        print_status(f"Source directory '{source_dir}' does not exist.", "error")
        return

    # Create destination directory if it doesn't exist
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print_status(f"Created destination directory: {dest_dir}", "info")

    files_moved = 0
    # Ensure extension starts with a dot
    if not extension.startswith('.'):
        extension = f".{extension}"

    for filename in os.listdir(source_dir):
        if filename.lower().endswith(extension.lower()):
            source_path = os.path.join(source_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            
            try:
                shutil.move(source_path, dest_path)
                logging.info(f"Moved: {filename} -> {dest_dir}")
                files_moved += 1
            except Exception as e:
                print_status(f"Failed to move {filename}: {str(e)}", "error")

    print_status(f"Successfully moved {files_moved} files with extension '{extension}'.", "success")
    return files_moved
