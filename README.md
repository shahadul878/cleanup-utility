# Windows Cleanup Utility

A comprehensive Windows system maintenance tool with a modern GUI interface for cleaning temporary files, browser cache, Windows update leftovers, and more.

## 🚀 Quick Start

### Prerequisites
- Windows 10/11
- Python 3.7+
- Administrator privileges (recommended)

### Installation
1. **Quick Install**: Double-click `install.bat`
2. **Manual Install**: 
   ```cmd
   pip install -r requirements.txt
   ```
3. **Run**: 
   ```cmd
   python cleanup_utility.py
   ```

## ✨ Features

### Basic Cleaning
- 🗂️ Temporary files (%TEMP%)
- 🗑️ Recycle Bin cleanup
- 🔄 Windows Update leftovers
- 🌐 Browser cache (Edge, Chrome, Firefox)

### Advanced Cleaning
- 📁 Prefetch data
- 📋 Old log files
- 💾 Memory dumps

### Extras
- 💿 Disk usage summary
- ⏰ Scheduled cleanups
- 📂 Custom paths cleanup

## 📋 System Requirements

- **OS**: Windows 10/11 (64-bit recommended)
- **Python**: 3.7 or higher
- **RAM**: 2GB minimum
- **Storage**: 100MB free space
- **Permissions**: Administrator (recommended)

## 🔧 Installation Methods

### Method 1: Automated (Recommended)
```cmd
# Run the installer
install.bat
```

### Method 2: Manual
```cmd
# Install dependencies
pip install -r requirements.txt

# Run application
python cleanup_utility.py
```

### Method 3: Executable
```cmd
# Quick build
build_exe.bat

# Manual build
pip install pyinstaller
pyinstaller --onefile --windowed cleanup_utility.py

# Advanced build with spec file
pyinstaller WindowsCleanupUtility.spec
```

## 🛡️ Safety Features

- ✅ Safe cleaning areas only
- ✅ Progress monitoring
- ✅ Detailed logging
- ✅ Confirmation dialogs
- ✅ Settings persistence

## 📖 Usage

1. **Launch** the application
2. **Select** cleaning options
3. **Analyze** to see what can be cleaned
4. **Clean** to free up space
5. **Monitor** disk usage improvements

## 🔍 Troubleshooting

### Common Issues
- **Python not found**: Install Python and add to PATH
- **Permission errors**: Run as Administrator
- **Module errors**: Run `pip install -r requirements.txt`

### Performance Tips
- Close other applications during cleaning
- Be patient with large directories
- Use scheduled cleanups for maintenance

## 📁 File Structure

```
WindowsCleanupUtility/
├── cleanup_utility.py           # Main application
├── requirements.txt             # Python dependencies
├── install.bat                 # Automated installer
├── build_exe.bat               # EXE builder script
├── WindowsCleanupUtility.spec  # PyInstaller spec file
├── file_version_info.txt       # Version metadata
├── BUILD_EXE.md               # EXE building guide
├── INSTALL.md                 # Detailed installation guide
└── README.md                  # This file
```

## ⚠️ Important Notes

- **Backup** important data before cleaning
- **Administrator** privileges recommended
- **System files** are protected
- **Custom paths** should be used carefully

## 🤝 Support

- Check `INSTALL.md` for detailed instructions
- Review application logs for errors
- Ensure latest version is installed

## 📄 License

This utility is provided as-is for educational and personal use.

---

**Author**: H M Shahadul Islam  
**GitHub**: https://github.com/shahadul878

*Use at your own risk. Always backup important data before system maintenance.*
