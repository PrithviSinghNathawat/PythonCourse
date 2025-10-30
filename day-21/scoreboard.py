from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_score(self.l_score, self.r_score)
    
    def update_score(self, lscore, rscore):
        self.clear()
        self.l_score = lscore
        self.r_score = rscore
        self.goto(-100, 200)
        self.write(lscore , align="center", font =("Georgia",80,"normal"))
        self.goto(100, 200)
        self.write(rscore , align="center", font =("Georgia",80,"normal"))