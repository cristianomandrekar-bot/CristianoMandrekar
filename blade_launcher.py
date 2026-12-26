
import tkinter as tk
from tkinter import messagebox
import subprocess
import webbrowser

root = tk.Tk()
root.title("BLADE LAUNCHER")
root.geometry("700x480")
root.configure(bg="#090909")
root.resizable(False, False)

tk.Label(
    root,
    text="BLADE CLIENT",
    font=("Arial", 32, "bold"),
    fg="#ff3347",
    bg="#090909"
).pack(pady=35)

tk.Label(
    root,
    text="MINECRAFT LAUNCHER",
    font=("Arial", 15),
    fg="white",
    bg="#090909"
).pack(pady=10)


def launch():
    try:
        subprocess.Popen(["cmd", "/c", "start", "", "minecraft://"])
    except Exception as e:
        messagebox.showerror("BLADE LAUNCHER", str(e))


def website():
    webbrowser.open("https://minecraft.net")


def close():
    root.destroy()


tk.Button(
    root,
    text="LAUNCH MINECRAFT",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#ff3347",
    activebackground="#cc2233",
    width=25,
    command=launch
).pack(pady=25)

tk.Button(
    root,
    text="MINECRAFT WEBSITE",
    font=("Arial", 12),
    fg="white",
    bg="#222222",
    width=25,
    command=website
).pack(pady=10)

tk.Button(
    root,
    text="EXIT",
    font=("Arial", 12),
    fg="white",
    bg="#222222",
    width=25,
    command=close
).pack(pady=10)

tk.Label(
    root,
    text="BLADE LAUNCHER | Made by BLADE",
    font=("Arial", 9),
    fg="#777777",
    bg="#090909"
).pack(side="bottom", pady=15)

root.mainloop()
