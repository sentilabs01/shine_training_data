# Dermatologist Re-labeling Tool

Simple utility for dermatologists to re-categorize images and automatically update metadata.

## 🎯 Problem Solved

- **Manual Process**: No need to manually move files and edit JSON metadata
- **Automatic Updates**: Metadata is automatically updated when images are moved
- **Batch Operations**: Can move multiple images at once
- **Error Prevention**: Validates paths and categories before moving

## 🚀 Quick Start

### Option 1: Double-click to run
```
relabel_images.bat          # Windows batch file
relabel_images.ps1          # PowerShell script (recommended)
```

### Option 2: Command line
```bash
python dermatologist_relabel_tool.py
```

## 📋 How to Use

### 1. **List All Images**
- See all images in the dataset with their current categories
- Helps identify which images need re-categorization

### 2. **Move Single Image**
- Enter the path to an image file
- Select new condition (acne, aging, healthy, etc.)
- Select new severity level
- Tool automatically moves both image and metadata files

### 3. **Batch Move Images**
- Select a directory containing multiple images
- Choose new condition and severity for all images
- Tool processes all PNG files in the directory

## 📁 Supported Categories

### **Skin Conditions**
- `acne` (mild, moderate, severe)
- `fine_lines_wrinkles` (mild, moderate, severe)
- `aging` (early_signs, moderate, advanced)
- `hyperpigmentation` (mild, moderate, severe)
- `textured_skin` (slight, moderate, severe)
- `redness` (mild, moderate, severe)
- `pore_size` (mild, moderate, severe)
- `healthy` (clear_skin, minimal_concerns, well_maintained)

## 🔄 What Happens When You Move an Image

1. **File Movement**: Both `.png` and `.json` files are moved to new location
2. **Metadata Update**: JSON file is automatically updated with:
   - New condition and severity
   - Updated classification targets
   - Updated severity targets
   - Relabeling timestamp
   - Original condition tracking
3. **New Filenames**: Files get new names with timestamp for uniqueness

## 📝 Example Workflow

```
1. Run: python dermatologist_relabel_tool.py
2. Select: "2. Move/relabel an image"
3. Enter path: output_images/acne/mild/acne_mild_20250910_163628_0001.png
4. Select condition: 1 (acne)
5. Select severity: 2 (severe)
6. Result: Image moved to acne/severe/ with updated metadata
```

## ⚠️ Important Notes

- **Backup First**: Always backup your data before bulk operations
- **File Paths**: Use full paths or relative paths from the tool directory
- **Metadata Integrity**: The tool preserves all original metadata while updating categories
- **No Data Loss**: Original files are copied, not moved (unless you choose to delete originals)

## 🛠️ Troubleshooting

### "Source file not found"
- Check the file path is correct
- Make sure the file exists
- Use forward slashes or double backslashes in paths

### "Metadata file not found"
- Ensure there's a corresponding `.json` file
- The JSON file should have the same name as the PNG file

### "Invalid condition selection"
- Use the numbers provided in the menu
- Make sure you're selecting a valid option

## 📞 Support

For issues or questions about the relabeling tool, please check the main project documentation or contact the development team.
