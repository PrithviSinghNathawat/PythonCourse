from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.penup()        
        self.goto(0, 260)
        self.score = 0
        self.color("black")
        self.write(f"level: {self.score}", align="center", font=("Arial",24, "normal"))
        
    
    def update_score(self):
        self.score += 1
        self.clear()
        self.hideturtle()
        self.color("black")
        self.write(f"level: {self.score}", align="center", font=("Arial",24, "normal"))
    
    def gameover(self):
        self.clear()
        self.hideturtle()
        self.color("black")
        self.goto(0,0)
        self.write(f"Game Over! Final Score: {self.score}", align="center", font=("Arial",24, "normal"))
        
        