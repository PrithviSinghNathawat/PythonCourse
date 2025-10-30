import random as r
import turtle
import turtle as t
t.colormode(255)
l = [(188, 19, 46), (244, 233, 61), (252, 230, 236), (217, 238, 244), (195, 76, 34), (218, 66, 106), (15, 142, 89),
     (196, 176, 19), (21, 125, 173), (108, 182, 209), (18, 167, 213), (209, 153, 90), (26, 40, 75)]
tim = t.Turtle()
tim.speed('fastest')
tim.hideturtle()
y = 0
tim.penup()
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
for i in range(10):
    for j in range(10):
        tim.dot(20, r.choice(l))
        tim.forward(50)
    tim.setheading(90)
    tim.forward(50)
    tim.setheading(180)
    tim.forward(500)
    tim.setheading(0)
    


turtle.exitonclick()
