import tkinter as tk
import time
import math

root = tk.Tk()
root.title("Analog Clock by Nuhan Habib")


WIDTH = 400
HEIGHT = 400
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
CLOCK_RADIUS = 180


canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

def draw_clock_face():
    canvas.create_oval(CENTER_X - CLOCK_RADIUS, CENTER_Y - CLOCK_RADIUS,
                       CENTER_X + CLOCK_RADIUS, CENTER_Y + CLOCK_RADIUS,
                       outline="black", width=4)

    for i in range(1, 13):
        angle = math.radians(i * 30 - 90)
        x = CENTER_X + (CLOCK_RADIUS - 30) * math.cos(angle)
        y = CENTER_Y + (CLOCK_RADIUS - 30) * math.sin(angle)
        canvas.create_text(x, y, text=str(i), font=("Helvetica", 16, "bold"))
        
    canvas.create_oval(CENTER_X - 5, CENTER_Y - 5,
                       CENTER_X + 5, CENTER_Y + 5, fill="black")

def update_clock():
    canvas.delete("hands")
    
    current_time = time.localtime()
    sec = current_time.tm_sec
    minute = current_time.tm_min
    hour = current_time.tm_hour % 12
    
    
    sec_angle = math.radians(sec * 6 - 90)
    min_angle = math.radians((minute + sec / 60) * 6 - 90)
    hour_angle = math.radians((hour + minute / 60) * 30 - 90)

    
    
    canvas.create_line(CENTER_X, CENTER_Y,
                       CENTER_X + (CLOCK_RADIUS - 90) * math.cos(hour_angle),
                       CENTER_Y + (CLOCK_RADIUS - 90) * math.sin(hour_angle),
                       width=8, fill="black", tags="hands")
    
    canvas.create_line(CENTER_X, CENTER_Y,
                       CENTER_X + (CLOCK_RADIUS - 50) * math.cos(min_angle),
                       CENTER_Y + (CLOCK_RADIUS - 50) * math.sin(min_angle),
                       width=4, fill="black", tags="hands")

    canvas.create_line(CENTER_X, CENTER_Y,
                       CENTER_X + (CLOCK_RADIUS - 20) * math.cos(sec_angle),
                       CENTER_Y + (CLOCK_RADIUS - 20) * math.sin(sec_angle),
                       width=2, fill="red", tags="hands")
    
    root.after(1000, update_clock)


draw_clock_face()
update_clock()
root.mainloop()
