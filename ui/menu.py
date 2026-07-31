def show_dashboard():
    print("\n" + "=" * 40)
    print("      STORAGE SUMMARY")
    print("=" * 40)
    print("Total Files      : 25")
    print("Folders Scanned  : 8")
    print("Total Space Used : 154320 Bytes")
    print("=" * 40)


def show_warning():
    print("\n" + "=" * 40)
    print("WARNING!")
    print("=" * 40)
    print("Empty folders detected!")
    print("Large files may be using too much storage.")
    print("=" * 40)


def sort_menu():
    files = [
        {"name": "Report.pdf", "size": 500, "date": "2026-07-20"},
        {"name": "Photo.jpg", "size": 1200, "date": "2026-07-18"},
        {"name": "Notes.txt", "size": 200, "date": "2026-07-25"},
    ]

    print("\nSort Files By:")
    print("1. Name")
    print("2. Size")
    print("3. Date")

    choice = input("Enter your choice: ")

    if choice == "1":
        files.sort(key=lambda x: x["name"])
    elif choice == "2":
        files.sort(key=lambda x: x["size"])
    elif choice == "3":
        files.sort(key=lambda x: x["date"])
    else:
        print("Invalid Choice!")
        return

    print("\nSorted Files:\n")

    for file in files:
        print(file)


def main_menu():
    while True:
        print("\n" + "=" * 40)
        print("        DOOM FOLDER MENU")
        print("=" * 40)
        print("1. Storage Summary")
        print("2. Large Files")
        print("3. Old Files")
        print("4. Screenshot Files")
        print("5. ZIP Files")
        print("6. Duplicate Files")
        print("7. Empty Folders")
        print("8. Sort Files")
        print("0. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ")

        if choice == "1":
            show_dashboard()

        elif choice == "2":
            print("\nLarge Files feature (Mock Data)")
            print("- Video.mp4")
            print("- Backup.zip")

        elif choice == "3":
            print("\nOld Files feature (Mock Data)")
            print("- Notes.txt")

        elif choice == "4":
            print("\nScreenshot Files (Mock Data)")
            print("- Screenshot_01.png")

        elif choice == "5":
            print("\nZIP Files (Mock Data)")
            print("- Archive.zip")

        elif choice == "6":
            print("\nDuplicate Files (Mock Data)")
            print("- Report.pdf (2 copies)")

        elif choice == "7":
            show_warning()

        elif choice == "8":
            sort_menu()

        elif choice == "0":
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main_menu()