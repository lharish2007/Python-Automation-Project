import os
import shutil

folder = "My_Files"

for file in os.listdir(folder):
    file_path = os.path.join(folder, file)

    if os.path.isfile(file_path):
        extension = file.split(".")[-1]
        new_folder = os.path.join(folder, extension)

        if not os.path.exists(new_folder):
            os.mkdir(new_folder)

        shutil.move(file_path, new_folder)

print("Files organized successfully!")
