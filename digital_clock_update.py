from tkinter import *
from time import strftime

root = Tk()
root.title("CLOCK by Nuhan Habib")

root.overrideredirect(True) 
root.wm_attributes("-topmost", True)
root.config(bg='black')
root.wm_attributes("-transparentcolor", "black") 

def on_drag_start(event):
    root.x = event.x
    root.y = event.y

def on_drag_motion(event):
    new_x = root.winfo_x() + (event.x - root.x)
    new_y = root.winfo_y() + (event.y - root.y)
    root.geometry(f"+{new_x}+{new_y}")

def time():
    string_time = strftime('%I:%M:%S %p')
    string_day = strftime('%A')
    string_date = strftime('%B %d, %Y')
    
    lbl_time.config(text = string_time)
    lbl_day.config(text = string_day)
    lbl_date.config(text = string_date)
    
    lbl_time.after(1000, time)

lbl_time = Label(root, font = ('Helvetica', 70, 'bold'), background = 'black', foreground = 'cyan')
lbl_time.pack(anchor = 'center', pady=(10,0)) 

lbl_day = Label(root, font = ('Helvetica', 25, 'bold'), background = 'black', foreground = 'cyan')
lbl_day.pack(anchor = 'center')

lbl_date = Label(root, font = ('Helvetica', 20, 'bold'), background = 'black', foreground = 'cyan')
lbl_date.pack(anchor = 'center', pady=(0, 10)) 

for lbl in [lbl_time, lbl_day, lbl_date]:
    lbl.bind("<Button-1>", on_drag_start)
    lbl.bind("<B1-Motion>", on_drag_motion)

time()
mainloop()
