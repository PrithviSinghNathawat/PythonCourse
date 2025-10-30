from turtle import Turtle

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.setheading(90)
        self.shape("turtle")
        self.penup()
        self.goto(0,-280)
        self.speed()

    def move(self):
        self.forward(10)

    def reset(self):
        self.goto(0,-280)
        self.setheading(90)
        