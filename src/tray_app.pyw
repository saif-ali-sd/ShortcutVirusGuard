import sys, os, threading, time
import pystray
from PIL import Image
import guard_engine

def resource_path(relative):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative)
    return os.path.join(os.path.abspath("."), relative)

ICON_PATH = resource_path("assets/icon.png")

stop_event = threading.Event()
running = False

def start(icon, item):
    global running
    if running:
        return
    running = True
    stop_event.clear()
    threading.Thread(
        target=guard_engine.run,
        args=(stop_event,),
        daemon=True
    ).start()

def stop(icon, item):
    global running
    stop_event.set()
    running = False

def exit_app(icon, item):
    stop(icon, item)
    icon.stop()
    os._exit(0)   # <- CRITICAL: force stop exe

def main():
    image = Image.open(ICON_PATH)
    menu = pystray.Menu(
        pystray.MenuItem("Start Protection", start),
        pystray.MenuItem("Stop Protection", stop),
        pystray.MenuItem("Exit", exit_app)
    )

    icon = pystray.Icon("ShortcutVirusGuard", image, "ShortcutVirusGuard", menu)
    icon.run()  # BLOCKS forever

if __name__ == "__main__":
    main()
