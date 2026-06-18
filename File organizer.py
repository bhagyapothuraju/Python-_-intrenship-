import os
import shutil

print("Program Started")

path = input("Enter folder path: ")

for file in os.listdir(path):

    full_path = os.path.join(path, file)

    if os.path.isfile(full_path):

        ext = os.path.splitext(file)[1].lower()

        if ext == ".jpg" or ext == ".png":
            folder = os.path.join(path, "Images")

        elif ext == ".pdf":
            folder = os.path.join(path, "PDFs")

        elif ext == ".mp3":
            folder = os.path.join(path, "Music")

        elif ext == ".py":
            folder = os.path.join(path, "Python_Files")

        else:
            folder = os.path.join(path, "Others")

        os.makedirs(folder, exist_ok=True)

        print("Moving:", file)

        shutil.move(full_path, os.path.join(folder, file))

print("Files organized successfully!")
