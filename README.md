# File List Generator 📁

A simple, portable GUI application that reads file names from a folder and exports them to Excel or CSV format with file information and clickable preview links.

## Features ✨

- **Easy-to-use GUI** - Simple and intuitive interface
- **Folder Selection** - Browse and select any folder on your computer
- **File Type Filtering** - Filter files by extension or read all files
- **Multiple Export Formats** - Export to CSV or Excel (.xlsx)
- **Clickable Links** - Excel output includes clickable hyperlinks to open files directly
- **Portable** - Single Python script, runs anywhere Python is installed

## Requirements 📋

- Python 3.6 or higher
- For Excel output: `openpyxl` package (optional, CSV works without it)

## Installation 🚀

### Option 1: Quick Start (CSV only)
1. Make sure Python is installed on your system
2. Download `file_list_generator.py`
3. Run the application: `python file_list_generator.py`

### Option 2: Full Installation (with Excel support)
1. Download all files from this repository
2. Open a terminal/command prompt in the folder
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the application:
   ```
   python file_list_generator.py
   ```

## Usage 📖

1. **Launch the Application**
   - Double-click `file_list_generator.py` or run it from the command line

2. **Select a Folder**
   - Click the "Browse" button
   - Navigate to and select the folder containing the files you want to list

3. **Set File Type Filter** (Optional)
   - Enter `*` to include all file types (default)
   - Enter a specific extension like `.pdf`, `.txt`, `.jpg`, etc. to filter
   - Examples:
     - `*` - All files
     - `.pdf` - Only PDF files
     - `.jpg` - Only JPG images
     - `.docx` - Only Word documents

4. **Choose Output Format**
   - Select **CSV** for a simple comma-separated file
   - Select **Excel** for a formatted Excel file with clickable links

5. **Generate the File List**
   - Click the "Generate File List" button
   - The output file will be saved in the selected folder
   - File name format: `file_list_YYYYMMDD_HHMMSS.csv` or `.xlsx`

## Output Information 📊

The generated file contains the following columns:

1. **File Name** - The name of the file including extension
2. **File Type** - The file extension (e.g., .pdf, .txt)
3. **File Path** - The full absolute path to the file
4. **Preview Link/File Link** - 
   - In Excel: Clickable "Open File" link
   - In CSV: File URL (file:///)

## Example Output

| File Name | File Type | File Path | Preview Link |
|-----------|-----------|-----------|--------------|
| document.pdf | .pdf | C:/Users/Documents/document.pdf | Open File |
| image.jpg | .jpg | C:/Users/Pictures/image.jpg | Open File |
| notes.txt | .txt | C:/Users/notes.txt | Open File |

## Tips 💡

- The output file is saved in the same folder you're scanning
- Files are sorted alphabetically by name
- The Excel format provides better formatting and clickable links
- CSV format works on any system without additional packages
- You can run the app multiple times; each output has a unique timestamp

## Troubleshooting 🔧

**Issue: "openpyxl module not found" error**
- Solution: Install openpyxl using: `pip install openpyxl`
- Or: Use CSV format instead of Excel

**Issue: Application doesn't start**
- Make sure Python is installed and added to PATH
- Try running from command line to see error messages

**Issue: No files found**
- Check that the folder contains files matching your filter
- Try using `*` to see all files first

## Building a Portable Executable (Optional) 🎁

To create a standalone .exe file that doesn't require Python:

1. Install PyInstaller:
   ```
   pip install pyinstaller
   ```

2. Create the executable:
   ```
   pyinstaller --onefile --windowed file_list_generator.py
   ```

3. Find your portable app in the `dist` folder

## License 📄

This project is provided as-is for personal and commercial use.

## Support 💬

For issues or questions, please check the troubleshooting section above.

---

**Made with ❤️ for easy file management**
