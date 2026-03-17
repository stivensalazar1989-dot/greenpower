# main.py
import tkinter as tk
from gui import GreenPowerApp  # ← GreenPowerApp (NO GreenPowerGUI)

if __name__ == "__main__":
    root = tk.Tk()
    app = GreenPowerApp(root)
    root.mainloop()
