import os, shutil

PROGRAM_DIR = r"C:\Program Files\ShortcutVirusGuard"

# Create main program folder
os.makedirs(PROGRAM_DIR, exist_ok=True)

# Copy source files
for file in ["src","logs.txt","launcher.bat"]:
    if os.path.exists(file):
        shutil.copytree(file, os.path.join(PROGRAM_DIR, file), dirs_exist_ok=True) if os.path.isdir(file) else shutil.copy(file, PROGRAM_DIR)

# Create Windows startup shortcut
startup = os.path.join(os.getenv("APPDATA"), "Microsoft\\Windows\\Start Menu\\Programs\\Startup")
startup_file = os.path.join(startup, "ShortcutVirusGuard.bat")

with open(startup_file,"w") as f:
    f.write(f'start "" "{PROGRAM_DIR}\\launcher.bat"')

print("ShortcutVirusGuard installed successfully!")
