# DoomFolder - CLI Storage Analyzer

## Overview
DoomFolder is a Python command-line application that helps users analyze storage by scanning folders and identifying:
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

## Note
During development, I accidentally swapped the contents of `config.py` and `main.py`. After identifying the issue, I corrected both files and updated the repository. The current version contains the correct code in the correct files.