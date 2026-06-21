import tkinter as tk
from navbar import create_navbar
from home import show_home

APP_BG = "#f4f7fb"

root = tk.Tk()
root.title("G-TEC Education")
root.geometry("1280x720")
root.minsize(1200, 700)
root.state("zoomed")
root.configure(bg=APP_BG)

root.grid_rowconfigure(0, weight=0)
root.grid_rowconfigure(1, weight=1)
root.grid_columnconfigure(0, weight=1)

navbar_frame = tk.Frame(root, bg=APP_BG)
navbar_frame.grid(row=0, column=0, sticky="ew")

content_frame = tk.Frame(root, bg=APP_BG)
content_frame.grid(row=1, column=0, sticky="nsew")

content_frame.grid_rowconfigure(0, weight=1)
content_frame.grid_columnconfigure(0, weight=1)


def clear_page():
    for widget in content_frame.winfo_children():
        widget.destroy()


create_navbar(navbar_frame, content_frame, clear_page)
show_home(content_frame, clear_page)

root.mainloop()

