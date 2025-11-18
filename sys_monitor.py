# Project: Termux System Monitor
# Author: Elias Kadzo

import psutil
# ... rest of the code ...
import psutil/
import time
import os

# --- Helper Functions ---

def convert_bytes(bytes):
    """Converts bytes into human-readable format (GB, MB)."""
    if bytes >= 1024**3:
        return f"{bytes / (1024**3):.2f} GB"
    elif bytes >= 1024**2:
        return f"{bytes / (1024**2):.2f} MB"
    else:
        return f"{bytes} B"

def display_bar(percent):
    """Generates a simple text progress bar."""
    # Ensure percent is a number between 0 and 100
    percent = max(0, min(100, percent))
    bar_length = 20
    filled_length = int(bar_length * percent / 100)
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    return f"[{bar}] {percent:5.1f}%"

def get_stats():
    """Gathers all necessary system statistics, handling Termux permissions."""
    
    # CPU Stats: Often blocked on Termux. Use try/except for graceful failure.
    cpu_percent = 0.0
    try:
        # psutil.cpu_percent waits for 0.1s to get a reading, which is good
        cpu_percent = psutil.cpu_percent(interval=0.1)
    except PermissionError:
        cpu_percent = -1 # Use -1 to indicate blocked access
        
    # Memory Stats (Usually works fine)
    mem = psutil.virtual_memory()
    total_mem = convert_bytes(mem.total)
    used_mem = convert_bytes(mem.used)
    mem_percent = mem.percent

    # Disk Stats (Focus on the Termux home directory, '/data/data/com.termux/files/home')
    # Use os.getenv('HOME') to get the correct path.
    disk_path = os.getenv('HOME', '/')
    try:
        disk = psutil.disk_usage(disk_path)
        total_disk = convert_bytes(disk.total)
        used_disk = convert_bytes(disk.used)
        disk_percent = disk.percent
    except Exception as e:
        # Fallback if disk usage on the home path is blocked
        total_disk = "N/A"
        used_disk = "N/A"
        disk_percent = 0
        
    # Battery Status is highly restricted on Termux and often causes errors, so we omit it for stability.
    
    return {
        'cpu_percent': cpu_percent,
        'mem_total': total_mem,
        'mem_used': used_mem,
        'mem_percent': mem_percent,
        'disk_total': total_disk,
        'disk_used': used_disk,
        'disk_percent': disk_percent,
    }

def monitor_loop():
    """Main loop to continuously refresh and display system statistics."""
    
    print("\n--- Real-Time System Monitor (Press Ctrl+C to Stop) ---")

    try:
        while True:
            # 1. Clear the screen (ANSI escape code)
            os.system('clear')

            # 2. Get the latest data
            stats = get_stats()
            
            # 3. Display the information neatly
            
            # Header
            print("-" * 50)
            print(f"TERMINAL SYSTEM MONITOR | Refresh Rate: 1 sec")
            print("-" * 50)
            
            # CPU
            print("CPU Usage:")
            if stats['cpu_percent'] == -1:
                print("   Access Blocked (Android Kernel Restriction)")
            else:
                print(f"   {display_bar(stats['cpu_percent'])}")
            
            # Memory
            print("\nMemory (RAM) Usage:")
            print(f"   Total: {stats['mem_total']:<10} | Used: {stats['mem_used']}")
            print(f"   {display_bar(stats['mem_percent'])}")

            # Disk
            print("\nDisk (Storage) Usage:")
            print(f"   (Termux Home Directory)")
            print(f"   Total: {stats['disk_total']:<10} | Used: {stats['disk_used']}")
            print(f"   {display_bar(stats['disk_percent'])}")
            
            print("-" * 50)

            # Wait for 1 second before refreshing
            time.sleep(1)

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\nMonitor stopped by user.")
    except Exception as e:
        print(f"\nMonitor error: {e}")

if __name__ == "__main__":
    monitor_loop()
