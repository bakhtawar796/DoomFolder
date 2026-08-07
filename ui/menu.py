from services.scanner import scan_folder
from services.analyzer import analyze_files, find_empty_folders


def show_list(title, items):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)

    if not items:
        print("No files found.")
        return

    for file in items:
        print(file.path)


def sort_files(files):
    print("\nSort By:")
    print("1. Name")
    print("2. Size")
    print("3. Date")

    choice = input("Enter choice: ")

    if choice == "1":
        files.sort(key=lambda x: x.name.lower())

    elif choice == "2":
        files.sort(key=lambda x: x.size)

    elif choice == "3":
        files.sort(key=lambda x: x.modified_time)

    else:
        print("Invalid choice!")
        return

    show_list("Sorted Files", files)


def main_menu():

    folder_path = input("Enter folder path: ")

    files = scan_folder(folder_path)

    if files is None:
        print("Invalid folder path!")
        return

    result = analyze_files(files)
    empty_folders = find_empty_folders(folder_path)

    while True:

        print("\n" + "=" * 45)
        print("        DOOM FOLDER MENU")
        print("=" * 45)
        print("1. Storage Summary")
        print("2. Large Files")
        print("3. Old Files")
        print("4. Screenshot Files")
        print("5. ZIP Files")
        print("6. Duplicate Files")
        print("7. Empty Folders")
        print("8. Sort Files")
        print("0. Exit")
        print("=" * 45)

        choice = input("Enter choice: ")

        if choice == "1":

            total_size = sum(file.size for file in files)

            print("\nStorage Summary")
            print("-" * 40)
            print("Total Files:", len(files))
            print("Folders Scanned:", len(empty_folders))
            print("Total Space Used:", total_size, "Bytes")

        elif choice == "2":
            show_list("Large Files", result["large_files"])

        elif choice == "3":
            show_list("Old Files", result["old_files"])

        elif choice == "4":
            show_list("Screenshot Files", result["screenshots"])

        elif choice == "5":
            show_list("ZIP Files", result["zip_files"])

        elif choice == "6":

            print("\nDuplicate Files")

            if not result["duplicates"]:
                print("No duplicate files found.")

            else:
                for group in result["duplicates"]:
                    print("-" * 40)
                    for file in group:
                        print(file.path)

        elif choice == "7":

            print("\nEmpty Folders")

            if not empty_folders:
                print("No empty folders found.")

            else:
                for folder in empty_folders:
                    print(folder)

        elif choice == "8":
            sort_files(files)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main_menu()