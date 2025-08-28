import os
import shutil
import tempfile
import winreg
import psutil
import threading
import time
import json
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import send2trash
import schedule

class WindowsCleanupUtility:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Windows Cleanup Utility")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Set theme colors
        self.bg_color = "#f0f0f0"
        self.accent_color = "#0078d4"
        self.text_color = "#323130"
        
        self.root.configure(bg=self.bg_color)
        
        # Initialize variables
        self.cleaning_in_progress = False
        self.scheduled_jobs = {}
        self.custom_paths = []
        self.load_settings()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(main_frame, text="Windows Cleanup Utility", 
                              font=("Segoe UI", 20, "bold"), 
                              fg=self.accent_color, bg=self.bg_color)
        title_label.pack(pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Basic Cleaning Tab
        self.setup_basic_cleaning_tab(notebook)
        
        # Advanced Cleaning Tab
        self.setup_advanced_cleaning_tab(notebook)
        
        # Extras Tab
        self.setup_extras_tab(notebook)
        
        # About Me Tab
        self.setup_about_tab(notebook)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = tk.Label(main_frame, textvariable=self.status_var, 
                             relief=tk.SUNKEN, anchor=tk.W, bg="#e0e0e0")
        status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
        
    def setup_basic_cleaning_tab(self, notebook):
        basic_frame = ttk.Frame(notebook)
        notebook.add(basic_frame, text="Basic Cleaning")
        
        # Options frame
        options_frame = ttk.LabelFrame(basic_frame, text="Cleaning Options", padding=10)
        options_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Checkboxes for basic cleaning options
        self.temp_files_var = tk.BooleanVar(value=True)
        self.recycle_bin_var = tk.BooleanVar(value=True)
        self.windows_update_var = tk.BooleanVar(value=True)
        self.browser_cache_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Temporary Files (%TEMP%)", 
                       variable=self.temp_files_var).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Recycle Bin", 
                       variable=self.recycle_bin_var).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Windows Update Leftovers", 
                       variable=self.windows_update_var).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Browser Cache (Edge, Chrome, Firefox)", 
                       variable=self.browser_cache_var).pack(anchor=tk.W, pady=2)
        
        # Progress frame
        progress_frame = ttk.LabelFrame(basic_frame, text="Progress", padding=10)
        progress_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.basic_progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.basic_progress.pack(fill=tk.X, pady=5)
        
        self.basic_log = scrolledtext.ScrolledText(progress_frame, height=10, 
                                                  font=("Consolas", 9))
        self.basic_log.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(basic_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(button_frame, text="Analyze", 
                  command=self.analyze_basic_cleaning).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clean", 
                  command=self.clean_basic).pack(side=tk.LEFT, padx=5)
        
    def setup_advanced_cleaning_tab(self, notebook):
        advanced_frame = ttk.Frame(notebook)
        notebook.add(advanced_frame, text="Advanced Cleaning")
        
        # Options frame
        options_frame = ttk.LabelFrame(advanced_frame, text="Advanced Options", padding=10)
        options_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Checkboxes for advanced cleaning options
        self.prefetch_var = tk.BooleanVar()
        self.log_files_var = tk.BooleanVar()
        self.memory_dumps_var = tk.BooleanVar()
        
        ttk.Checkbutton(options_frame, text="Prefetch Data", 
                       variable=self.prefetch_var).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Old Log Files", 
                       variable=self.log_files_var).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Memory Dumps", 
                       variable=self.memory_dumps_var).pack(anchor=tk.W, pady=2)
        
        # Progress frame
        progress_frame = ttk.LabelFrame(advanced_frame, text="Progress", padding=10)
        progress_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.advanced_progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.advanced_progress.pack(fill=tk.X, pady=5)
        
        self.advanced_log = scrolledtext.ScrolledText(progress_frame, height=10, 
                                                     font=("Consolas", 9))
        self.advanced_log.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(advanced_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(button_frame, text="Analyze", 
                  command=self.analyze_advanced_cleaning).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clean", 
                  command=self.clean_advanced).pack(side=tk.LEFT, padx=5)
        
    def setup_extras_tab(self, notebook):
        extras_frame = ttk.Frame(notebook)
        notebook.add(extras_frame, text="Extras")
        
        # Disk usage frame
        disk_frame = ttk.LabelFrame(extras_frame, text="Disk Usage Summary", padding=10)
        disk_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.disk_usage_text = scrolledtext.ScrolledText(disk_frame, height=8, 
                                                        font=("Consolas", 9))
        self.disk_usage_text.pack(fill=tk.X, pady=5)
        
        ttk.Button(disk_frame, text="Refresh Disk Usage", 
                  command=self.refresh_disk_usage).pack(pady=5)
        
        # Scheduled cleanups frame
        schedule_frame = ttk.LabelFrame(extras_frame, text="Scheduled Cleanups", padding=10)
        schedule_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Schedule options
        schedule_options_frame = ttk.Frame(schedule_frame)
        schedule_options_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(schedule_options_frame, text="Frequency:").pack(side=tk.LEFT)
        self.schedule_freq = ttk.Combobox(schedule_options_frame, 
                                         values=["Daily", "Weekly", "Monthly"], 
                                         state="readonly", width=10)
        self.schedule_freq.set("Weekly")
        self.schedule_freq.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(schedule_options_frame, text="Time:").pack(side=tk.LEFT, padx=(10, 0))
        self.schedule_time = ttk.Entry(schedule_options_frame, width=10)
        self.schedule_time.insert(0, "02:00")
        self.schedule_time.pack(side=tk.LEFT, padx=5)
        
        schedule_button_frame = ttk.Frame(schedule_frame)
        schedule_button_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(schedule_button_frame, text="Add Schedule", 
                  command=self.add_scheduled_cleanup).pack(side=tk.LEFT, padx=5)
        ttk.Button(schedule_button_frame, text="Remove Schedule", 
                  command=self.remove_scheduled_cleanup).pack(side=tk.LEFT, padx=5)
        
        # Custom paths frame
        custom_frame = ttk.LabelFrame(extras_frame, text="Custom Paths Cleanup", padding=10)
        custom_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Custom paths list
        self.custom_paths_listbox = tk.Listbox(custom_frame, height=6)
        self.custom_paths_listbox.pack(fill=tk.X, pady=5)
        
        # Refresh custom paths list
        self.refresh_custom_paths_list()
        
        custom_button_frame = ttk.Frame(custom_frame)
        custom_button_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(custom_button_frame, text="Add Path", 
                  command=self.add_custom_path).pack(side=tk.LEFT, padx=5)
        ttk.Button(custom_button_frame, text="Remove Path", 
                  command=self.remove_custom_path).pack(side=tk.LEFT, padx=5)
        ttk.Button(custom_button_frame, text="Clean Custom Paths", 
                  command=self.clean_custom_paths).pack(side=tk.LEFT, padx=5)
        
    def setup_about_tab(self, notebook):
        """Setup the About Me tab"""
        about_frame = ttk.Frame(notebook)
        notebook.add(about_frame, text="About Me")
        
        # Main content frame
        content_frame = ttk.Frame(about_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(content_frame, text="Windows Cleanup Utility", 
                              font=("Segoe UI", 24, "bold"), 
                              fg=self.accent_color, bg=self.bg_color)
        title_label.pack(pady=(0, 10))
        
        # Version
        version_label = tk.Label(content_frame, text="Version 1.0.0", 
                                font=("Segoe UI", 12), 
                                fg=self.text_color, bg=self.bg_color)
        version_label.pack(pady=(0, 20))
        
        # Description
        desc_text = """A comprehensive Windows system maintenance tool designed to help users 
keep their systems clean and optimized. This utility provides both basic and advanced 
cleaning options with a user-friendly interface."""
        
        desc_label = tk.Label(content_frame, text=desc_text, 
                             font=("Segoe UI", 10), 
                             fg=self.text_color, bg=self.bg_color,
                             wraplength=500, justify=tk.CENTER)
        desc_label.pack(pady=(0, 30))
        
        # Developer Info Frame
        dev_frame = ttk.LabelFrame(content_frame, text="Developer Information", padding=15)
        dev_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Developer details
        dev_info = [
            ("👨‍💻 Developer:", "H M Shahadul Islam"),
            ("🌐 GitHub:", "https://github.com/shahadul878"),
            ("📧 Contact:", "shahadul.islam1@gmail.com"),
            ("🏢 Company:", "Codereyes"),
            ("🌍 Location:", "Bangladesh")
        ]
        
        for label, value in dev_info:
            info_frame = ttk.Frame(dev_frame)
            info_frame.pack(fill=tk.X, pady=2)
            
            label_widget = tk.Label(info_frame, text=label, 
                                   font=("Segoe UI", 10, "bold"), 
                                   fg=self.accent_color, bg=self.bg_color,
                                   width=15, anchor=tk.W)
            label_widget.pack(side=tk.LEFT)
            
            value_widget = tk.Label(info_frame, text=value, 
                                   font=("Segoe UI", 10), 
                                   fg=self.text_color, bg=self.bg_color,
                                   anchor=tk.W)
            value_widget.pack(side=tk.LEFT, padx=(10, 0))
        
        # Features Frame
        features_frame = ttk.LabelFrame(content_frame, text="Key Features", padding=15)
        features_frame.pack(fill=tk.X, pady=(0, 20))
        
        features_list = [
            "🗂️ Temporary files cleanup",
            "🗑️ Recycle Bin management", 
            "🔄 Windows Update leftovers removal",
            "🌐 Browser cache cleaning",
            "📁 Prefetch data optimization",
            "📋 Log files maintenance",
            "💾 Memory dump cleanup",
            "💿 Disk usage monitoring",
            "⏰ Scheduled cleanups",
            "📂 Custom paths support"
        ]
        
        for feature in features_list:
            feature_label = tk.Label(features_frame, text=feature, 
                                    font=("Segoe UI", 9), 
                                    fg=self.text_color, bg=self.bg_color,
                                    anchor=tk.W)
            feature_label.pack(anchor=tk.W, pady=1)
        
        # Technical Info Frame
        tech_frame = ttk.LabelFrame(content_frame, text="Technical Information", padding=15)
        tech_frame.pack(fill=tk.X, pady=(0, 20))
        
        tech_info = [
            ("🔧 Language:", "Python 3.7+"),
            ("🖥️ GUI Framework:", "Tkinter"),
            ("📦 Dependencies:", "psutil, send2trash, schedule"),
            ("💻 Platform:", "Windows 10/11"),
            ("📄 License:", "Educational/Personal Use"),
            ("🔄 Last Updated:", "December 2024")
        ]
        
        for label, value in tech_info:
            info_frame = ttk.Frame(tech_frame)
            info_frame.pack(fill=tk.X, pady=2)
            
            label_widget = tk.Label(info_frame, text=label, 
                                   font=("Segoe UI", 9, "bold"), 
                                   fg=self.accent_color, bg=self.bg_color,
                                   width=15, anchor=tk.W)
            label_widget.pack(side=tk.LEFT)
            
            value_widget = tk.Label(info_frame, text=value, 
                                   font=("Segoe UI", 9), 
                                   fg=self.text_color, bg=self.bg_color,
                                   anchor=tk.W)
            value_widget.pack(side=tk.LEFT, padx=(10, 0))
        
        # Buttons Frame
        buttons_frame = ttk.Frame(content_frame)
        buttons_frame.pack(pady=20)
        
        # GitHub button
        github_button = ttk.Button(buttons_frame, text="🌐 Visit GitHub", 
                                  command=self.open_github)
        github_button.pack(side=tk.LEFT, padx=5)
        
        # Email button
        email_button = ttk.Button(buttons_frame, text="📧 Contact Me", 
                                 command=self.open_email)
        email_button.pack(side=tk.LEFT, padx=5)
        
        # Check for updates button
        update_button = ttk.Button(buttons_frame, text="🔄 Check for Updates", 
                                  command=self.check_for_updates)
        update_button.pack(side=tk.LEFT, padx=5)
        
        # Copyright notice
        copyright_label = tk.Label(content_frame, 
                                  text="© 2024 H M Shahadul Islam. All rights reserved.\nUse at your own risk. Always backup important data.",
                                  font=("Segoe UI", 8), 
                                  fg="#666666", bg=self.bg_color,
                                  wraplength=500, justify=tk.CENTER)
        copyright_label.pack(pady=(20, 0))
        
    def open_github(self):
        """Open GitHub profile in default browser"""
        import webbrowser
        try:
            webbrowser.open("https://github.com/shahadul878")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open GitHub: {str(e)}")
            
    def open_email(self):
        """Open email client with contact information"""
        import webbrowser
        try:
            webbrowser.open("mailto:shahadul.islam1@gmail.com?subject=Windows%20Cleanup%20Utility%20Feedback")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open email client: {str(e)}")
            
    def check_for_updates(self):
        """Check for application updates"""
        # This is a placeholder for update checking functionality
        # In a real application, you would implement actual update checking
        messagebox.showinfo("Check for Updates", 
                           "Update checking functionality will be implemented in future versions.\n\n"
                           "For now, please visit the GitHub repository for the latest version.")
        
    def log_message(self, text_widget, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        text_widget.insert(tk.END, f"[{timestamp}] {message}\n")
        text_widget.see(tk.END)
        self.root.update_idletasks()
        
    def get_temp_directories(self):
        """Get all temporary directories"""
        temp_dirs = []
        
        # System temp directory
        temp_dirs.append(tempfile.gettempdir())
        
        # User temp directory
        user_temp = os.path.expanduser("~\\AppData\\Local\\Temp")
        if os.path.exists(user_temp):
            temp_dirs.append(user_temp)
            
        # Windows temp directory
        windows_temp = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Temp')
        if os.path.exists(windows_temp):
            temp_dirs.append(windows_temp)
            
        return temp_dirs
        
    def get_browser_cache_directories(self):
        """Get browser cache directories"""
        cache_dirs = []
        user_profile = os.path.expanduser("~")
        
        # Chrome cache
        chrome_cache = os.path.join(user_profile, "AppData\\Local\\Google\\Chrome\\User Data\\Default\\Cache")
        if os.path.exists(chrome_cache):
            cache_dirs.append(chrome_cache)
            
        # Edge cache
        edge_cache = os.path.join(user_profile, "AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\Cache")
        if os.path.exists(edge_cache):
            cache_dirs.append(edge_cache)
            
        # Firefox cache
        firefox_cache = os.path.join(user_profile, "AppData\\Local\\Mozilla\\Firefox\\Profiles")
        if os.path.exists(firefox_cache):
            for profile in os.listdir(firefox_cache):
                cache_path = os.path.join(firefox_cache, profile, "cache2")
                if os.path.exists(cache_path):
                    cache_dirs.append(cache_path)
                    
        return cache_dirs
        
    def calculate_directory_size(self, path):
        """Calculate directory size in bytes"""
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        continue
        except (OSError, FileNotFoundError):
            pass
        return total_size
        
    def format_size(self, size_bytes):
        """Format size in human readable format"""
        if size_bytes == 0:
            return "0 B"
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1
        return f"{size_bytes:.2f} {size_names[i]}"
        
    def analyze_basic_cleaning(self):
        """Analyze basic cleaning options"""
        if self.cleaning_in_progress:
            return
            
        self.cleaning_in_progress = True
        self.basic_log.delete(1.0, tk.END)
        self.basic_progress['value'] = 0
        
        def analyze():
            total_size = 0
            items = []
            
            try:
                # Analyze temp files
                if self.temp_files_var.get():
                    self.log_message(self.basic_log, "Analyzing temporary files...")
                    temp_dirs = self.get_temp_directories()
                    for temp_dir in temp_dirs:
                        size = self.calculate_directory_size(temp_dir)
                        total_size += size
                        items.append(("Temp Files", temp_dir, size))
                        self.log_message(self.basic_log, f"Found {self.format_size(size)} in {temp_dir}")
                
                # Analyze recycle bin
                if self.recycle_bin_var.get():
                    self.log_message(self.basic_log, "Analyzing recycle bin...")
                    try:
                        import win32com.client
                        shell = win32com.client.Dispatch("Shell.Application")
                        recycle_bin = shell.NameSpace(10)
                        recycle_size = 0
                        for item in recycle_bin.Items():
                            try:
                                recycle_size += item.Size
                            except:
                                continue
                        total_size += recycle_size
                        items.append(("Recycle Bin", "Recycle Bin", recycle_size))
                        self.log_message(self.basic_log, f"Found {self.format_size(recycle_size)} in recycle bin")
                    except ImportError:
                        self.log_message(self.basic_log, "pywin32 not available, skipping recycle bin analysis")
                
                # Analyze Windows Update leftovers
                if self.windows_update_var.get():
                    self.log_message(self.basic_log, "Analyzing Windows Update leftovers...")
                    software_dist = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 
                                               'SoftwareDistribution\\Download')
                    if os.path.exists(software_dist):
                        size = self.calculate_directory_size(software_dist)
                        total_size += size
                        items.append(("Windows Update", software_dist, size))
                        self.log_message(self.basic_log, f"Found {self.format_size(size)} in Windows Update folder")
                
                # Analyze browser cache
                if self.browser_cache_var.get():
                    self.log_message(self.basic_log, "Analyzing browser cache...")
                    cache_dirs = self.get_browser_cache_directories()
                    for cache_dir in cache_dirs:
                        size = self.calculate_directory_size(cache_dir)
                        total_size += size
                        items.append(("Browser Cache", cache_dir, size))
                        self.log_message(self.basic_log, f"Found {self.format_size(size)} in {cache_dir}")
                
                self.log_message(self.basic_log, f"\nTotal space that can be freed: {self.format_size(total_size)}")
                self.basic_progress['value'] = 100
                
            except Exception as e:
                self.log_message(self.basic_log, f"Error during analysis: {str(e)}")
            finally:
                self.cleaning_in_progress = False
                
        threading.Thread(target=analyze, daemon=True).start()
        
    def clean_basic(self):
        """Perform basic cleaning"""
        if self.cleaning_in_progress:
            return
            
        if not messagebox.askyesno("Confirm", "Are you sure you want to proceed with basic cleaning?"):
            return
            
        self.cleaning_in_progress = True
        self.basic_log.delete(1.0, tk.END)
        self.basic_progress['value'] = 0
        
        def clean():
            try:
                cleaned_size = 0
                
                # Clean temp files
                if self.temp_files_var.get():
                    self.log_message(self.basic_log, "Cleaning temporary files...")
                    temp_dirs = self.get_temp_directories()
                    for temp_dir in temp_dirs:
                        size_before = self.calculate_directory_size(temp_dir)
                        self.clean_directory(temp_dir)
                        size_after = self.calculate_directory_size(temp_dir)
                        cleaned_size += (size_before - size_after)
                        self.log_message(self.basic_log, f"Cleaned {self.format_size(size_before - size_after)} from {temp_dir}")
                
                # Clean recycle bin
                if self.recycle_bin_var.get():
                    self.log_message(self.basic_log, "Cleaning recycle bin...")
                    try:
                        import win32com.client
                        shell = win32com.client.Dispatch("Shell.Application")
                        recycle_bin = shell.NameSpace(10)
                        recycle_bin.InvokeVerb("Empty")
                        self.log_message(self.basic_log, "Recycle bin emptied")
                    except ImportError:
                        self.log_message(self.basic_log, "pywin32 not available, skipping recycle bin")
                
                # Clean Windows Update leftovers
                if self.windows_update_var.get():
                    self.log_message(self.basic_log, "Cleaning Windows Update leftovers...")
                    software_dist = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 
                                               'SoftwareDistribution\\Download')
                    if os.path.exists(software_dist):
                        size_before = self.calculate_directory_size(software_dist)
                        self.clean_directory(software_dist)
                        size_after = self.calculate_directory_size(software_dist)
                        cleaned_size += (size_before - size_after)
                        self.log_message(self.basic_log, f"Cleaned {self.format_size(size_before - size_after)} from Windows Update folder")
                
                # Clean browser cache
                if self.browser_cache_var.get():
                    self.log_message(self.basic_log, "Cleaning browser cache...")
                    cache_dirs = self.get_browser_cache_directories()
                    for cache_dir in cache_dirs:
                        size_before = self.calculate_directory_size(cache_dir)
                        self.clean_directory(cache_dir)
                        size_after = self.calculate_directory_size(cache_dir)
                        cleaned_size += (size_before - size_after)
                        self.log_message(self.basic_log, f"Cleaned {self.format_size(size_before - size_after)} from {cache_dir}")
                
                self.log_message(self.basic_log, f"\nTotal space freed: {self.format_size(cleaned_size)}")
                self.basic_progress['value'] = 100
                messagebox.showinfo("Success", f"Basic cleaning completed!\nFreed: {self.format_size(cleaned_size)}")
                
            except Exception as e:
                self.log_message(self.basic_log, f"Error during cleaning: {str(e)}")
                messagebox.showerror("Error", f"An error occurred during cleaning: {str(e)}")
            finally:
                self.cleaning_in_progress = False
                
        threading.Thread(target=clean, daemon=True).start()
        
    def clean_directory(self, directory):
        """Clean a directory by removing files and empty folders"""
        try:
            for root, dirs, files in os.walk(directory, topdown=False):
                for file in files:
                    try:
                        file_path = os.path.join(root, file)
                        os.remove(file_path)
                    except (OSError, PermissionError):
                        continue
                        
                for dir_name in dirs:
                    try:
                        dir_path = os.path.join(root, dir_name)
                        os.rmdir(dir_path)
                    except (OSError, PermissionError):
                        continue
        except (OSError, PermissionError):
            pass
            
    def analyze_advanced_cleaning(self):
        """Analyze advanced cleaning options"""
        if self.cleaning_in_progress:
            return
            
        self.cleaning_in_progress = True
        self.advanced_log.delete(1.0, tk.END)
        self.advanced_progress['value'] = 0
        
        def analyze():
            total_size = 0
            
            try:
                # Analyze prefetch data
                if self.prefetch_var.get():
                    self.log_message(self.advanced_log, "Analyzing prefetch data...")
                    prefetch_dir = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Prefetch')
                    if os.path.exists(prefetch_dir):
                        size = self.calculate_directory_size(prefetch_dir)
                        total_size += size
                        self.log_message(self.advanced_log, f"Found {self.format_size(size)} in prefetch folder")
                
                # Analyze log files
                if self.log_files_var.get():
                    self.log_message(self.advanced_log, "Analyzing log files...")
                    log_dirs = [
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Logs'),
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'debug'),
                        os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\INetCache")
                    ]
                    
                    for log_dir in log_dirs:
                        if os.path.exists(log_dir):
                            size = self.calculate_directory_size(log_dir)
                            total_size += size
                            self.log_message(self.advanced_log, f"Found {self.format_size(size)} in {log_dir}")
                
                # Analyze memory dumps
                if self.memory_dumps_var.get():
                    self.log_message(self.advanced_log, "Analyzing memory dumps...")
                    dump_dirs = [
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Minidump'),
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'memory.dmp')
                    ]
                    
                    for dump_path in dump_dirs:
                        if os.path.exists(dump_path):
                            if os.path.isfile(dump_path):
                                size = os.path.getsize(dump_path)
                            else:
                                size = self.calculate_directory_size(dump_path)
                            total_size += size
                            self.log_message(self.advanced_log, f"Found {self.format_size(size)} in {dump_path}")
                
                self.log_message(self.advanced_log, f"\nTotal space that can be freed: {self.format_size(total_size)}")
                self.advanced_progress['value'] = 100
                
            except Exception as e:
                self.log_message(self.advanced_log, f"Error during analysis: {str(e)}")
            finally:
                self.cleaning_in_progress = False
                
        threading.Thread(target=analyze, daemon=True).start()
        
    def clean_advanced(self):
        """Perform advanced cleaning"""
        if self.cleaning_in_progress:
            return
            
        if not messagebox.askyesno("Confirm", "Are you sure you want to proceed with advanced cleaning?\nThis may affect system performance temporarily."):
            return
            
        self.cleaning_in_progress = True
        self.advanced_log.delete(1.0, tk.END)
        self.advanced_progress['value'] = 0
        
        def clean():
            try:
                cleaned_size = 0
                
                # Clean prefetch data
                if self.prefetch_var.get():
                    self.log_message(self.advanced_log, "Cleaning prefetch data...")
                    prefetch_dir = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Prefetch')
                    if os.path.exists(prefetch_dir):
                        size_before = self.calculate_directory_size(prefetch_dir)
                        self.clean_directory(prefetch_dir)
                        size_after = self.calculate_directory_size(prefetch_dir)
                        cleaned_size += (size_before - size_after)
                        self.log_message(self.advanced_log, f"Cleaned {self.format_size(size_before - size_after)} from prefetch folder")
                
                # Clean log files
                if self.log_files_var.get():
                    self.log_message(self.advanced_log, "Cleaning log files...")
                    log_dirs = [
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Logs'),
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'debug'),
                        os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\INetCache")
                    ]
                    
                    for log_dir in log_dirs:
                        if os.path.exists(log_dir):
                            size_before = self.calculate_directory_size(log_dir)
                            self.clean_directory(log_dir)
                            size_after = self.calculate_directory_size(log_dir)
                            cleaned_size += (size_before - size_after)
                            self.log_message(self.advanced_log, f"Cleaned {self.format_size(size_before - size_after)} from {log_dir}")
                
                # Clean memory dumps
                if self.memory_dumps_var.get():
                    self.log_message(self.advanced_log, "Cleaning memory dumps...")
                    dump_dirs = [
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Minidump'),
                        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'memory.dmp')
                    ]
                    
                    for dump_path in dump_dirs:
                        if os.path.exists(dump_path):
                            if os.path.isfile(dump_path):
                                size_before = os.path.getsize(dump_path)
                                try:
                                    os.remove(dump_path)
                                    cleaned_size += size_before
                                    self.log_message(self.advanced_log, f"Cleaned {self.format_size(size_before)} from {dump_path}")
                                except (OSError, PermissionError):
                                    continue
                            else:
                                size_before = self.calculate_directory_size(dump_path)
                                self.clean_directory(dump_path)
                                size_after = self.calculate_directory_size(dump_path)
                                cleaned_size += (size_before - size_after)
                                self.log_message(self.advanced_log, f"Cleaned {self.format_size(size_before - size_after)} from {dump_path}")
                
                self.log_message(self.advanced_log, f"\nTotal space freed: {self.format_size(cleaned_size)}")
                self.advanced_progress['value'] = 100
                messagebox.showinfo("Success", f"Advanced cleaning completed!\nFreed: {self.format_size(cleaned_size)}")
                
            except Exception as e:
                self.log_message(self.advanced_log, f"Error during cleaning: {str(e)}")
                messagebox.showerror("Error", f"An error occurred during cleaning: {str(e)}")
            finally:
                self.cleaning_in_progress = False
                
        threading.Thread(target=clean, daemon=True).start()
        
    def refresh_disk_usage(self):
        """Refresh disk usage information"""
        self.disk_usage_text.delete(1.0, tk.END)
        
        try:
            partitions = psutil.disk_partitions()
            for partition in partitions:
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    total = usage.total
                    used = usage.used
                    free = usage.free
                    percent = (used / total) * 100
                    
                    info = f"Drive {partition.device} ({partition.mountpoint})\n"
                    info += f"  Total: {self.format_size(total)}\n"
                    info += f"  Used: {self.format_size(used)} ({percent:.1f}%)\n"
                    info += f"  Free: {self.format_size(free)}\n"
                    info += f"  File System: {partition.fstype}\n\n"
                    
                    self.disk_usage_text.insert(tk.END, info)
                except (OSError, PermissionError):
                    continue
        except Exception as e:
            self.disk_usage_text.insert(tk.END, f"Error getting disk usage: {str(e)}")
            
    def add_scheduled_cleanup(self):
        """Add a scheduled cleanup job"""
        freq = self.schedule_freq.get()
        time_str = self.schedule_time.get()
        
        if not freq or not time_str:
            messagebox.showerror("Error", "Please select frequency and time")
            return
            
        try:
            # Validate time format
            datetime.strptime(time_str, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
            
        job_id = f"{freq}_{time_str}"
        if job_id in self.scheduled_jobs:
            messagebox.showerror("Error", "This schedule already exists")
            return
            
        # Add to scheduled jobs
        self.scheduled_jobs[job_id] = {
            'frequency': freq,
            'time': time_str,
            'enabled': True
        }
        
        self.save_settings()
        messagebox.showinfo("Success", f"Scheduled cleanup added: {freq} at {time_str}")
        
    def remove_scheduled_cleanup(self):
        """Remove a scheduled cleanup job"""
        # This would typically show a list of scheduled jobs to remove
        # For simplicity, we'll just clear all schedules
        if self.scheduled_jobs:
            if messagebox.askyesno("Confirm", "Remove all scheduled cleanups?"):
                self.scheduled_jobs.clear()
                self.save_settings()
                messagebox.showinfo("Success", "All scheduled cleanups removed")
        else:
            messagebox.showinfo("Info", "No scheduled cleanups to remove")
            
    def add_custom_path(self):
        """Add a custom path for cleaning"""
        path = filedialog.askdirectory(title="Select directory to clean")
        if path:
            if path not in self.custom_paths:
                self.custom_paths.append(path)
                self.save_settings()
                self.refresh_custom_paths_list()
                messagebox.showinfo("Success", f"Added custom path: {path}")
            else:
                messagebox.showinfo("Info", "Path already exists")
                
    def remove_custom_path(self):
        """Remove a custom path"""
        selection = self.custom_paths_listbox.curselection()
        if selection:
            index = selection[0]
            path = self.custom_paths[index]
            del self.custom_paths[index]
            self.save_settings()
            self.refresh_custom_paths_list()
            messagebox.showinfo("Success", f"Removed custom path: {path}")
        else:
            messagebox.showinfo("Info", "Please select a path to remove")
            
    def refresh_custom_paths_list(self):
        """Refresh the custom paths listbox"""
        self.custom_paths_listbox.delete(0, tk.END)
        for path in self.custom_paths:
            self.custom_paths_listbox.insert(tk.END, path)
            
    def clean_custom_paths(self):
        """Clean custom paths"""
        if not self.custom_paths:
            messagebox.showinfo("Info", "No custom paths to clean")
            return
            
        if not messagebox.askyesno("Confirm", "Are you sure you want to clean all custom paths?"):
            return
            
        cleaned_size = 0
        for path in self.custom_paths:
            if os.path.exists(path):
                try:
                    size_before = self.calculate_directory_size(path)
                    self.clean_directory(path)
                    size_after = self.calculate_directory_size(path)
                    cleaned_size += (size_before - size_after)
                except Exception as e:
                    messagebox.showerror("Error", f"Error cleaning {path}: {str(e)}")
                    
        messagebox.showinfo("Success", f"Custom paths cleaned!\nFreed: {self.format_size(cleaned_size)}")
        
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists('cleanup_settings.json'):
                with open('cleanup_settings.json', 'r') as f:
                    data = json.load(f)
                    self.custom_paths = data.get('custom_paths', [])
                    self.scheduled_jobs = data.get('scheduled_jobs', {})
        except Exception:
            self.custom_paths = []
            self.scheduled_jobs = {}
            
    def save_settings(self):
        """Save settings to file"""
        try:
            data = {
                'custom_paths': self.custom_paths,
                'scheduled_jobs': self.scheduled_jobs
            }
            with open('cleanup_settings.json', 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")
            
    def run(self):
        """Start the application"""
        # Initial disk usage refresh
        self.refresh_disk_usage()
        
        # Start the main loop
        self.root.mainloop()

if __name__ == "__main__":
    app = WindowsCleanupUtility()
    app.run()
