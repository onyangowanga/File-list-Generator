# How to Add a Custom Icon to the App

## Quick Instructions:

1. Create or download an `.ico` file (Windows icon format)
2. Rename it to `app_icon.ico`
3. Place it in the same folder as `file_list_generator.py`
4. Run the app - it will automatically use your custom icon!

## Where to Get Icons:

### Option 1: Convert an Image Online
- Go to https://convertio.co/png-ico/ or https://www.icoconverter.com/
- Upload your image (PNG, JPG, etc.)
- Download the converted `.ico` file
- Rename it to `app_icon.ico`

### Option 2: Download Free Icons
- https://icon-icons.com/
- https://www.flaticon.com/
- https://icons8.com/

### Option 3: Create Your Own
- Use GIMP (free): Export as `.ico`
- Use Paint.NET (free): Use ICO plugin
- Use online icon makers

## Icon Requirements:

- **Format:** `.ico` (Windows Icon format)
- **Name:** Must be named `app_icon.ico`
- **Location:** Same folder as `file_list_generator.py`
- **Recommended size:** 256x256 pixels or smaller (32x32, 64x64, 128x128)

## For Portable .exe Version:

If you create a standalone executable with PyInstaller, add the icon during build:

```powershell
pyinstaller --onefile --windowed --icon=app_icon.ico file_list_generator.py
```

This will embed the icon directly into the .exe file.

---

**Note:** The app will work perfectly fine without a custom icon - it will just use the default Python/tkinter icon.
