from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("grey")
        self.shape("circle")
        self.penup()
        self.goto(0,0)
        self.xmov=10
        self.ymov=10
        self.pace=0.1
    def move(self): 
        x=self.xcor()+self.xmov
        y=self.ycor()+self.ymov
        self.goto(x,y)

    def bounce(self):
        self.ymov *= -1
    
    def bounce_p(self):
        self.xmov *= -1
        self.pace *=0.9

    def reset(self,x):
        self.goto(0,0)
        self.pace = 0.1
        if x > 0:
            self.xmov = -10
        else:
            self.xmov = 10

        
         