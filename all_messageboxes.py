import tkinter as tk
from tkinter import messagebox

window = tk.Tk()

all_messagebox_label = tk.Label(window,text = "all messageboxes")
all_messagebox_label.pack()

messagebox.showinfo("Show Info","information")
messagebox.showwarning("Show Warning","Display Warning")
messagebox.showerror("Show error","Display Error")
messagebox.askquestion("ask Question","Are You Sure")
messagebox.askokcancel("Ask Ok Or Cancel","Do You Want Too Contenue")
messagebox.askretrycancel("Ask Retry Cancel","Retry Or Cancel")

window.mainloop()