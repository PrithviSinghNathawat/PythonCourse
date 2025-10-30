from tkinter import *

def button_clicked():
    my_label["text"] = input.get()

window = Tk()

window.title("First Program")
window.minsize(width=500,height=300)
window.config(padx=20, pady=20)

#Label
my_label = Label(text = 'Miles', font = ("Arial",16))
my_label.grid(column=2,row=0)

my_label2 = Label(text = 'Km', font = ("Arial",16))
my_label2.grid(column=2,row=1)

my_label3 = Label(text = 'is equal to', font = ("Arial",16))
my_label3.grid(column=0,row=1)



def button_clicked():
    my_label["text"] = input.get()

button = Button(text="calculate", command=button_clicked)
button.grid(column=1,row=2)

input = Entry()
input.grid(column=1,row=0)

input2= Entry()
input2.grid(column=1,row=1)








window.mainloop ()