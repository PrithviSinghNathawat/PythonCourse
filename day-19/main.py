from turtle import Turtle, Screen
import random

screen = Screen()
is_race_on=False
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make Your Prompt", prompt="Which turtle will win the race? Enter a colour")
colors=["red","orange","yellow","blue","purple","green"]
y_cor=[-150,-90,-30,30,90,150]
all_turt=[]

for turtle_index in range(0,6):
    tim=Turtle(shape="turtle")
    tim.penup()
    tim.color(colors[turtle_index])
    tim.goto(x=-235,y=y_cor[turtle_index])
    all_turt.append(tim)

if user_bet:
    is_race_on = True
while is_race_on:
    for turtle in all_turt:
        rand_dist=random.randint(0,10)        
        if turtle.xcor()>230:
            turtle.forward(rand_dist)
            is_race_on=False
            if(user_bet==turtle.pencolor()):
                print(f"You have won! The {turtle.pencolor()} turtle is the winner!")
            else:
                print(f"You have lost! The {turtle.pencolor()} turtle is the winner!")
screen.exitonclick()
