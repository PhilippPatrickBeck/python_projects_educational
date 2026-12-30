# Harmlose Spaghetti-Demo – nur GUI-Lernen.
# Kein Ransomware-Verhalten, kein Autostart, kein Netzwerk, kein Fullscreen.

import tkinter as tk

global_label = None
global_entry = None
global_counter = 0

def mach_was_komisches():
    global global_counter
    global_counter = global_counter + 1
    global_label.config(text="Klick Nummer: " + str(global_counter))

def noch_mehr_spaghetti():
    global global_entry
    text = global_entry.get()
    if text == "":
        global_label.config(text="Du hast nichts eingetippt. Pasta braucht Text!")
    else:
        global_label.config(text="Deine Lieblingspasta ist: " + text)

def fenster_zu():
    global_label.config(text="Tschüss. Dies war eine harmlose Demo.")
    root.after(800, root.destroy)

root = tk.Tk()
root.title("Harmlose Spaghetti-Demo")
root.geometry("520x260")

global_label = tk.Label(
    root,
    text="Dies ist eine harmlose GUI-Demo. Kein Ransomware-Code.",
    font=("Arial", 12),
    wraplength=480
)
global_label.pack(pady=12)

global_entry = tk.Entry(root, width=40)
global_entry.pack(pady=8)
global_entry.insert(0, "Lieblingspasta")

button1 = tk.Button(root, text="Spaghetti-Klick", command=mach_was_komisches)
button1.pack(pady=4)

button2 = tk.Button(root, text="Pasta anzeigen", command=noch_mehr_spaghetti)
button2.pack(pady=4)

button3 = tk.Button(root, text="Fenster schließen", command=fenster_zu)
button3.pack(pady=8)

root.mainloop()
