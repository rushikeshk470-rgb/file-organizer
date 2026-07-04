import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def rename_files(folder):
    try:
        files = os.listdir(folder)

        for index, file in enumerate(files, start=1):
            old_path = os.path.join(folder, file)

            if os.path.isfile(old_path):
                extension = os.path.splitext(file)[1]
                new_name = f"file_{index}{extension}"
                new_path = os.path.join(folder, new_name)

                os.rename(old_path, new_path)
                logging.info(f"Renamed: {file} -> {new_name}")

        print("Files renamed successfully.")

    except Exception as e:
        logging.error(f"Rename Error: {e}")
        print("Error while renaming files.")


def sort_files(folder):
    try:
        files = os.listdir(folder)

        for file in files:
            source = os.path.join(folder, file)

            if os.path.isfile(source):
                extension = os.path.splitext(file)[1].replace(".", "").upper()

                if extension == "":
                    extension = "NO_EXTENSION"

                destination_folder = os.path.join(folder, extension)

                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(source, os.path.join(destination_folder, file))

                logging.info(f"Moved {file} to {destination_folder}")

        print("Files sorted successfully.")

    except Exception as e:
        logging.error(f"Sort Error: {e}")
        print("Error while sorting files.")


def delete_empty_folders(folder):
    try:
        for root, dirs, files in os.walk(folder, topdown=False):
            for directory in dirs:
                path = os.path.join(root, directory)

                if not os.listdir(path):
                    os.rmdir(path)
                    logging.info(f"Deleted empty folder: {path}")

        print("Empty folders cleaned.")

    except Exception as e:
        logging.error(f"Clean Error: {e}")
        print("Error while cleaning folders.")


def menu():
    while True:
        print("\n===== FILE AUTOMATION =====")
        print("1. Rename Files")
        print("2. Sort Files by Extension")
        print("3. Delete Empty Folders")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "4":
            print("Exiting...")
            break

        folder = input("Enter folder path: ")

        if not os.path.exists(folder):
            print("Folder does not exist.")
            continue

        if choice == "1":
            rename_files(folder)

        elif choice == "2":
            sort_files(folder)

        elif choice == "3":
            delete_empty_folders(folder)

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()