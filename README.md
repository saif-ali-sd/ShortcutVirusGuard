# ShortcutVirusGuard 🛡️

ShortcutVirusGuard is a lightweight Windows tray application that protects USB drives from
**shortcut virus infections** (VBS/JS/WSF based malware) by scanning and cleaning removable
drives silently in the background.

It is designed to be simple, safe, and non-intrusive — no full disk scans, no console windows,
and no system slowdown.

---

## 🚀 Features

- 🔌 Scans **only USB / removable drives** (never full system drives)
- 🛑 Blocks malicious `wscript.exe` and `cscript.exe` payloads
- 🧹 Removes shortcut virus files (`.vbs`, `.js`, `.jse`, `.wsf`)
- 📂 Restores hidden files and folders
- 🔕 Runs silently (no console, no flicker)
- 🖥️ System tray application (Start / Stop / Exit)
- 🪟 Uses native Windows APIs (no shell commands)
- 📦 Can be built into a portable EXE
- 🔒 Safe by design: does not delete normal user files

---

## 🧱 Project Structure

```
ShortcutVirusGuard/
│
├── src/
│   ├── tray_app.pyw        # System tray application
│   ├── guard_engine.py     # USB scan & clean engine
│
├── assets/
│   └── icon.png            # Tray icon
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📥 How to Use (Download Version)

1. Download and extract the ZIP file
2. Run `ShortcutVirusGuard.exe`
3. The app will appear in the **system tray** (near the clock)
4. Insert your USB drive
5. Right-click the tray icon → **Start Protection**
6. Wait for scan completion message
7. Safely remove USB drive

---

## 🔍 What It Cleans

ShortcutVirusGuard removes common shortcut virus malware:

- `.vbs` (VBScript)
- `.js` / `.jse` (JavaScript)
- `.wsf` (Windows Script File)

It also restores hidden files and folders on infected USB drives.

---

## 🔐 Safety

- ✔ Scans **only USB drives**
- ✔ Does NOT scan your computer disks
- ✔ Does NOT delete real files
- ✔ Works offline
- ✔ No ads, no tracking
- ✔ No internet access

---

## ⚠️ Important Notes

- Run as **Administrator** for best results
- Windows Defender may warn (false positive due to USB scanning)
- If blocked, click **More info → Run anyway**

---

## 🖥️ System Requirements

- Windows 10 or Windows 11
- No installation required
- No internet required

---

## 🧹 Uninstall

Just delete the folder — nothing is installed on your system.

---

## ❓ FAQ

### Why does Windows warn me?
Because the app is not code-signed yet (normal for indie tools).

### Does it run in background?
Yes, it stays in the tray until you exit it.

### Does it scan my whole PC?
No, only removable drives.

### Is it open source?
Yes — source code is available on GitHub.

---

## ⚙️ Setup (Developer Mode)

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ShortcutVirusGuard.git
cd ShortcutVirusGuard
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run from source

```bash
python src/tray_app.pyw
```

The app will appear in the **system tray** (hidden icons).

---

## 📦 Build EXE

```bash
pyinstaller ^
  --windowed ^
  --onedir ^
  --name ShortcutVirusGuard ^
  --add-data "assets;assets" ^
  src/tray_app.pyw
```

Output:

```
dist/ShortcutVirusGuard/ShortcutVirusGuard.exe
```

---

## 🔐 Security Notes

- The app scans only removable drives
- No files are uploaded anywhere
- No network access is used
- No registry modification
- No system files are deleted

---

## ⚠️ Disclaimer

This project is for educational and personal protection purposes only.  
Always keep backups of important data.  
The author is not responsible for data loss or misuse.

---

## 📄 License

MIT License

