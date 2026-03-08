"""
File List Generator - A simple GUI app to read file names from a folder
and export them to Excel or CSV with file information and preview links.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import csv
from datetime import datetime


class FileListGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File List Generator")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        # Set custom icon if available
        # Place an 'app_icon.ico' file in the same folder as this script
        try:
            icon_path = Path(__file__).parent / "app_icon.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass  # Use default icon if custom icon not found or error occurs
        
        # Variables
        self.selected_folder = tk.StringVar()
        self.file_type_filter = tk.StringVar(value="*")
        self.output_format = tk.StringVar(value="csv")
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="File List Generator", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Folder selection
        folder_label = ttk.Label(main_frame, text="Select Folder:")
        folder_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        folder_entry = ttk.Entry(main_frame, textvariable=self.selected_folder, 
                                width=50, state="readonly")
        folder_entry.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        browse_btn = ttk.Button(main_frame, text="Browse", command=self.browse_folder)
        browse_btn.grid(row=2, column=2, padx=(5, 0), pady=5)
        
        # File type filter
        filter_label = ttk.Label(main_frame, text="File Type Filter:")
        filter_label.grid(row=3, column=0, sticky=tk.W, pady=(15, 5))
        
        filter_info = ttk.Label(main_frame, text="(e.g., * for all, .pdf, .txt, .jpg)", 
                               font=("Arial", 8), foreground="gray")
        filter_info.grid(row=4, column=0, columnspan=2, sticky=tk.W)
        
        filter_entry = ttk.Entry(main_frame, textvariable=self.file_type_filter, width=20)
        filter_entry.grid(row=3, column=1, sticky=tk.W, pady=(15, 5))
        
        # Output format selection
        format_label = ttk.Label(main_frame, text="Output Format:")
        format_label.grid(row=5, column=0, sticky=tk.W, pady=(15, 5))
        
        csv_radio = ttk.Radiobutton(main_frame, text="CSV", variable=self.output_format, 
                                    value="csv")
        csv_radio.grid(row=5, column=1, sticky=tk.W, pady=(15, 5))
        
        excel_radio = ttk.Radiobutton(main_frame, text="Excel", variable=self.output_format, 
                                      value="excel")
        excel_radio.grid(row=5, column=2, sticky=tk.W, pady=(15, 5))
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="Generate File List", 
                                 command=self.generate_file_list, 
                                 style="Accent.TButton")
        generate_btn.grid(row=6, column=0, columnspan=3, pady=(30, 10))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready", 
                                     font=("Arial", 9), foreground="blue")
        self.status_label.grid(row=7, column=0, columnspan=3, pady=10)
        
        # Info label
        info_text = "This app reads file names from a folder and creates a CSV/Excel file\nwith file names, types, and clickable file links."
        info_label = ttk.Label(main_frame, text=info_text, 
                              font=("Arial", 8), foreground="gray", 
                              justify=tk.CENTER)
        info_label.grid(row=8, column=0, columnspan=3, pady=(20, 0))
        
    def browse_folder(self):
        """Open folder selection dialog."""
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            self.selected_folder.set(folder)
            self.status_label.config(text=f"Selected: {os.path.basename(folder)}", 
                                   foreground="green")
    
    def get_files_from_folder(self, folder_path, file_filter):
        """Get list of files from the selected folder based on filter."""
        files_data = []
        
        try:
            path = Path(folder_path)
            
            # Determine pattern based on filter
            if file_filter == "*" or file_filter.strip() == "":
                pattern = "*.*"
            else:
                # Ensure filter starts with dot
                if not file_filter.startswith("."):
                    file_filter = "." + file_filter
                pattern = f"*{file_filter}"
            
            # Get all matching files
            files = list(path.glob(pattern))
            
            # Also get files without extension if pattern is *.*
            if pattern == "*.*":
                files.extend([f for f in path.glob("*") if f.is_file() and not f.suffix])
            
            # Remove duplicates and sort
            files = sorted(set(files), key=lambda x: x.name.lower())
            
            for file_path in files:
                if file_path.is_file():
                    files_data.append({
                        'File Name': file_path.stem,
                        'File Type': file_path.suffix if file_path.suffix else 'No extension',
                        'File Path': str(file_path.absolute()),
                        'File Link': f'file:///{str(file_path.absolute()).replace(chr(92), "/")}'
                    })
            
            return files_data
        except Exception as e:
            messagebox.showerror("Error", f"Error reading folder: {str(e)}")
            return []
    
    def generate_csv(self, files_data, output_path):
        """Generate CSV file with file information."""
        try:
            with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['File Name', 'File Type', 'File Path', 'File Link']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for file_data in files_data:
                    writer.writerow(file_data)
            
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Error creating CSV: {str(e)}")
            return False
    
    def generate_excel(self, files_data, output_path):
        """Generate Excel file with file information and hyperlinks."""
        try:
            # Try to import openpyxl
            try:
                from openpyxl import Workbook
                from openpyxl.styles import Font, PatternFill
            except ImportError:
                messagebox.showerror("Error", 
                                   "openpyxl module not found. Please install it using:\n"
                                   "pip install openpyxl\n\n"
                                   "Or use CSV format instead.")
                return False
            
            wb = Workbook()
            ws = wb.active
            ws.title = "File List"
            
            # Headers
            headers = ['File Name', 'File Type', 'File Path', 'Preview Link']
            ws.append(headers)
            
            # Style headers
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF")
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
            
            # Add data with hyperlinks
            for file_data in files_data:
                row = [
                    file_data['File Name'],
                    file_data['File Type'],
                    file_data['File Path'],
                    file_data['File Link']
                ]
                ws.append(row)
                
                # Make the link clickable in the last cell
                last_row = ws.max_row
                link_cell = ws.cell(row=last_row, column=4)
                link_cell.hyperlink = file_data['File Link']
                link_cell.value = "Open File"
                link_cell.font = Font(color="0000FF", underline="single")
            
            # Adjust column widths
            ws.column_dimensions['A'].width = 40
            ws.column_dimensions['B'].width = 15
            ws.column_dimensions['C'].width = 60
            ws.column_dimensions['D'].width = 15
            
            wb.save(output_path)
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Error creating Excel file: {str(e)}")
            return False
    
    def generate_file_list(self):
        """Main function to generate the file list."""
        # Validate folder selection
        if not self.selected_folder.get():
            messagebox.showwarning("Warning", "Please select a folder first.")
            return
        
        folder_path = self.selected_folder.get()
        if not os.path.exists(folder_path):
            messagebox.showerror("Error", "Selected folder does not exist.")
            return
        
        # Update status
        self.status_label.config(text="Processing files...", foreground="orange")
        self.root.update()
        
        # Get files
        file_filter = self.file_type_filter.get().strip()
        files_data = self.get_files_from_folder(folder_path, file_filter)
        
        if not files_data:
            messagebox.showinfo("Info", "No files found matching the criteria.")
            self.status_label.config(text="No files found", foreground="red")
            return
        
        # Generate output file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_format = self.output_format.get()
        
        if output_format == "csv":
            output_filename = f"file_list_{timestamp}.csv"
            output_path = os.path.join(folder_path, output_filename)
            success = self.generate_csv(files_data, output_path)
        else:
            output_filename = f"file_list_{timestamp}.xlsx"
            output_path = os.path.join(folder_path, output_filename)
            success = self.generate_excel(files_data, output_path)
        
        if success:
            message = f"Successfully generated file list!\n\n"
            message += f"Files processed: {len(files_data)}\n"
            message += f"Output file: {output_filename}\n"
            message += f"Location: {folder_path}"
            
            messagebox.showinfo("Success", message)
            self.status_label.config(text=f"Generated: {output_filename}", 
                                   foreground="green")
            
            # Ask if user wants to open the file
            if messagebox.askyesno("Open File", "Do you want to open the generated file?"):
                os.startfile(output_path)
        else:
            self.status_label.config(text="Generation failed", foreground="red")


def main():
    root = tk.Tk()
    app = FileListGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
