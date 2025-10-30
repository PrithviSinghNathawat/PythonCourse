from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
TICK = "✔"
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global reps 

    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    label.config(text = "")
    reps = 0
    label2.config(text="Timer", fg=GREEN)


# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps = reps +1
    
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if (reps % 2 != 0):   
        count_down(work_sec)
        label2.config(text = "WORK", font=(FONT_NAME,40,"bold"),foreground=GREEN,bg=YELLOW)
    elif (reps == 8):
        count_down(long_break_sec)
        label2.config(text = "BREAK", font=(FONT_NAME,40,"bold"),foreground=RED,bg=YELLOW)
    elif(reps % 2 == 0):
        count_down(short_break_sec)
        label2.config(text = "BREAK", font=(FONT_NAME,40,"bold"),foreground=PINK,bg=YELLOW)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if (count>0):
        global timer
        timer = window.after(1000, count_down, count-1)
    else:
        start_timer()
        if reps %2 == 0:
            global tickmark
            tickmark = tickmark + "✔"
            label.config(text = tickmark ,font=("Arial",20),bg=YELLOW,foreground=GREEN)
        

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Tomato Timer")
window.config(padx=100,pady=50, bg=YELLOW)
  
canvas = Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)

tom_image=PhotoImage(file="pomodoro-start/tomato.png")
canvas.create_image(100,112, image=tom_image)
timer_text = canvas.create_text(100,130, text="00:00", fill="yellow",font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1,row=1)

reps = 0
tickmark="✔"
button1 = Button(text="Start",bg=YELLOW, command = start_timer)
button1.grid(column=0,row=2)

button2 = Button(text="Reset",bg=YELLOW, command=reset_timer)
button2.grid(column=2,row=2)

label=Label(text = TICK, font=("Arial",20),bg=YELLOW,foreground=GREEN)
label.grid(column=1,row=3)

label2=Label(text = "Timer", font=(FONT_NAME,40,"bold"),foreground=GREEN,bg=YELLOW)
label2.grid(column=1,row=0)



window.mainloop()