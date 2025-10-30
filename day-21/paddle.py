from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,xcor,ycor):
        super().__init__()
        self.color("grey")
        self.shape("square")
        self.penup()
        self.speed(0)
        self.goto(xcor,ycor)
        self.shapesize(stretch_len=1,stretch_wid=5)

    def move_up(self):    
        y=self.ycor()+20
        self.goto(self.xcor(),y)

    def move_down(self):
        y=self.ycor()-20
        self.goto(self.xcor(),y)