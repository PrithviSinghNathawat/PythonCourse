from tkinter import *
import pandas 
import random
import time

BACKGROUND_COLOR = "#B1DDC6"

data = pandas.read_csv("flash-card-project-start\data\german_words.csv")
to_learn = data.to_dict(orient="records")
def next_cr():
    global current_card
    current_card = random.choice(to_learn)        
    canvas.itemconfig(old_image, image = card_front_img)
    canvas.itemconfig(card_title, text="German")
    canvas.itemconfig(card_word, text = current_card["German"])
    window.after(3000,flip_card)

def flip_card():        
    canvas.itemconfig(old_image, image = card_back_img)
    canvas.itemconfig(card_title, text = "English")
    canvas.itemconfig(card_word,text = current_card["English"])

def is_known():
    global to_learn
    to_learn=[card for card in to_learn if card != current_card]    
    data = pandas.DataFrame(to_learn)
    data.to_csv("words_to_learn.csv")
    next_cr()
    

    
    
window = Tk()
window.title("Flashg")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)


canvas = Canvas(width = 800, height=526)
card_front_img= PhotoImage(file="flash-card-project-start/images/card_front.png")
card_back_img= PhotoImage(file="flash-card-project-start/images/card_back.png")

old_image = canvas.create_image(400,263,image=card_front_img)

card_title = canvas.create_text(400,150,text="", font=("Ariel",40,"italic"))
card_word = canvas.create_text(400,263,text="",font=("Ariel",60,"bold"))
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)
canvas.grid(row=0,column=0,columnspan=2)

right_img= PhotoImage(file="flash-card-project-start/images/right.png")
right_button = Button(image = right_img,highlightthickness=0,command=is_known)
right_button.grid(row=1,column=0)

wrong_img= PhotoImage(file="flash-card-project-start/images/wrong.png")
wrong_button = Button(image = wrong_img,highlightthickness=0,command=next_cr)
wrong_button.grid(row = 1, column=1)

next_cr()

window.mainloop()
