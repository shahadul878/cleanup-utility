# Windows Cleanup Utility - Installation Guide

## Overview
The Windows Cleanup Utility is a comprehensive system maintenance tool that helps you free up disk space by cleaning temporary files, browser cache, Windows update leftovers, and more. It features a modern GUI interface with advanced cleaning options and scheduling capabilities.

## Features
- **Basic Cleaning**: Temporary files, Recycle Bin, Windows Update leftovers, Browser cache
- **Advanced Cleaning**: Prefetch data, Log files, Memory dumps
- **Extras**: Disk usage monitoring, Scheduled cleanups, Custom path cleaning

## System Requirements
- Windows 10/11 (64-bit recommended)
- Python 3.7 or higher
- Administrator privileges (recommended for full functionality)
- Minimum 100MB free disk space

## Installation Methods

### Method 1: Quick Installation (Recommended)

#### Step 1: Download and Extract
1. Download the project files to your computer
2. Extract the ZIP file to a folder of your choice (e.g., `C:\WindowsCleanupUtility`)

#### Step 2: Install Python Dependencies
1. Open Command Prompt as Administrator
2. Navigate to the project directory:
   ```cmd
   cd C:\WindowsCleanupUtility
   ```
3. Install required packages:
   ```cmd
   pip install -r requirements.txt
   ```

#### Step 3: Run the Application
```cmd
python cleanup_utility.py
```

### Method 2: Manual Installation

#### Step 1: Install Python
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Verify installation by opening Command Prompt and typing:
   ```cmd
   python --version
   ```

#### Step 2: Install Required Packages
```cmd
pip install psutil==5.9.6
pip install send2trash==1.8.2
pip install schedule==1.2.0
```

#### Step 3: Download Application Files
1. Download `cleanup_utility.py` to your desired location
2. Open Command Prompt in that directory
3. Run the application:
   ```cmd
   python cleanup_utility.py
   ```

### Method 3: Create Executable (Advanced)

#### Step 1: Install PyInstaller
```cmd
pip install pyinstaller
```

#### Step 2: Create Executable
```cmd
pyinstaller --onefile --windowed --name "WindowsCleanupUtility" cleanup_utility.py
```

#### Step 3: Run Executable
The executable will be created in the `dist` folder. You can run it directly without Python installed.

## Troubleshooting

### Common Issues

#### 1. "Python is not recognized"
- **Solution**: Reinstall Python and ensure "Add Python to PATH" is checked
- **Alternative**: Use the full path to Python executable

#### 2. "Permission denied" errors
- **Solution**: Run Command Prompt as Administrator
- **Note**: Some cleaning operations require admin privileges

#### 3. "Module not found" errors
- **Solution**: Ensure all dependencies are installed:
  ```cmd
  pip install -r requirements.txt
  ```

#### 4. GUI not appearing
- **Solution**: Check if tkinter is installed:
  ```cmd
  python -c "import tkinter; tkinter._test()"
  ```

#### 5. Recycle Bin cleaning not working
- **Solution**: Install pywin32 for full recycle bin support:
  ```cmd
  pip install pywin32
  ```

### Performance Issues

#### 1. Slow analysis
- **Cause**: Large directories or slow disk
- **Solution**: Be patient during analysis, especially for large drives

#### 2. High memory usage
- **Cause**: Large file operations
- **Solution**: Close other applications during cleaning

## Security Considerations

### Important Notes
1. **Backup Important Data**: Always backup important files before cleaning
2. **Administrator Rights**: Some operations require admin privileges
3. **System Files**: The utility is designed to avoid critical system files
4. **Custom Paths**: Be careful when adding custom paths for cleaning

### Safe Cleaning Areas
- Temporary files (%TEMP%)
- Browser cache files
- Windows Update leftovers
- Recycle Bin
- User-created temporary files

### Avoid Cleaning
- System directories (C:\Windows\System32)
- Program Files directories
- User documents and personal files
- Active application files

## Usage Guide

### First Run
1. Launch the application
2. Review the disk usage summary
3. Start with "Basic Cleaning" tab
4. Click "Analyze" to see what can be cleaned
5. Click "Clean" to perform the cleaning

### Basic Cleaning
- **Temporary Files**: Cleans system and user temp directories
- **Recycle Bin**: Empties the recycle bin
- **Windows Update**: Removes downloaded update files
- **Browser Cache**: Cleans cache from Edge, Chrome, Firefox

### Advanced Cleaning
- **Prefetch Data**: Removes application prefetch files
- **Log Files**: Cleans old system logs
- **Memory Dumps**: Removes crash dump files

### Extras Features
- **Disk Usage**: Monitor disk space usage
- **Scheduled Cleanups**: Set up automatic cleaning
- **Custom Paths**: Add specific directories for cleaning

## Configuration

### Settings File
The application creates `cleanup_settings.json` to store:
- Custom cleaning paths
- Scheduled cleanup jobs
- User preferences

### Customization
- Add custom directories for cleaning
- Schedule regular cleanups
- Configure cleaning options

## Support

### Getting Help
1. Check the troubleshooting section above
2. Review the application logs for error messages
3. Ensure you have the latest version

### Reporting Issues
When reporting issues, include:
- Windows version
- Python version
- Error messages
- Steps to reproduce the issue

## Updates

### Checking for Updates
- Monitor the project repository for updates
- Download the latest version
- Reinstall dependencies if needed

### Backup Settings
Before updating:
1. Copy `cleanup_settings.json` to a safe location
2. Update the application
3. Restore settings if needed

## License
This utility is provided as-is for educational and personal use. Use at your own risk.

## Disclaimer
The authors are not responsible for any data loss or system issues that may occur from using this utility. Always backup important data before performing system maintenance operations.
