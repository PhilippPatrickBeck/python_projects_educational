# -*- coding: utf-8 -*-
import tkinter as tk

root = tk.Tk()
root.title("Meine Meinung")
root.geometry("800x300")
root.configure(bg="#0f172a")

label = tk.Label(
    root,
    text="Die Ukraine geht uns einen Scheißdreck an!",
    font=("Arial", 24, "bold"),
    fg="#38bdf8",
    bg="#1e293b",
    wraplength=680,
    padx=30,
    pady=40
)

label.pack(expand=True)
root.mainloop()
