
import os
import shutil

source_folder = "Images"
destination_folder = "JPG_Files"

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

# Get all files from source folder
files = os.listdir(source_folder)

count = 0

for file in files:
    if file.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)
        count += 1

print(count, "JPG files moved successfully!")
