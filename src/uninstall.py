import os, shutil

PROGRAM_DIR = r"C:\Program Files\ShortcutVirusGuard"

# Kill running process
os.system('taskkill /f /im tray_app.exe')

# Remove startup shortcut
startup_file = os.path.join(os.getenv("APPDATA"), "Microsoft\\Windows\\Start Menu\\Programs\\Startup\\ShortcutVirusGuard.bat")
if os.path.exists(startup_file):
    os.remove(startup_file)

# Remove program folder (including venv)
if os.path.exists(PROGRAM_DIR):
    shutil.rmtree(PROGRAM_DIR)

print("ShortcutVirusGuard uninstalled successfully!")
