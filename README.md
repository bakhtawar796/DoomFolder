# DoomFolder - CLI Storage Analyzer

## Overview
DoomFolder is a Python command-line application that helps users analyze storage by scanning folders and identifying. The application provides a simple CLI interface to scan folders, categorize files, detect duplicates, identify empty folders, and display storage statistics.
- Large files
- Old files
- Duplicate files
- Screenshot files
- ZIP files

## Phase 1
This phase includes:
- Project environment setup
- Configuration file with storage threshold constants
- Python environment verification using os and pathlib

### Files
- config.py
- main.py

### Technologies
- Python
- os
- pathlib
 
## Phase 2
This phase includes:

- Created a custom `FileData` class using Object-Oriented Programming (OOP).
- Implemented recursive folder scanning using `pathlib`.
- Accepted a target folder path from the terminal.
- Validated that the folder exists before scanning.
- Collected the following information for each file:
  - File Name
  - File Extension
  - File Size (in bytes)
  - File Path
  - Created Time
  - Modified Time

### Files
- models/file_data.py
- services/scanner.py

### Technologies
- Python
- pathlib
- datetime
- Object-Oriented Programming (OOP)

## Phase 3

This phase includes:

- Implemented file categorization for Large Files, Old Files, Screenshot Files, and ZIP Files.
- Added duplicate file detection using file name and size.
- Implemented empty folder detection.
- Organized the analysis logic in a separate analyzer module.

### Files

- services/analyzer.py

### Technologies

- Python
- pathlib
- datetime
- Object-Oriented Programming (OOP)
  

## Phase 4

This phase includes:

- Built a simple Command-Line Interface (CLI) menu for user navigation.
- Created a Storage Summary Dashboard using mock statistics.
- Added warning messages for empty folders and large storage usage.
- Implemented file sorting options by Name, Size, and Date.
- Connected menu options with mock category views.

### Files

- ui/menu.py

### Technologies

- Python
- Functions
- Lists
- Dictionaries
- CLI (Command-Line Interface)

## Phase 5

This phase includes:

- Integrated the scanner, analyzer, and CLI menu into a single working application.
- Replaced all mock data with real-time scanned folder data.
- Connected the frontend menu with the backend analysis engine.
- Tested the application using different folders and verified all features.
- Improved the project structure and completed the final integration.

### Files

- main.py
- services/scanner.py
- services/analyzer.py
- ui/menu.py

### Technologies

- Python
- pathlib
- datetime
- Object-Oriented Programming (OOP)
- CLI (Command-Line Interface)

## How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Enter the folder path you want to analyze.
6. Use the menu to view the storage analysis results.

## How to Test

- Run the application.
- Enter a valid folder path.
- Verify the Storage Summary.
- Check Large Files, Old Files, Screenshot Files, ZIP Files, Duplicate Files, and Empty Folders.
- Test the Sort Files option using Name, Size, and Date.

## Note
During development, I accidentally swapped the contents of `config.py` and `main.py`. After identifying the issue, I corrected both files and updated the repository. The current version contains the correct code in the correct files.