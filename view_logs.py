import os
import json
from datetime import datetime
from pathlib import Path


def display_simple_logs():
    """Display logs from the simple keylogger"""
    log_dir = Path("logs")
    if not log_dir.exists():
        print("No logs directory found.")
        return
    
    log_files = list(log_dir.glob("keylog_*.txt"))
    if not log_files:
        print("No log files found.")
        return
    
    print("Available Simple Log Files:")
    for i, log_file in enumerate(log_files, 1):
        print(f"{i}. {log_file.name}")
    
    try:
        choice = int(input(f"\nEnter log file number (1-{len(log_files)}): ")) - 1
        if 0 <= choice < len(log_files):
            print(f"\nContents of {log_files[choice].name}:")
            print("-" * 50)
            with open(log_files[choice], 'r') as f:
                content = f.read()
                print(content)
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")


def display_advanced_logs():
    """Display logs from the advanced keylogger"""
    log_dir = Path("logs")
    if not log_dir.exists():
        print("No logs directory found.")
        return
    
    log_files = list(log_dir.glob("advanced_keylog_*.json"))
    if not log_files:
        print("No advanced log files found.")
        return
    
    print("Available Advanced Log Files:")
    for i, log_file in enumerate(log_files, 1):
        print(f"{i}. {log_file.name}")
    
    try:
        choice = int(input(f"\nEnter log file number (1-{len(log_files)}): ")) - 1
        if 0 <= choice < len(log_files):
            print(f"\nContents of {log_files[choice].name}:")
            print("-" * 50)
            with open(log_files[choice], 'r') as f:
                for line in f:
                    try:
                        log_entry = json.loads(line.strip())
                        print(f"[{log_entry['timestamp']}] {log_entry['special_name'] or log_entry['key_value']} ({log_entry['event_type']})")
                    except json.JSONDecodeError:
                        # In case of malformed JSON, just print the raw line
                        print(line.strip())
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")


def main():
    print("Log Viewer")
    print("=" * 30)
    print("1. View simple keylogger logs")
    print("2. View advanced keylogger logs")
    print("3. Show all log files")
    
    try:
        choice = int(input("\nEnter your choice (1-3): "))
        
        if choice == 1:
            display_simple_logs()
        elif choice == 2:
            display_advanced_logs()
        elif choice == 3:
            # Show all log files
            log_dir = Path("logs")
            if log_dir.exists():
                simple_logs = list(log_dir.glob("keylog_*.txt"))
                advanced_logs = list(log_dir.glob("advanced_keylog_*.json"))
                
                print("\nSimple Logs:")
                for log in simple_logs:
                    print(f"  - {log.name}")
                
                print("\nAdvanced Logs:")
                for log in advanced_logs:
                    print(f"  - {log.name}")
            else:
                print("No logs directory found.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input.")


if __name__ == "__main__":
    main()