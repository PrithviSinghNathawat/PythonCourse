from tkinter import *
from tkinter import messagebox
import random
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def pass_gen():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    password_list=[letters[x] for x in range(0,nr_letters)]

    password_list+= [symbols[x] for x in range(0,nr_symbols)]

    password_list+= [numbers[x] for x in range(0,nr_numbers)]

    random.shuffle(password_list)
 
    password = "".join(password_list)
    pyperclip.copy(password)
    input_pass.insert(0,f"{password}")

    
# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    input_user["text"]=input_user.get()
    input_email["text"]=input_email.get()
    input_pass["text"]=input_pass.get()
    if input_user["text"] == "" or input_pass == "":
        messagebox.showerror("Error", "Please fill in all fields")
    
    else:
        is_ok = messagebox.askyesno(title= "PassMan",message=f"please confirm? \n Email: {input_email['text']} \n Password:{input_pass['text']} \n User: {input_user['text']} \n continue?")

        if is_ok:
            with open("pass.txt","a") as f:
                f.write(f"{input_user['text']} | {input_email['text']} | {input_pass['text']}")
                f.write("\n")
            input_user.delete(0,END)
            input_pass.delete(0,END)
            input_email.delete(0,END)
            input_email.insert(0,"abc@xyz.com")
            input_user.focus()
    






# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("PassMan")
window.config(padx=50, pady=50)

canvas = Canvas(width =200, height = 200)
myimg = PhotoImage(file = "password-manager-start\logo.png")
canvas.create_image(100,100,image = myimg)
canvas.grid(column=1,row=0)

label_user= Label(text = "Website:")
label_user.grid(column=0, row=1)
label_email= Label(text = "Email/Username:")
label_email.grid(column=0, row=2)
label_pass= Label(text = "Password:")
label_pass.grid(column=0, row=3)

input_user = Entry(width=35)
input_user.grid(column=1, row=1, columnspan=2)
input_user.focus()
input_email= Entry(width=35)
input_email.grid(column=1, row=2, columnspan = 2)
input_email.insert(0,"abc@xyz.com")
input_pass= Entry(width = 27)
input_pass.grid(column=1, row=3)

generate_button = Button(text = "Generate", command = pass_gen)
generate_button.grid(column=2, row = 3)

add_button = Button(text ="Add", width = 36, command = save_password)
add_button.grid(column=1, row=4, columnspan=2)

window.mainloop()
