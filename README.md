# Shadows of Harmony - Lorebook Generator

This project contains tools to generate a lorebook JSON file from markdown files for use with AI chat applications.

## Prerequisites

### Python Installation

This project requires Python 3.6 or higher. If you don't have Python installed:

1. **Windows:**

   - Download Python from [python.org](https://www.python.org/downloads/)
   - During installation, make sure to check "Add Python to PATH"
   - Verify installation by opening Command Prompt and running: `python --version`
2. **macOS:**

   - Python is usually pre-installed
   - If not, install via Homebrew: `brew install python3`
   - Or download from [python.org](https://www.python.org/downloads/)
3. **Linux:**

   - Most distributions come with Python pre-installed
   - If not, install via package manager:
     - Ubuntu/Debian: `sudo apt install python3`
     - Fedora: `sudo dnf install python3`
     - Arch: `sudo pacman -S python`

### Verify Python Installation

Open a terminal/command prompt and run:

```bash
python --version
# or
python3 --version
```

You should see output like `Python 3.x.x`

## Project Setup

1. **Clone or download this repository**
2. **Navigate to the project directory:**
   ```bash
   cd ShadowsOfHarmony
   ```

## Dependencies

This project uses only standard Python libraries (`os`, `re`, `json`) and has no external dependencies. No additional installation is required beyond Python itself.

## Usage

### Generating the Lorebook

The main script `make_lorebook.py` processes markdown files in the `lore/` directory and generates a JSON lorebook file.

1. **Run the lorebook generator:**

   ```bash
   python make_lorebook.py
   ```
2. **The script will:**

   - Parse all `.md` files in the `lore/` directory
   - Extract characters, locations, organizations, events, and other lore entries
   - Generate keywords for each entry
   - Create a structured JSON file: `shadows_of_harmony_lorebook.json`
3. **Output:**

   - The script will display how many entries were parsed from each file
   - The final JSON file will be created in the project root directory

### Counting Tokens

To estimate the token count of the generated lorebook:

```bash
python count_lorebook_tokens.py
```

This will read the generated JSON file and provide an approximate token count for all entries.

## File Structure

```
ShadowsOfHarmony/
├── lore/                    # Source markdown files
│   ├── characters.md       # Character descriptions
│   ├── locations.md        # Location information
│   ├── events.md          # Historical events
│   ├── megacorps.md       # Megacorporation details
│   ├── criminal_orgs.md   # Criminal organizations
│   ├── creatures.md       # Creature descriptions
│   ├── races.md           # Race information
│   └── security.md        # Security details
├── make_lorebook.py       # Main generation script
├── count_lorebook_tokens.py # Token counting utility
├── shadows_of_harmony_lorebook.json # Generated output
└── README.md             # This file
```

## How the Script Works

The `make_lorebook.py` script:

1. **Reads markdown files** from the `lore/` directory
2. **Parses different content types:**
   - **Characters:** Extracts character names, archetypes, and descriptions
   - **Locations:** Processes location tables and prose descriptions
   - **Organizations:** Parses megacorporation and criminal organization details
   - **Events:** Extracts historical events and their descriptions
   - **Other:** Handles creatures, races, and security information
3. **Generates keywords** for each entry based on names, roles, and categories
4. **Creates structured JSON** with proper formatting for AI chat applications
5. **Merges duplicate entries** and sorts alphabetically

## Customization

To add new lore entries:

1. **Edit existing markdown files** in the `lore/` directory
2. **Add new markdown files** to the `lore/` directory
3. **Run the script** to regenerate the JSON file

The script automatically detects and processes new files with `.md` extensions.

## Troubleshooting

### Common Issues

1. **"python not found" error:**

   - Make sure Python is installed and added to PATH
   - Try using `python3` instead of `python`
2. **Encoding errors:**

   - Ensure markdown files are saved in UTF-8 encoding
   - The script handles Unicode characters automatically
3. **File not found errors:**

   - Make sure you're running the script from the project root directory
   - Verify that the `lore/` directory exists and contains `.md` files
