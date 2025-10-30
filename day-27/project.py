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
    input["text"] = input.get()
    input2["text"] = input2.get()

    if(input["text"] != "0"):
        miles = float(input["text"])
        km = round(miles * 1.60934,2)
        input2["text"] = str(km)
        input2.insert(END, string = input2["text"])              
    elif(input2["text"] != "0"):
        km = float(input2["text"])
        miles = round(km * 0.621371,2)
        input["text"] = str(miles)
        input.insert(END, string = input["text"])
    
def reset():
    input.delete(0,END)
    input.insert(END, string = "0")
    input2.delete(0,END)
    input2.insert(END, string = "0")
    
        
button2 = Button(text = "reset", command = reset)
button2.grid(column=2,row=2)

button = Button(text="calculate", command=button_clicked)
button.grid(column=1,row=2)

input = Entry()
input.grid(column=1,row=0)
input.insert(END, string="0")

input2= Entry()
input2.grid(column=1,row=1)
input2.insert(END, string="0")








window.mainloop ()