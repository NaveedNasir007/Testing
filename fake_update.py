
import tkinter as tk
import time
import random

def fake_update():
    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.configure(bg='black')

    update_text = tk.StringVar()
    update_label = tk.Label(root, textvariable=update_text, fg='white', bg='black', font=('Arial', 24))
    update_label.pack(expand=True)

    update_text.set("Starting system update...")
    root.update()
    time.sleep(2)

    for i in range(101):
        time.sleep(random.uniform(0.01, 0.2))
        update_text.set(f"Updating... {i}% complete")
        root.update()

    update_text.set("Update complete. Your system is now up to date.\nPress any key to exit.")
    root.update()

    def on_key_press(event):
        root.destroy()

    root.bind("<Key>", on_key_press)

    root.mainloop()

if __name__ == "__main__":
    fake_update()
