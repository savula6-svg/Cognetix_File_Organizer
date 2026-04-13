import os
import shutil

def organize_files(path):
    if not os.path.exists(path):
        print("Folder not found!")
        return

    files = os.listdir(path)

    for file in files:
        file_path = os.path.join(path, file)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Get extension
        if "." in file:
            ext = file.split(".")[-1].lower()
        else:
            ext = "others"

        folder = os.path.join(path, ext.upper())

        # Create folder if not exists
        if not os.path.exists(folder):
            os.makedirs(folder)

        new_path = os.path.join(folder, file)

        # Avoid overwrite
        count = 1
        while os.path.exists(new_path):
            name, extension = os.path.splitext(file)
            new_file = f"{name}_{count}{extension}"
            new_path = os.path.join(folder, new_file)
            count += 1

        shutil.move(file_path, new_path)

    print("Files organized successfully!")


# MAIN
path = input("Enter folder path: ")
organize_files(path)