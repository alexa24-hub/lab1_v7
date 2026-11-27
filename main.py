import tkinter as tk

start_x1, start_y1 = 380, 280
start_x2, start_y2 = 420, 320

hx = 20 
hy = 20 

rectangles = []

def add_rectangle(event=None):
    global start_x1, start_y1, start_x2, start_y2
    
    x1 = start_x1 - hx
    y1 = start_y1 - hy
    x2 = start_x2 + hx
    y2 = start_y2 + hy

    if x1 > 0 and y1 > 0 and x2 < 800 and y2 < 600:
        rect_id = canvas.create_rectangle(x1, y1, x2, y2, outline="black", width=3)
        rectangles.append(rect_id)
        
        start_x1, start_y1 = x1, y1
        start_x2, start_y2 = x2, y2

def remove_rectangle(event=None):
    global start_x1, start_y1, start_x2, start_y2
    
    if rectangles:
        last_rect = rectangles.pop()
        canvas.delete(last_rect)
        
        start_x1 += hx
        start_y1 += hy
        start_x2 -= hx
        start_y2 -= hy

def exit_app(event=None):
    root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Lab 1 - Variant 7")
    root.geometry("800x600")
    root.configure(bg="white")

    canvas = tk.Canvas(root, width=800, height=600, bg="white", highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    canvas.create_text(
        400, 30, 
        text="ENTER - add | D - remove | ESC - exit",
        font=("Arial", 14, "bold"), fill="black"
    )

    root.bind('<Return>', add_rectangle)
    root.bind('<d>', remove_rectangle)
    root.bind('<D>', remove_rectangle)
    root.bind('<Escape>', exit_app)

    root.mainloop()