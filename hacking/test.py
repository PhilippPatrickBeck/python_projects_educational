# Harmlose Ransomware-Awareness-Demo
# Kein Ransomware-Programm:
# - kein Fullscreen
# - kein Autostart
# - kein Netzwerk
# - keine Verschlüsselung
# - keine Kontodaten-/IBAN-Eingabe
# - keine Zahlungsaufforderung

import tkinter as tk

def demo_beenden():
    root.destroy()

root = tk.Tk()
root.title("Awareness-Demo – KEIN Ransomware-Programm")
root.geometry("620x340")

tk.Label(
    root,
    text="STOPP – nur eine Schulungsdemo!",
    font=("Arial", 18, "bold")
).pack(pady=12)

tk.Label(
    root,
    text=(
        "Dieses Fenster simuliert nur eine Warnung.\n"
        "Es sperrt nichts, verschlüsselt nichts und fordert kein Geld.\n\n"
        "In einem echten Ransomware-Fall:\n"
        "1. Nicht zahlen.\n"
        "2. Netzwerk trennen.\n"
        "3. IT/Sicherheitsteam informieren.\n"
        "4. Keine Kontodaten oder Zugangsdaten eingeben.\n"
        "5. Backups und Vorfallmeldung prüfen."
    ),
    font=("Arial", 11),
    wraplength=560,
    justify="left"
).pack(pady=8)

tk.Label(
    root,
    text="Merke: Eine IBAN-/Kontonummer-Eingabe in einer Schadsoftware ist ein Warnsignal, kein Zahlungsweg.",
    font=("Arial", 10, "italic"),
    wraplength=560
).pack(pady=8)

tk.Button(
    root,
    text="Demo beenden",
    command=demo_beenden
).pack(pady=12)

root.mainloop()
