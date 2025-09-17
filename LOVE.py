import tkinter as tk
from tkinter import messagebox
import random

def on_yes():
    root.destroy()  # Close the first window
    open_final_window()

def open_final_window():
    final = tk.Tk()
    final.title("Happily Ever After 💖")
    final.geometry("600x400")
    final.configure(bg="lightpink")

    label = tk.Label(final, text="Happily Ever After 💍💖", 
                     font=("Arial", 24, "bold"), bg="lightpink", fg="darkred")
    label.pack(pady=40)

    def rain_hearts():
        heart = tk.Label(final, text="💖", font=("Arial", 20), bg="lightpink")
        x = random.randint(20, final.winfo_width() - 40)
        heart.place(x=x, y=0)

        def fall():
            y = heart.winfo_y() + 5
            if y < final.winfo_height():
                heart.place(x=x, y=y)
                final.after(50, fall)
            else:
                heart.destroy()

        fall()
        final.after(300, rain_hearts)

    rain_hearts()
    final.mainloop()

def on_no_hover(event):
    global no_size
    label.config(text="😢 Please don’t say No...")
    hover_label.config(text="You can’t click me! 💔")

    # Move the No button randomly
    new_x = random.randint(50, root.winfo_width() - 120)
    new_y = random.randint(80, root.winfo_height() - 80)
    no_btn.place(x=new_x, y=new_y)

    # Shrink button size
    if no_size > 6:
        no_size -= 2
        no_btn.config(font=("Arial", no_size))

def on_no_leave(event):
    label.config(text="Will you accept my proposal?")
    hover_label.config(text="")

def on_yes_hover(event):
    yes_btn.config(font=("Arial", 20, "bold"), bg="pink", cursor="hand2")

def on_yes_leave(event):
    yes_btn.config(font=("Arial", 14), bg="SystemButtonFace", cursor="arrow")

# Main window
root = tk.Tk()
root.title("Proposal 💌")
root.geometry("600x400")
root.configure(bg="lightpink")

label = tk.Label(root, text="Will you accept my proposal?", 
                 font=("Arial", 18, "bold"), bg="lightpink", fg="darkred")
label.pack(pady=40)

# Hover-text label under main text
hover_label = tk.Label(root, text="", font=("Arial", 12), bg="lightpink", fg="blue")
hover_label.pack(pady=5)

# Yes button
yes_btn = tk.Button(root, text="Yes 💖", font=("Arial", 14), command=on_yes)
yes_btn.place(x=200, y=250)

# No button
no_size = 14
no_btn = tk.Button(root, text="No 💔", font=("Arial", no_size), cursor="hand2")
no_btn.place(x=350, y=250)

# Bind events
no_btn.bind("<Enter>", on_no_hover)
no_btn.bind("<Leave>", on_no_leave)
yes_btn.bind("<Enter>", on_yes_hover)
yes_btn.bind("<Leave>", on_yes_leave)

root.mainloop()