import turtle
import pandas

screen = turtle.Screen()
screen.title("Tu kya hai be States Games")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

write = turtle.Turtle()
write.speed(0)
write.hideturtle()
write.penup()


game_state=True
cguess=[]
guess=len(cguess)



data = pandas.read_csv("50_states.csv")
states = data["state"].to_list()
while game_state == True:
    answer_state = screen.textinput(title=f"{guess}/50 correct", prompt="what's another state's name?/type {exit} to close.")
    if answer_state == "exit":
        game_state = False
    else:
        for x in states:        
            if x == answer_state:
                cguess.append(x)
                guess=len(cguess)
                row = data[data['state'] == x]
                xcor = row['x'].values[0]
                ycor = row['y'].values[0]        
                write.goto(xcor, ycor)
                write.write(x, align="center", font=("Arial", 8, "normal"))

improv=[]
for x in states:
    if x not in cguess:
        improv.append(x)

df = pandas.DataFrame(improv, columns=['Values'])
df.to_csv('output.csv', index = False)

print(cguess)




