
import os
import shutil

# Get the folder path from the user
folder_path = input("Enter the folder path to organize: ").strip()

# Check whether the folder exists
if not os.path.isdir(folder_path):
    print("Error: Folder does not exist.")
    exit()

# Define file categories
file_categories = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".zip": "Archives",
    ".rar": "Archives",
    ".py": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code"
}

# Track file counts
moved_count = 0
skipped_count = 0

# Scan files in the selected folder
for filename in os.listdir(folder_path):

    source_path = os.path.join(folder_path, filename)

    # Skip folders
    if not os.path.isfile(source_path):
        continue

    # Get file extension
    extension = os.path.splitext(filename)[1].lower()

    # Identify category
    category = file_categories.get(extension)

    # Skip unsupported files
    if category is None:
        print(f"Skipped: {filename}")
        skipped_count += 1
        continue

    # Create destination folder
    destination_folder = os.path.join(folder_path, category)
    os.makedirs(destination_folder, exist_ok=True)

    # Set destination path
    destination_path = os.path.join(destination_folder, filename)

    # Handle duplicate filenames
    if os.path.exists(destination_path):
        name, ext = os.path.splitext(filename)
        counter = 1

        while os.path.exists(destination_path):
            new_filename = f"{name}_{counter}{ext}"
            destination_path = os.path.join(
                destination_folder, new_filename
            )
            counter += 1

    # Move the file safely
    try:
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename} -> {category}")
        moved_count += 1

    except (PermissionError, OSError) as error:
        print(f"Could not move {filename}: {error}")
        skipped_count += 1

# Display execution summary
print("\n========== ORGANIZATION SUMMARY ==========")
print(f"Files moved: {moved_count}")
print(f"Files skipped: {skipped_count}")
print("File organization completed!")
