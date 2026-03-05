#Currently a prank :)
import rotatescreen
import time
import random
import os
import ctypes
import tkinter as tk
import threading

# Initialize primary screen
screen = rotatescreen.get_primary_display()
ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 3)

GLITCH_CHARS = "█▓▒░▌▐▄▀■▲●⧗⛧⛓☠⤫⤬"

# === Flashing glitch popup windows ===
def popup_flash():
    for _ in range(5):
        win = tk.Tk()
        win.title("System Error")
        win.configure(bg=random.choice(["#8B0000", "black"]))
        win.geometry(f"400x150+{random.randint(0,1000)}+{random.randint(0,600)}")
        msg = tk.Label(win, text=random.choice([
            "SYSTEM ERROR",
            "CORRUPTION DETECTED",
            "MALFUNCTION: CODE RED",
            "MEMORY SPILL",
            "GLITCH_0x001"
        ]), fg="red", bg="black", font=("Consolas", 14, "bold"))
        msg.pack(expand=True, fill="both")
        win.after(700, win.destroy)
        threading.Thread(target=win.mainloop, daemon=True).start()
        time.sleep(0.15)

# === Glitch text output ===
def glitch_console(lines=25):
    os.system("cls")
    print(">>> SYSTEM INSTABILITY DETECTED\n")
    for _ in range(lines):
        print(''.join(random.choice(GLITCH_CHARS) for _ in range(80)))
        time.sleep(0.02)

# === Fake Red Screen of Death ===
def red_screen():
    root = tk.Tk()
    root.configure(bg="#1a0000")
    root.attributes("-fullscreen", True)
    root.title("CRITICAL ERROR")

    msg = tk.Label(root, text="""
CRITICAL SYSTEM ERROR

A fatal exception has occurred and the system is unstable.

Please do not panic.
Press ESC to attempt recovery.
""", fg="red", bg="#1a0000", font=("Courier", 20, "bold"))
    msg.pack(expand=True)

    # Allow exit with ESC key
    def close(event=None):
        root.destroy()

    root.bind("<Escape>", close)
    root.mainloop()

# === Main Chaos Sequence ===
def run_prank():
    try:
        os.system("cls")
        print("Launching prank...")

        # Rotate, spam, popup
        for _ in range(12):
            screen.rotate_to(random.choice([0, 90, 180, 270]))
            popup_flash()
            glitch_console()
            time.sleep(0.25)

        # Final red screen
        screen.rotate_to(180)
        red_screen()

    finally:
        # Always restore
        screen.rotate_to(0)
        os.system("cls")
        print("✅ Screen restored. Prank complete.")
        time.sleep(2)

run_prank()
