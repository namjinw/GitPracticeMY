import tkinter as tk
from tkinter import font

root = tk.Tk()
root.title("최신 느낌 GUI")
root.geometry("300x200")

my_font = font.Font(family="Segoe UI", size=12, weight="bold")

label = tk.Label(root, text="안녕하세요!", font=my_font, fg="#333333")
label.pack(pady=20)

button = tk.Button(
    root, 
    text="눌러봐요", 
    font=my_font, 
    bg="#0078D7",  
    fg="white",    
    activebackground="#005A9E",  
    activeforeground="white",
    relief="flat", 
    padx=10, pady=5
)
button.pack()

root.mainloop()
