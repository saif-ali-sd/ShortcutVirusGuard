import os, psutil, time, ctypes
import win32file, win32con

BAD_EXT = (".vbs", ".js", ".jse", ".wsf")
PROTECTED_FOLDERS = ["System Volume Information", "$RECYCLE.BIN"]

def notify(msg):
    ctypes.windll.user32.MessageBoxW(0, msg, "ShortcutVirusGuard", 0x40)

def log(msg):
    try:
        with open(os.path.join(os.getcwd(), "logs.txt"), "a") as f:
            f.write(time.ctime() + "  " + msg + "\n")
    except:
        pass

def get_drives():
    drives = []
    bitmask = win32file.GetLogicalDrives()
    for i in range(26):
        if bitmask & (1 << i):
            d = f"{chr(65+i)}:\\"
            try:
                if win32file.GetDriveType(d) == win32file.DRIVE_REMOVABLE:
                    drives.append(d)
            except:
                pass
    return drives

def kill_payloads():
    for p in psutil.process_iter():
        try:
            cmd = " ".join(p.cmdline()).lower()
            if ("wscript.exe" in cmd or "cscript.exe" in cmd) and any(e in cmd for e in BAD_EXT):
                p.kill()
                log("Blocked: " + cmd)
        except:
            pass

def clear_attributes(path):
    try:
        win32file.SetFileAttributes(
            path,
            win32con.FILE_ATTRIBUTE_NORMAL
        )
    except:
        pass

def repair_drive(drive):
    for root, dirs, files in os.walk(drive, topdown=True):
        dirs[:] = [d for d in dirs if d not in PROTECTED_FOLDERS]

        for f in files:
            path = os.path.join(root, f)

            clear_attributes(path)  # ✅ silent, no cmd

            if f.lower().endswith(BAD_EXT):
                try:
                    os.remove(path)
                    log("Deleted: " + path)
                except:
                    pass

def run(stop_event):
    drives = get_drives()
    if not drives:
        notify("No USB detected")
        return

    notify("USB scan started")

    for d in drives:
        if stop_event.is_set():
            return
        repair_drive(d)

    kill_payloads()
    notify("USB scan completed")
